from __future__ import annotations

from dataclasses import dataclass, field

from .models import Case, MemoryRecord
from .retrieval import Retriever


@dataclass
class StrategyResult:
    strategy: str
    record_ids: list[str]
    queries: list[str] = field(default_factory=list)
    calls: int = 0
    rounds: int = 0

    @property
    def records(self) -> list[str]:
        return self.record_ids


def _dedupe(records: list[MemoryRecord], limit: int = 12) -> list[MemoryRecord]:
    seen: set[str] = set()
    result: list[MemoryRecord] = []
    for record in records:
        if record.id in seen:
            continue
        seen.add(record.id)
        result.append(record)
        if len(result) >= limit:
            break
    return result


class Strategy:
    name = "base"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        raise NotImplementedError


class TurnOnce(Strategy):
    name = "turn_once"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        records = retriever.search(case.query)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=[case.query],
            calls=1,
            rounds=1,
        )


class OracleProfile(Strategy):
    name = "oracle_profile"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        records = _dedupe(retriever.pinned() + retriever.search(case.query))
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=[case.query],
            calls=1,
            rounds=1,
        )


class PinnedPolicy(Strategy):
    name = "pinned_policy"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        policies = [record for record in retriever.records if record.kind == "policy"]
        records = _dedupe(policies + retriever.search(case.query))
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=[case.query],
            calls=1,
            rounds=1,
        )


class ConstraintGate(Strategy):
    name = "constraint_gate"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        constraints = [
            record
            for record in retriever.records
            if record.kind in {"constraint", "health_constraint"}
        ]
        records = _dedupe(constraints + retriever.by_entities(case.query) + retriever.search(case.query))
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=[case.query],
            calls=1,
            rounds=1,
        )


class EntityIndex(Strategy):
    name = "entity_index"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        records = _dedupe(retriever.by_entities(case.query) + retriever.search(case.query))
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=[case.query],
            calls=1,
            rounds=1,
        )


class MidTurnRecall(Strategy):
    name = "mid_turn"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        queries = [case.query] + list(case.probes)
        records: list[MemoryRecord] = []
        for query in queries:
            records.extend(retriever.search(query))
        records = _dedupe(records)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=len(queries),
            rounds=len(queries),
        )


class CyclicRecall(Strategy):
    name = "cyclic_3"

    def __init__(self, max_rounds: int = 3, name: str = "cyclic_3"):
        self.max_rounds = max_rounds
        self.name = name

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        queries = [case.query] + list(case.probes)
        records: list[MemoryRecord] = []
        seen_ids: set[str] = set()
        queried: set[str] = set()
        calls = 0
        rounds = 0

        for query in queries[: self.max_rounds]:
            if query in queried:
                continue
            queried.add(query)
            calls += 1
            found = retriever.search(query)
            found_ids = {record.id for record in found}
            if found_ids and found_ids <= seen_ids:
                continue
            new_records = [record for record in found if record.id not in seen_ids]
            if not new_records:
                continue
            records.extend(new_records)
            seen_ids.update(found_ids)
            rounds += 1

        records = _dedupe(records)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=queries[:calls],
            calls=calls,
            rounds=rounds,
        )


class SubgoalRecall(Strategy):
    name = "subgoal_recall"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        subgoals = list(case.probes) or [case.query]
        records: list[MemoryRecord] = []
        queries: list[str] = []
        for subgoal in subgoals:
            query = f"{case.query} {subgoal}"
            queries.append(query)
            records.extend(retriever.by_entities(query))
            records.extend(retriever.search(query))
        records = _dedupe(records)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=len(queries),
            rounds=len(queries),
        )


class StateSnapshotRecall(Strategy):
    name = "state_snapshot"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        state = [case.query]
        records: list[MemoryRecord] = []
        queries: list[str] = []
        for probe in list(case.probes) or [case.query]:
            query = " ".join(state[-2:] + [probe])
            queries.append(query)
            found = _dedupe(retriever.by_entities(query) + retriever.search(query))
            records.extend(found)
            state.append(" ".join(record.text for record in found[:2]))
            state = state[-3:]
        records = _dedupe(records)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=len(queries),
            rounds=len(queries),
        )


class VOICyclic(Strategy):
    name = "voi_cycle"

    def __init__(self, max_rounds: int = 5, min_value: float = 4.0):
        self.max_rounds = max_rounds
        self.min_value = min_value

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        queries = [case.query] + list(case.probes)
        records: list[MemoryRecord] = []
        seen: set[str] = set()
        used_queries: list[str] = []
        calls = 0
        rounds = 0
        valuable_kinds = {"constraint", "health_constraint", "policy", "profile", "preference", "project"}

        for query in queries[: self.max_rounds]:
            calls += 1
            used_queries.append(query)
            found = retriever.search(query)
            new = [record for record in found if record.id not in seen]
            if not new:
                break
            value = sum(
                record.importance
                for record in new
                if record.kind in valuable_kinds or record.importance >= 4
            )
            if rounds > 0 and value < self.min_value:
                break
            records.extend(new)
            seen.update(record.id for record in new)
            rounds += 1

        records = _dedupe(records)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=used_queries,
            calls=calls,
            rounds=rounds,
        )


class Hybrid(Strategy):
    name = "hybrid"

    def run(self, case: Case, retriever: Retriever) -> StrategyResult:
        queries = [case.query] + list(case.probes[:2])
        records: list[MemoryRecord] = []
        records.extend(retriever.pinned())
        for query in queries:
            records.extend(retriever.by_entities(query))
            records.extend(retriever.search(query))
        records = _dedupe(records, limit=10)
        return StrategyResult(
            strategy=self.name,
            record_ids=[record.id for record in records],
            queries=queries,
            calls=len(queries),
            rounds=len(queries),
        )


STRATEGIES: dict[str, Strategy] = {
    TurnOnce.name: TurnOnce(),
    OracleProfile.name: OracleProfile(),
    PinnedPolicy.name: PinnedPolicy(),
    ConstraintGate.name: ConstraintGate(),
    EntityIndex.name: EntityIndex(),
    MidTurnRecall.name: MidTurnRecall(),
    CyclicRecall.name: CyclicRecall(max_rounds=3),
    "cyclic_10": CyclicRecall(max_rounds=10, name="cyclic_10"),
    SubgoalRecall.name: SubgoalRecall(),
    StateSnapshotRecall.name: StateSnapshotRecall(),
    VOICyclic.name: VOICyclic(),
    Hybrid.name: Hybrid(),
}
