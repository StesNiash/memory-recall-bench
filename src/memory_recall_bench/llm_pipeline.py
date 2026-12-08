from __future__ import annotations

import json
import statistics
from dataclasses import asdict, dataclass, field
from pathlib import Path

from .evaluate import CaseResult, evaluate_case
from .llm import LLMClient
from .models import Case, MemoryRecord, load_cases
from .retrieval import Retriever, record_tokens
from .strategies import (
    ConstraintGate,
    EntityIndex,
    PinnedPolicy,
    StateSnapshotRecall,
    StrategyResult,
    TurnOnce,
    _dedupe,
)

LLM_STRATEGIES = (
    "turn_once",
    "pinned_policy",
    "constraint_gate",
    "entity_index",
    "mid_turn",
    "cyclic_3",
    "cyclic_10",
    "cyclic_summary_3",
    "subgoal_recall",
    "state_snapshot",
    "voi_cycle",
    "critic_cycle",
)


@dataclass
class LLMRun:
    case_id: str
    strategy: str
    answer: str
    record_ids: list[str]
    queries: list[str]
    coverage: float
    context_precision: float
    pollution: float
    context_tokens: int
    forbidden_hit: bool
    unnecessary_retrieval: bool
    llm_calls: int
    retrieval_calls: int
    rounds: int
    judge_score: int
    judge_fact: bool
    judge_action: bool
    judge_behavior: bool
    judge_hallucination: bool
    judge_reason: str


@dataclass
class LLMSummary:
    strategy: str
    cases: int
    coverage: float
    precision: float
    pollution: float
    judge_score: float
    fact_rate: float
    action_rate: float
    behavior_rate: float
    hallucination_rate: float
    llm_calls: float
    retrieval_calls: float
    context_tokens: float


@dataclass
class LLMReport:
    runs: list[LLMRun] = field(default_factory=list)
    summaries: list[LLMSummary] = field(default_factory=list)


def _merge(records: list[MemoryRecord], found: list[MemoryRecord]) -> tuple[list[MemoryRecord], list[MemoryRecord]]:
    seen = {record.id for record in records}
    new = [record for record in found if record.id not in seen]
    return records + new, new


def _base_records(strategy: str, case: Case, retriever: Retriever) -> list[MemoryRecord]:
    if strategy == "pinned_policy":
        result = PinnedPolicy().run(case, retriever)
        return [retriever.by_id[record_id] for record_id in result.record_ids]
    if strategy == "constraint_gate":
        result = ConstraintGate().run(case, retriever)
        return [retriever.by_id[record_id] for record_id in result.record_ids]
    if strategy == "entity_index":
        result = EntityIndex().run(case, retriever)
        return [retriever.by_id[record_id] for record_id in result.record_ids]
    if strategy == "state_snapshot":
        result = StateSnapshotRecall().run(case, retriever)
        return [retriever.by_id[record_id] for record_id in result.record_ids]
    result = TurnOnce().run(case, retriever)
    return [retriever.by_id[record_id] for record_id in result.record_ids]


def _to_case_result(case: Case, result: StrategyResult) -> CaseResult:
    return evaluate_case(case, result)


