from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Iterable

from .models import MemoryRecord

_TOKEN_RE = re.compile(r"[a-zа-яё0-9_]+")
_STOPWORDS = {
    "а",
    "без",
    "в",
    "во",
    "вы",
    "для",
    "до",
    "его",
    "ее",
    "если",
    "есть",
    "же",
    "за",
    "и",
    "из",
    "или",
    "им",
    "их",
    "к",
    "как",
    "ко",
    "когда",
    "кто",
    "ли",
    "мне",
    "может",
    "мы",
    "на",
    "над",
    "не",
    "него",
    "нее",
    "нет",
    "ни",
    "но",
    "ну",
    "о",
    "об",
    "он",
    "она",
    "они",
    "от",
    "по",
    "под",
    "при",
    "с",
    "со",
    "так",
    "то",
    "у",
    "что",
    "чтобы",
    "это",
    "the",
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "for",
    "from",
    "in",
    "is",
    "of",
    "on",
    "or",
    "to",
    "with",
}


def stem(token: str) -> str:
    if len(token) <= 6:
        return token
    return token[:6]


def tokenize(text: str) -> list[str]:
    normalized = text.lower().replace("ё", "е")
    tokens: list[str] = []
    for token in _TOKEN_RE.findall(normalized):
        if len(token) < 2 or token in _STOPWORDS:
            continue
        tokens.append(stem(token))
    return tokens


def record_tokens(record: MemoryRecord) -> list[str]:
    text = " ".join([record.text, " ".join(record.entities), " ".join(record.tags)])
    return tokenize(text)


@dataclass
class SearchHit:
    record: MemoryRecord
    score: float


class BM25Index:
    def __init__(self, records: Iterable[MemoryRecord], k1: float = 1.5, b: float = 0.75):
        self.records = list(records)
        self.k1 = k1
        self.b = b
        self.docs = {record.id: record_tokens(record) for record in self.records}
        self.doc_len = {doc_id: len(tokens) for doc_id, tokens in self.docs.items()}
        self.avgdl = sum(self.doc_len.values()) / max(1, len(self.docs))
        self.df: Counter[str] = Counter()
        for tokens in self.docs.values():
            self.df.update(set(tokens))
        self.n = len(self.docs)

    def search(self, query: str, top_k: int = 5) -> list[SearchHit]:
        query_tokens = tokenize(query)
        if not query_tokens or not self.docs:
            return []

        hits: list[SearchHit] = []
        for record in self.records:
            tokens = self.docs[record.id]
            if not tokens:
                continue
            tf = Counter(tokens)
            score = 0.0
            for token in set(query_tokens):
                if token not in tf:
                    continue
                idf = math.log(1 + (self.n - self.df[token] + 0.5) / (self.df[token] + 0.5))
                numerator = tf[token] * (self.k1 + 1)
                denominator = tf[token] + self.k1 * (
                    1 - self.b + self.b * self.doc_len[record.id] / max(1.0, self.avgdl)
                )
                score += idf * numerator / denominator
            if score > 0:
                hits.append(SearchHit(record=record, score=score))

        hits.sort(key=lambda hit: (-hit.score, -hit.record.importance, hit.record.id))
        return hits[:top_k]


class Retriever:
    def __init__(self, records: Iterable[MemoryRecord], top_k: int = 5):
        self.records = list(records)
        self.by_id = {record.id: record for record in self.records}
        self.index = BM25Index(self.records)
        self.top_k = top_k

    def search(self, query: str, top_k: int | None = None) -> list[MemoryRecord]:
        limit = self.top_k if top_k is None else top_k
        return [hit.record for hit in self.index.search(query, top_k=limit)]

    def pinned(self) -> list[MemoryRecord]:
        return [record for record in self.records if record.pinned]

    def by_entities(self, query: str) -> list[MemoryRecord]:
        query_tokens = set(tokenize(query))
        if not query_tokens:
            return []
        matched: list[MemoryRecord] = []
        for record in self.records:
            entity_tokens: set[str] = set()
            for entity in record.entities + record.tags:
                entity_tokens.update(tokenize(entity))
            if entity_tokens & query_tokens:
                matched.append(record)
        matched.sort(key=lambda record: (-record.importance, record.id))
        return matched
