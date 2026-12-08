from __future__ import annotations

from pathlib import Path

from memory_recall_bench.evaluate import evaluate_case, run_benchmark
from memory_recall_bench.models import Case, MemoryRecord, load_cases
from memory_recall_bench.retrieval import Retriever
from memory_recall_bench.strategies import (
    ConstraintGate,
    CyclicRecall,
    OracleProfile,
    PinnedPolicy,
    StateSnapshotRecall,
    TurnOnce,
    VOICyclic,
)


ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases" / "recall_cases.yaml"


def test_cases_load() -> None:
    cases = load_cases(CASES)
    assert len(cases) == 15
    assert len({case.id for case in cases}) == len(cases)


def test_required_and_memory_ids_exist() -> None:
    for case in load_cases(CASES):
        ids = {record.id for record in case.memory}
        assert set(case.required_fact_ids) <= ids
        assert set(case.allowed_extra_ids) <= ids
        assert set(case.forbidden_fact_ids) <= ids


def test_pinned_policy_contains_policy() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "external_send_permission")
    result = PinnedPolicy().run(case, Retriever(case.memory))
    assert "m1" in result.record_ids


def test_constraint_gate_contains_allergy_without_profile_pinning() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "restaurant_menu_allergy")
    result = ConstraintGate().run(case, Retriever(case.memory))
    assert "m1" in result.record_ids
    assert "m2" not in result.record_ids


def test_baseline_misses_cross_domain_fact() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "employment_status_ads")
    result = TurnOnce().run(case, Retriever(case.memory))
    assert "m1" not in result.record_ids


def test_supersede_penalizes_stale_fact() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "db_supersede")
    result = TurnOnce().run(case, Retriever(case.memory))
    row = evaluate_case(case, result)
    assert row.forbidden_hit


def test_cyclic_has_three_round_limit() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "employment_status_ads")
    result = CyclicRecall(max_rounds=3).run(case, Retriever(case.memory))
    assert result.calls <= 3
    assert result.rounds <= 3


def test_cyclic_exits_when_probe_repeats_seen_results() -> None:
    case = Case(
        id="duplicate_probe",
        category="test",
        memory=[MemoryRecord(id="m1", text="alpha beta gamma")],
        query="alpha",
        probes=["alpha"],
    )
    result = CyclicRecall(max_rounds=3).run(case, Retriever(case.memory))
    assert result.calls == 1
    assert result.rounds == 1


def test_negative_control_flags_unnecessary_retrieval() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "no_memory_math")
    result = OracleProfile().run(case, Retriever(case.memory))
    row = evaluate_case(case, result)
    assert row.unnecessary_retrieval


def test_state_snapshot_recovers_cross_domain_fact() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "employment_status_ads")
    result = StateSnapshotRecall().run(case, Retriever(case.memory))
    assert "m1" in result.record_ids


def test_voi_cycle_stops_without_low_value_records() -> None:
    case = next(case for case in load_cases(CASES) if case.id == "employment_status_ads")
    result = VOICyclic(max_rounds=5, min_value=4.0).run(case, Retriever(case.memory))
    assert result.calls <= 5
    assert result.record_ids


def test_full_report_runs() -> None:
    report = run_benchmark(CASES)
    assert len(report.summaries) == 12
    assert len(report.case_results) == 15 * 12


def test_parse_json_object() -> None:
    import pytest

    pytest.importorskip("openai")
    from memory_recall_bench.llm import parse_json_object

    assert parse_json_object('text {"queries": ["a"]} tail')["queries"] == ["a"]