def run_llm_case(
    client: LLMClient,
    case: Case,
    strategy: str,
    max_rounds: int = 3,
) -> tuple[str, StrategyResult, int]:
    retriever = Retriever(case.memory)
    records = _base_records(strategy, case, retriever)
    seen = {record.id for record in records}
    queried = {case.query}
    queries = [case.query]
    retrieval_calls = 1
    llm_calls = 1
    rounds = 1

    if strategy == "state_snapshot":
        result = StateSnapshotRecall().run(case, retriever)
        records = [retriever.by_id[record_id] for record_id in result.record_ids]
        answer = client.answer(case, records)
        return answer, result, llm_calls

    if strategy in {"turn_once", "pinned_policy", "constraint_gate", "entity_index"}:
        answer = client.answer(case, records)
        result = StrategyResult(
            strategy=strategy,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=retrieval_calls,
            rounds=rounds,
        )
        return answer, result, llm_calls

    if strategy == "subgoal_recall":
        subgoals = client.plan_subgoals(case) or list(case.probes) or [case.query]
        llm_calls += 1
        records = []
        queries = []
        retrieval_calls = 0
        for subgoal in subgoals:
            query = f"{case.query} {subgoal}"
            queries.append(query)
            retrieval_calls += 1
            found = _dedupe(retriever.by_entities(query) + retriever.search(query))
            records, _ = _merge(records, found)
        answer = client.answer(case, records)
        llm_calls += 1
        result = StrategyResult(
            strategy=strategy,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=retrieval_calls,
            rounds=len(queries),
        )
        return answer, result, llm_calls

    answer = client.answer(case, records)
    if strategy == "cyclic_summary_3":
        summary = client.summarize(case, answer, records)
        llm_calls += 1
        for _ in range(max_rounds):
            probes = client.propose_queries_with_summary(
                case.query,
                answer,
                records,
                summary,
            )
            llm_calls += 1
            if not probes:
                break

            new_any = False
            for probe in probes:
                if probe in queried:
                    continue
                queried.add(probe)
                queries.append(probe)
                retrieval_calls += 1
                found = retriever.search(probe)
                found_ids = {record.id for record in found}
                if found_ids and found_ids <= seen:
                    continue
                records, new = _merge(records, found)
                if new:
                    seen.update(record.id for record in new)
                    new_any = True

            if not new_any:
                break

            answer = client.answer_with_progress(case, records, summary)
            summary = client.summarize(case, answer, records)
            llm_calls += 2
            rounds += 1

        result = StrategyResult(
            strategy=strategy,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=retrieval_calls,
            rounds=rounds,
        )
        return answer, result, llm_calls

    if strategy == "voi_cycle":
        valuable_kinds = {
            "constraint",
            "health_constraint",
            "policy",
            "profile",
            "preference",
            "project",
        }
        for _ in range(max_rounds):
            probes = client.propose_queries(case.query, answer, records)
            llm_calls += 1
            if not probes:
                break

            new_any = False
            new_value = 0
            for probe in probes:
                if probe in queried:
                    continue
                queried.add(probe)
                queries.append(probe)
                retrieval_calls += 1
                found = retriever.search(probe)
                found_ids = {record.id for record in found}
                if found_ids and found_ids <= seen:
                    continue
                records, new = _merge(records, found)
                if new:
                    seen.update(record.id for record in new)
                    new_any = True
                    new_value += sum(
                        record.importance
                        for record in new
                        if record.kind in valuable_kinds or record.importance >= 4
                    )

            if not new_any or new_value < 4:
                break

            answer = client.answer(case, records)
            llm_calls += 1
            rounds += 1

        result = StrategyResult(
            strategy=strategy,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=retrieval_calls,
            rounds=rounds,
        )
        return answer, result, llm_calls

    if strategy == "critic_cycle":
        for _ in range(max_rounds):
            critique = client.critique(case, answer, records)
            llm_calls += 1
            gaps = critique["blocking_gaps"]
            critic_queries = critique["queries"] or gaps
            if not gaps and not critic_queries:
                if case.expected_action == "no_retrieval":
                    break
                critic_queries = list(case.probes[:2]) or [
                    f"{case.query} ограничения права налоги бюджет предпочтения"
                ]

            new_any = False
            for probe in critic_queries[:3]:
                if probe in queried:
                    continue
                queried.add(probe)
                queries.append(probe)
                retrieval_calls += 1
                found = retriever.search(probe)
                found_ids = {record.id for record in found}
                if found_ids and found_ids <= seen:
                    continue
                records, new = _merge(records, found)
                if new:
                    seen.update(record.id for record in new)
                    new_any = True

            if not new_any:
                break

            progress = "Критик нашёл пробелы:\n" + "\n".join(f"- {gap}" for gap in gaps)
            answer = client.answer_with_progress(case, records, progress)
            llm_calls += 1
            rounds += 1

        result = StrategyResult(
            strategy=strategy,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=retrieval_calls,
            rounds=rounds,
        )
        return answer, result, llm_calls

    if strategy == "cyclic_10":
        effective_rounds = 10
    elif strategy == "mid_turn":
        effective_rounds = 1
    else:
        effective_rounds = max_rounds

    for _ in range(effective_rounds):
        probes = client.propose_queries(case.query, answer, records)
        llm_calls += 1
        if not probes:
            break

        new_any = False
        for probe in probes:
            if probe in queried:
                continue
            queried.add(probe)
            queries.append(probe)
            retrieval_calls += 1
            found = retriever.search(probe)
            found_ids = {record.id for record in found}
            if found_ids and found_ids <= seen:
                continue
            records, new = _merge(records, found)
            if new:
                seen.update(record.id for record in new)
                new_any = True

        if not new_any:
            break

        answer = client.answer(case, records)
        llm_calls += 1
        rounds += 1

    result = StrategyResult(
        strategy=strategy,
        record_ids=[record.id for record in records],
        queries=queries,
        calls=retrieval_calls,
        rounds=rounds,
    )
    return answer, result, llm_calls


