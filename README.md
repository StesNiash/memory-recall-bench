# Memory Recall Bench

A small, reproducible benchmark for **memory recall in LLM agents**.

The core question: when a user query does not mention a fact that is still required for a correct answer, how do different context-assembly strategies get that fact into the context without flooding it with irrelevant memories?

All cases use a synthetic persona. No real personal data is included.

## What is measured

For every case and strategy:

- **coverage** — whether the required memory records reached the context;
- **context precision** — how much of the selected context is relevant;
- **pollution** — share of irrelevant memory tokens in the context;
- **forbidden hits** — stale or explicitly wrong facts that reached the context;
- **unnecessary retrieval** — retrieval on negative-control queries that need no memory;
- **tokens / calls** — cost of the strategy;
- **score** — `coverage - 0.5 * pollution - 0.5 * forbidden_hit`.

The suite currently has **14 cases**: cross-domain profile facts, technical constraints, supersede, temporal facts, aliases, ambiguity, policy/safety, negative controls, and a pollution stress test.

## Strategies

- `turn_once` — one BM25 retrieval before the turn.
- `pinned_profile` — always inject pinned profile/policy records, plus one retrieval.
- `entity_index` — retrieve records matching query entities, plus one retrieval.
- `mid_turn` — retrieve for the original query and every scripted mid-generation probe.
- `cyclic_3` — up to 3 retrieval cycles. A cycle stops early if a new probe returns only records that were already seen and used.
- `hybrid` — pinned records + entity retrieval + up to two probes.

The `cyclic_3` strategy implements the "generate → retrieve → continue, max 3 cycles, stop on duplicate retrieval" idea.

## Current results

```text
strategy         coverage  precision  pollution  forbidden  unnecessary  tokens  calls  score
turn_once           0.143      0.669      0.319          1            0    13.4   1.00  -0.052
pinned_profile      0.393      0.589      0.377          1            2    21.2   1.00   0.169
entity_index        0.143      0.669      0.319          1            0    13.4   1.00  -0.052
mid_turn            1.000      0.793      0.177          2            0    33.1   2.86   0.840
cyclic_3            1.000      0.799      0.169          2            0    31.8   2.71   0.844
hybrid              0.857      0.656      0.312          2            2    34.0   2.71   0.630
```

What this run says:

- one-shot retrieval misses many cross-domain facts;
- always injecting the profile helps coverage but pollutes negative controls;
- scripted mid-turn probes recover all required facts in this suite;
- `cyclic_3` matches `mid_turn` coverage with slightly fewer calls and tokens;
- on the pollution stress case, `cyclic_3` used **57 tokens / 3 calls** versus **75 tokens / 5 calls** for `mid_turn`, with the same coverage.

This is a smoke-suite result, not a general claim. The next step is a held-out set and LLM-generated probes.

## Run

```bash
python run.py
python -m pytest -q
```

Outputs:

- `results/results.json`
- `results/results.md`

## Layout

```text
cases/recall_cases.yaml       benchmark cases
src/memory_recall_bench/      models, BM25, strategies, evaluation
tests/                        smoke and strategy tests
results/                      generated reports
```

## Limitations

- Retrieval is lexical BM25, not neural embeddings. That is intentional for reproducibility, but it is not a drop-in simulation of a production vector store.
- Mid-turn probes are scripted. A real agent would generate them from its own draft; that mode is the next addition.
- Evaluation is retrieval/context-level. Action-level checks such as "ask a clarifying question" or "refuse to write a secret" need a generation layer and a judge.
- 14 cases are enough to find obvious failures, not enough to rank strategies reliably. Expand and hold out cases before making strong claims.
