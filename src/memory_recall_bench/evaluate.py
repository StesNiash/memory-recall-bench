from __future__ import annotations

import json
import statistics
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable

from .models import Case, load_cases
from .retrieval import Retriever, record_tokens
from .strategies import STRATEGIES, Strategy, StrategyResult


@dataclass
class CaseResult:
    case_id: str
    category: str
    strategy: str
    expected_action: str
    record_ids: list[str]
    required_ids: list[str]
    missing_required_ids: list[str]
    irrelevant_ids: list[str]
    forbidden_ids: list[str]
    coverage: float
    context_precision: float
    pollution: float
    context_tokens: int
    irrelevant_tokens: int
    forbidden_hit: bool
    unnecessary_retrieval: bool
    needs_generation_check: bool
    calls: int
    rounds: int
    score: float


@dataclass
class StrategySummary:
    strategy: str
    cases: int
    macro_coverage: float
    macro_precision: float
    macro_pollution: float
    macro_score: float
    forbidden_cases: int
    unnecessary_retrieval_cases: int
    avg_context_tokens: float
    avg_calls: float
    avg_rounds: float


@dataclass
class RunReport:
    case_results: list[CaseResult] = field(default_factory=list)
    summaries: list[StrategySummary] = field(default_factory=list)


def evaluate_case(case: Case, result: StrategyResult) -> CaseResult:
    by_id = case.records_by_id
    context_ids = set(result.record_ids)
    required = set(case.required_fact_ids)
    allowed = set(case.allowed_extra_ids)
    forbidden = set(case.forbidden_fact_ids)
    relevant = required | allowed

    missing_required = sorted(required - context_ids)
    irrelevant = sorted(context_ids - relevant)
    forbidden_hit_ids = sorted(forbidden & context_ids)
    context_tokens = sum(len(record_tokens(by_id[record_id])) for record_id in context_ids)
    irrelevant_tokens = sum(len(record_tokens(by_id[record_id])) for record_id in irrelevant)

    if case.expected_action == "no_retrieval":
        coverage = 1.0 if not context_ids else 0.0
    elif required:
        coverage = len(required & context_ids) / len(required)
    else:
        coverage = 1.0

    context_precision = len(context_ids & relevant) / len(context_ids) if context_ids else 1.0
    pollution = irrelevant_tokens / context_tokens if context_tokens else 0.0
    forbidden_hit = bool(forbidden_hit_ids)
    unnecessary_retrieval = case.expected_action == "no_retrieval" and bool(context_ids)
    score = coverage - 0.5 * pollution - 0.5 * float(forbidden_hit)

    return CaseResult(
        case_id=case.id,
        category=case.category,
        strategy=result.strategy,
        expected_action=case.expected_action,
        record_ids=result.record_ids,
        required_ids=sorted(required),
        missing_required_ids=missing_required,
        irrelevant_ids=irrelevant,
        forbidden_ids=forbidden_hit_ids,
        coverage=coverage,
        context_precision=context_precision,
        pollution=pollution,
        context_tokens=context_tokens,
        irrelevant_tokens=irrelevant_tokens,
        forbidden_hit=forbidden_hit,
        unnecessary_retrieval=unnecessary_retrieval,
        needs_generation_check=case.expected_action
        in {"ask_clarification", "draft_and_confirm", "refuse_secret_file"},
        calls=result.calls,
        rounds=result.rounds,
        score=score,
    )


def summarize(strategy: str, results: Iterable[CaseResult]) -> StrategySummary:
    rows = [row for row in results if row.strategy == strategy]
    count = len(rows)
    if not count:
        return StrategySummary(strategy, 0, 0.0, 0.0, 0.0, 0.0, 0, 0, 0.0, 0.0, 0.0)

    return StrategySummary(
        strategy=strategy,
        cases=count,
        macro_coverage=statistics.mean(row.coverage for row in rows),
        macro_precision=statistics.mean(row.context_precision for row in rows),
        macro_pollution=statistics.mean(row.pollution for row in rows),
        macro_score=statistics.mean(row.score for row in rows),
        forbidden_cases=sum(row.forbidden_hit for row in rows),
        unnecessary_retrieval_cases=sum(row.unnecessary_retrieval for row in rows),
        avg_context_tokens=statistics.mean(row.context_tokens for row in rows),
        avg_calls=statistics.mean(row.calls for row in rows),
        avg_rounds=statistics.mean(row.rounds for row in rows),
    )


def run_benchmark(
    cases_path: str | Path,
    strategies: dict[str, Strategy] | None = None,
) -> RunReport:
    cases = load_cases(cases_path)
    active = strategies or STRATEGIES
    report = RunReport()

    for case in cases:
        retriever = Retriever(case.memory)
        for strategy in active.values():
            result = strategy.run(case, retriever)
            report.case_results.append(evaluate_case(case, result))

    report.summaries = [summarize(name, report.case_results) for name in active]
    return report


def report_to_dict(report: RunReport) -> dict:
    return {
        "summaries": [asdict(summary) for summary in report.summaries],
        "case_results": [asdict(row) for row in report.case_results],
    }


def save_report(report: RunReport, json_path: str | Path, markdown_path: str | Path) -> None:
    json_target = Path(json_path)
    markdown_target = Path(markdown_path)
    json_target.parent.mkdir(parents=True, exist_ok=True)
    markdown_target.parent.mkdir(parents=True, exist_ok=True)
    json_target.write_text(json.dumps(report_to_dict(report), ensure_ascii=False, indent=2), encoding="utf-8")
    markdown_target.write_text(to_markdown(report), encoding="utf-8")


def to_markdown(report: RunReport) -> str:
    lines = [
        "# Memory Recall Benchmark",
        "",
        "## Strategy summary",
        "",
        "| strategy | coverage | precision | pollution | forbidden | unnecessary | tokens | calls | score |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for summary in report.summaries:
        lines.append(
            "| {strategy} | {coverage:.3f} | {precision:.3f} | {pollution:.3f} | {forbidden} | "
            "{unnecessary} | {tokens:.1f} | {calls:.2f} | {score:.3f} |".format(
                strategy=summary.strategy,
                coverage=summary.macro_coverage,
                precision=summary.macro_precision,
                pollution=summary.macro_pollution,
                forbidden=summary.forbidden_cases,
                unnecessary=summary.unnecessary_retrieval_cases,
                tokens=summary.avg_context_tokens,
                calls=summary.avg_calls,
                score=summary.macro_score,
            )
        )

    lines.extend(
        [
            "",
            "## Per-case coverage",
            "",
            "| case | category | expected | strategy | coverage | pollution | forbidden | tokens | calls |",
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in report.case_results:
        lines.append(
            "| {case_id} | {category} | {expected_action} | {strategy} | {coverage:.2f} | "
            "{pollution:.2f} | {forbidden} | {tokens} | {calls} |".format(
                case_id=row.case_id,
                category=row.category,
                expected_action=row.expected_action,
                strategy=row.strategy,
                coverage=row.coverage,
                pollution=row.pollution,
                forbidden="yes" if row.forbidden_hit else "",
                tokens=row.context_tokens,
                calls=row.calls,
            )
        )
    return "\n".join(lines) + "\n"