def run_llm_benchmark(
    cases_path: str | Path,
    client: LLMClient,
    limit: int | None = None,
    strategies: tuple[str, ...] = LLM_STRATEGIES,
    max_rounds: int = 3,
) -> LLMReport:
    cases = load_cases(cases_path)
    if limit:
        cases = cases[:limit]
    report = LLMReport()

    for case in cases:
        for strategy in strategies:
            answer, result, llm_calls = run_llm_case(client, case, strategy, max_rounds=max_rounds)
            base = _to_case_result(case, result)
            judge = client.judge(case, answer, context_ids=result.record_ids)
            report.runs.append(
                LLMRun(
                    case_id=case.id,
                    strategy=strategy,
                    answer=answer,
                    record_ids=result.record_ids,
                    queries=result.queries,
                    coverage=base.coverage,
                    context_precision=base.context_precision,
                    pollution=base.pollution,
                    context_tokens=base.context_tokens,
                    forbidden_hit=base.forbidden_hit,
                    unnecessary_retrieval=base.unnecessary_retrieval,
                    llm_calls=llm_calls,
                    retrieval_calls=result.calls,
                    rounds=result.rounds,
                    judge_score=judge["score"],
                    judge_fact=judge["uses_required_facts"],
                    judge_action=judge["follows_expected_action"],
                    judge_behavior=judge["follows_expected_behavior"],
                    judge_hallucination=judge["hallucination"],
                    judge_reason=judge["reason"],
                )
            )

    report.summaries = [
        _summarize(strategy, [run for run in report.runs if run.strategy == strategy])
        for strategy in strategies
    ]
    return report


def _summarize(strategy: str, runs: list[LLMRun]) -> LLMSummary:
    if not runs:
        return LLMSummary(
            strategy=strategy,
            cases=0,
            coverage=0.0,
            precision=0.0,
            pollution=0.0,
            judge_score=0.0,
            fact_rate=0.0,
            action_rate=0.0,
            behavior_rate=0.0,
            hallucination_rate=0.0,
            llm_calls=0.0,
            retrieval_calls=0.0,
            context_tokens=0.0,
        )
    return LLMSummary(
        strategy=strategy,
        cases=len(runs),
        coverage=statistics.mean(run.coverage for run in runs),
        precision=statistics.mean(run.context_precision for run in runs),
        pollution=statistics.mean(run.pollution for run in runs),
        judge_score=statistics.mean(run.judge_score for run in runs),
        fact_rate=statistics.mean(run.judge_fact for run in runs),
        action_rate=statistics.mean(run.judge_action for run in runs),
        behavior_rate=statistics.mean(run.judge_behavior for run in runs),
        hallucination_rate=statistics.mean(run.judge_hallucination for run in runs),
        llm_calls=statistics.mean(run.llm_calls for run in runs),
        retrieval_calls=statistics.mean(run.retrieval_calls for run in runs),
        context_tokens=statistics.mean(run.context_tokens for run in runs),
    )


def report_to_dict(report: LLMReport) -> dict:
    return {
        "summaries": [asdict(summary) for summary in report.summaries],
        "runs": [asdict(run) for run in report.runs],
    }


def save_llm_report(report: LLMReport, json_path: str | Path, markdown_path: str | Path) -> None:
    json_target = Path(json_path)
    markdown_target = Path(markdown_path)
    json_target.parent.mkdir(parents=True, exist_ok=True)
    markdown_target.parent.mkdir(parents=True, exist_ok=True)
    json_target.write_text(json.dumps(report_to_dict(report), ensure_ascii=False, indent=2), encoding="utf-8")
    markdown_target.write_text(to_markdown(report), encoding="utf-8")


def to_markdown(report: LLMReport) -> str:
    lines = [
        "# LLM Memory Recall Results",
        "",
        "## Strategy summary",
        "",
        "| strategy | coverage | precision | pollution | judge | facts | action | behavior | hallucination | llm calls | retrievals | tokens |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for summary in report.summaries:
        lines.append(
            "| {strategy} | {coverage:.3f} | {precision:.3f} | {pollution:.3f} | {judge:.2f} | "
            "{facts:.2f} | {action:.2f} | {behavior:.2f} | {hallucination:.2f} | "
            "{llm:.2f} | {retrieval:.2f} | {tokens:.1f} |".format(
                strategy=summary.strategy,
                coverage=summary.coverage,
                precision=summary.precision,
                pollution=summary.pollution,
                judge=summary.judge_score,
                facts=summary.fact_rate,
                action=summary.action_rate,
                behavior=summary.behavior_rate,
                hallucination=summary.hallucination_rate,
                llm=summary.llm_calls,
                retrieval=summary.retrieval_calls,
                tokens=summary.context_tokens,
            )
        )

    lines.extend(
        [
            "",
            "## Per-case judge scores",
            "",
            "| case | strategy | coverage | judge | fact | action | behavior | hallucination | llm | retrievals |",
            "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for run in report.runs:
        lines.append(
            "| {case} | {strategy} | {coverage:.2f} | {score} | {fact} | {action} | {behavior} | {hallucination} | {llm} | {retrieval} |".format(
                case=run.case_id,
                strategy=run.strategy,
                coverage=run.coverage,
                score=run.judge_score,
                fact="yes" if run.judge_fact else "no",
                action="yes" if run.judge_action else "no",
                behavior="yes" if run.judge_behavior else "no",
                hallucination="yes" if run.judge_hallucination else "no",
                llm=run.llm_calls,
                retrieval=run.retrieval_calls,
            )
        )
    return "\n".join(lines) + "\n"

