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
- `cyclic_10` — same as `cyclic_3` with a cap of 10; used to test whether the cap is the bottleneck.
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
cyclic_10           1.000      0.807      0.165          2            0    35.9   2.93   0.851
hybrid              0.867      0.679      0.291          2            2    36.8   2.73   0.654
```

What this run says:

- one-shot retrieval misses many cross-domain facts;
- `oracle_profile` helps coverage but pollutes negative controls, so it is not a free win;
- `constraint_gate` recovers health/technical constraints without pinning a user profile;
- scripted mid-turn probes recover all required facts in this suite;
- `cyclic_3` matches `mid_turn` coverage with fewer calls and tokens;
- raising the cap to 10 (`cyclic_10`) does not help once early stopping works: the scripted probe list is the actual limit.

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

Current LLM results (`deepseek-chat`, 15 cases, 120 runs):

```text
strategy            coverage  precision  pollution  judge  facts  action  behavior  halluc  llm calls  retrievals  tokens
turn_once              0.133      0.691      0.297   3.40   0.33    1.00      1.00    0.13       1.00        1.00    16.4
pinned_policy          0.267      0.736      0.236   3.33   0.33    1.00      1.00    0.13       1.00        1.00    18.5
constraint_gate        0.333      0.691      0.297   4.07   0.53    1.00      1.00    0.07       1.00        1.00    19.6
entity_index           0.133      0.691      0.297   3.33   0.33    1.00      1.00    0.13       1.00        1.00    16.4
mid_turn               0.567      0.737      0.238   4.13   0.67    1.00      1.00    0.07       2.53        2.47    26.1
cyclic_3               0.400      0.676      0.301   3.80   0.53    1.00      1.00    0.07       2.93        3.13    24.1
cyclic_10              0.567      0.741      0.231   4.00   0.60    1.00      1.00    0.13       3.07        3.27    26.4
cyclic_summary_3       0.767      0.711      0.246   4.33   0.80    1.00      1.00    0.07       5.60        4.33    33.5
```

Observations:

- `cyclic_summary_3` had the best judge score (**4.33**) and coverage (**0.767**), but at **5.60 LLM calls** per case;
- `constraint_gate` is the best cheap strategy: **4.07** judge at **1.00** call;
- `cyclic_10` does not hit the cap: observed rounds were 1–3, because early stopping fires when no probe adds new records;
- the original early-stop code broke on the **first duplicate probe**, so later probes in the same round were never tried. It now tries all unique probes and stops only when the whole round adds nothing;
- `cyclic_3` has a lower score than `cyclic_10` because `cyclic_3` stops earlier; the cap is not the bottleneck, probe quality is;
- `pinned_policy` is cheap and safe, but it does not carry user facts, so it is not enough for personalized choices;
- `oracle_profile` is absent from the LLM run on purpose: it is an upper bound, not a deployable strategy;
- in `restaurant_menu_allergy`, `constraint_gate` solved the task: it kept the allergy constraint, retrieved the menus, chose an Italian restaurant, offered nut-free dishes, and warned about nut dishes;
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
