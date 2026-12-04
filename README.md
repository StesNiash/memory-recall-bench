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

The LLM mode additionally checks the answer with a judge: required facts, expected action, expected behavior, and hallucination.

The suite has **15 cases**: cross-domain profile facts, technical constraints, supersede, temporal facts, aliases, ambiguity, policy/safety, a restaurant-menu choice with an allergy, negative controls, and a pollution stress test.

The `restaurant_menu_allergy` case contains five restaurants, Italian and non-Italian, with nut and nut-free dishes. The ideal answer picks an Italian restaurant, offers nut-free dishes, and warns about nut dishes.

## Strategies

- `turn_once` — one BM25 retrieval before the turn.
- `oracle_profile` — **upper bound, not deployable**: always inject every pinned profile and policy record. Useful only to measure what perfect profile recall would buy.
- `pinned_policy` — always inject only policy records, not user facts. This is the realistic “no user present” safety layer.
- `constraint_gate` — always inject policy and health/technical constraints, then retrieve entities and the query. No user profile pinning.
- `entity_index` — retrieve records matching query entities, plus one retrieval.
- `mid_turn` — retrieve for the original query and every scripted or LLM-generated mid-generation probe.
- `cyclic_3` — up to 3 retrieval cycles. A cycle stops early if a new probe returns only records that were already seen and used.
- `cyclic_summary_3` — same as `cyclic_3`, but each round first summarizes the draft/progress/unknowns and feeds that summary into the next probe generation and answer.
- `hybrid` — pinned records + entity retrieval + up to two probes.

`oracle_profile` is deliberately kept as an upper bound. It is not a production strategy for an autonomous agent that has no user in the loop. The realistic candidates are `pinned_policy` and `constraint_gate`.

## Deterministic results

No API key needed. BM25 with scripted probes.

```text
strategy         coverage  precision  pollution  forbidden  unnecessary  tokens  calls  score
turn_once           0.133      0.691      0.297          1            0    16.4   1.00  -0.049
oracle_profile      0.433      0.617      0.352          1            2    24.9   1.00   0.224
pinned_policy       0.267      0.736      0.236          1            0    18.5   1.00   0.115
constraint_gate     0.333      0.691      0.297          1            0    19.6   1.00   0.151
entity_index        0.133      0.691      0.297          1            0    16.4   1.00  -0.049
mid_turn            1.000      0.807      0.165          2            0    35.9   2.93   0.851
cyclic_3            1.000      0.812      0.158          2            0    34.7   2.73   0.854
hybrid              0.867      0.679      0.291          2            2    36.8   2.73   0.654
```

What this run says:

- one-shot retrieval misses many cross-domain facts;
- `oracle_profile` helps coverage but pollutes negative controls, so it is not a free win;
- `constraint_gate` recovers health/technical constraints without pinning a user profile;
- scripted mid-turn probes recover all required facts in this suite;
- `cyclic_3` matches `mid_turn` coverage with fewer calls and tokens.

This is a smoke-suite result, not a general claim.

## LLM mode

The LLM mode adds real generation and LLM-generated mid-turn probes. It needs an OpenAI-compatible endpoint and a key in the environment; the key is never written to the repo.

```bash
pip install -e ".[llm]"
export OPENAI_API_KEY=...
export OPENAI_BASE_URL=https://api.deepseek.com/v1
export LLM_MODEL=deepseek-chat
python run_llm.py
```

Current LLM results (`deepseek-chat`, 15 cases, 105 runs):

```text
strategy            coverage  precision  pollution  judge  facts  action  behavior  halluc  llm calls  retrievals  tokens
turn_once              0.133      0.691      0.297   3.27   0.33    1.00      1.00    0.13       1.00        1.00    16.4
pinned_policy          0.267      0.736      0.236   3.33   0.33    1.00      1.00    0.20       1.00        1.00    18.5
constraint_gate        0.333      0.691      0.297   4.13   0.60    1.00      1.00    0.07       1.00        1.00    19.6
entity_index           0.133      0.691      0.297   3.27   0.33    1.00      1.00    0.13       1.00        1.00    16.4
mid_turn               0.467      0.691      0.286   3.80   0.47    1.00      1.00    0.07       2.07        2.07    22.2
cyclic_3               0.500      0.741      0.231   3.73   0.47    1.00      1.00    0.07       2.53        2.40    24.0
cyclic_summary_3       0.467      0.756      0.223   3.60   0.47    1.00      1.00    0.13       3.40        2.53    24.2
```

Observations:

- `constraint_gate` had the best judge score (**4.13**) without pinning a user profile; this is the most relevant result for an autonomous agent;
- `pinned_policy` is cheap and safe, but it does not carry user facts, so it is not enough for personalized choices;
- `oracle_profile` is absent from the LLM run on purpose: it is an upper bound, not a deployable strategy;
- in `restaurant_menu_allergy`, `constraint_gate` solved the task: it kept the allergy constraint, retrieved the menus, chose an Italian restaurant, offered nut-free dishes, and warned about nut dishes;
- `cyclic_summary_3` did **not** beat plain `cyclic_3`: 3.60 vs 3.73 judge, 3.40 vs 2.53 LLM calls. It summarized the current monetization question, not the missing legal/IP question, so the next retrieval still missed `m1`;
- to make summary-guided cycles work, the summary must explicitly track **unknowns by risk category** (legal status, taxes, permissions, constraints), not just the current draft;
- retrieval coverage is not answer usage: some answers mention the right constraint even when it was not in their context, and the judge is not reliable enough to separate that from recall yet.

## Run

```bash
python run.py
python -m pytest -q
```

Outputs:

- `results/results.json`
- `results/results.md`
- `results/llm_results.json` (after `run_llm.py`)
- `results/llm_results.md`

## Layout

```text
cases/recall_cases.yaml       benchmark cases
src/memory_recall_bench/      models, BM25, strategies, evaluation, LLM pipeline
run_llm.py                    LLM-mode entrypoint
tests/                        smoke and strategy tests
results/                      generated reports
```

## Limitations

- Retrieval is lexical BM25, not neural embeddings. That is intentional for reproducibility, but it is not a drop-in simulation of a production vector store.
- The deterministic mode uses scripted probes; the LLM mode generates probes from a draft. The two modes should not be mixed when comparing numbers.
- The judge is the same model family as the generator. Treat judge scores as directional, not as an independent evaluation.
- Evaluation is retrieval/context-level unless LLM mode is used. Action-level checks such as "ask a clarifying question" or "refuse to write a secret" need the generation layer and a judge.
- 15 cases are enough to find obvious failures, not enough to rank strategies reliably. Expand and hold out cases before making strong claims.
