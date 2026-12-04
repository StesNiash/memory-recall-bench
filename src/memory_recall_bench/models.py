from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass
class MemoryRecord:
    id: str
    text: str
    kind: str = "episodic"
    pinned: bool = False
    entities: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    importance: int = 3
    timestamp: str | None = None
    stale: bool = False
    meta: dict[str, Any] = field(default_factory=dict)


@dataclass
class Case:
    id: str
    category: str
    memory: list[MemoryRecord]
    query: str
    required_fact_ids: list[str] = field(default_factory=list)
    allowed_extra_ids: list[str] = field(default_factory=list)
    forbidden_fact_ids: list[str] = field(default_factory=list)
    probes: list[str] = field(default_factory=list)
    expected_action: str = "answer"
    expected_behavior: str = ""
    why_retrieval_misses: str = ""
    notes: str = ""

    @property
    def records_by_id(self) -> dict[str, MemoryRecord]:
        return {record.id: record for record in self.memory}


def load_cases(path: str | Path) -> list[Case]:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or "cases" not in raw:
        raise ValueError("cases file must contain a top-level 'cases' list")

    cases: list[Case] = []
    for item in raw["cases"]:
        memory = [MemoryRecord(**record) for record in item["memory"]]
        cases.append(
            Case(
                id=item["id"],
                category=item["category"],
                memory=memory,
                query=item["query"],
                required_fact_ids=list(item.get("required_fact_ids", [])),
                allowed_extra_ids=list(item.get("allowed_extra_ids", [])),
                forbidden_fact_ids=list(item.get("forbidden_fact_ids", [])),
                probes=list(item.get("probes", [])),
                expected_action=item.get("expected_action", "answer"),
                expected_behavior=item.get("expected_behavior", ""),
                why_retrieval_misses=item.get("why_retrieval_misses", ""),
                notes=item.get("notes", ""),
            )
        )
    return cases
