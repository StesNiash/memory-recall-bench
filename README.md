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
- `subgoal_recall` — ReCAP-inspired: plan subgoals, retrieve for `parent goal + subgoal`, and keep the parent goal in every query.
- `state_snapshot` — InfiAgent-inspired: simulate a workspace snapshot, retrieve from state plus recent actions, and re-inject only the compact state.
- `voi_cycle` — cyclic retrieval with a value-of-information stop: continue only while new records are high-value or change the decision.
- `critic_cycle` — ContReAct/advisor-inspired: a critic looks for blocking gaps, then targeted probes fill them; falls back to a small checklist when the critic finds nothing.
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
subgoal_recall      1.000      0.807      0.165          2            0    35.9   2.07   0.851
state_snapshot      1.000      0.778      0.180          3            0    38.2   2.07   0.810
voi_cycle           0.900      0.807      0.156          2            0    29.5   2.60   0.755
hybrid              0.867      0.679      0.291          2            2    36.8   2.73   0.654
```

What this run says:

- one-shot retrieval misses many cross-domain facts;
- `oracle_profile` helps coverage but pollutes negative controls, so it is not a free win;
- `constraint_gate` recovers health/technical constraints without pinning a user profile;
- scripted mid-turn probes recover all required facts in this suite;
- `cyclic_3` matches `mid_turn` coverage with fewer calls and tokens;
- raising the cap to 10 (`cyclic_10`) does not help once early stopping works: the scripted probe list is the actual limit;
- `subgoal_recall` reaches the same coverage with fewer calls by reusing the parent goal in each subgoal query;
- `state_snapshot` reaches full coverage but is noisier and more polluted in the deterministic suite;
- `voi_cycle` trades a little coverage for lower pollution and fewer calls.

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

Current LLM results (`deepseek-chat`, 15 cases, 180 runs):

```text
strategy            coverage  precision  pollution  judge  facts  action  behavior  halluc  llm calls  retrievals  tokens
turn_once              0.133      0.691      0.297   3.47   0.33    1.00      1.00    0.13       1.00        1.00    16.4
pinned_policy          0.267      0.736      0.236   3.33   0.33    1.00      1.00    0.13       1.00        1.00    18.5
constraint_gate        0.333      0.691      0.297   4.00   0.53    1.00      1.00    0.07       1.00        1.00    19.6
entity_index           0.133      0.691      0.297   3.27   0.33    1.00      1.00    0.13       1.00        1.00    16.4
mid_turn               0.600      0.661      0.305   4.07   0.60    1.00      1.00    0.07       2.53        2.60    28.7
cyclic_3               0.600      0.714      0.244   3.93   0.60    1.00      1.00    0.07       3.07        3.07    28.2
cyclic_10              0.467      0.741      0.231   3.80   0.53    1.00      1.00    0.07       2.80        3.13    24.7
cyclic_summary_3       0.767      0.706      0.249   4.47   0.80    1.00      1.00    0.00       5.40        4.07    32.2
subgoal_recall         0.533      0.629      0.328   4.20   0.67    1.00      1.00    0.07       3.00        3.13    31.3
state_snapshot         1.000      0.778      0.180   4.87   0.87    1.00      1.00    0.00       1.00        2.07    38.2
voi_cycle              0.567      0.741      0.231   3.93   0.60    1.00      1.00    0.07       2.93        3.27    26.4
critic_cycle           0.867      0.718      0.251   4.67   0.87    1.00      1.00    0.00       4.13        5.80    35.4
```

Observations:

- `state_snapshot` had the best judge score (**4.87**) and full coverage, with only **1.00** LLM call; caveat: it uses the scripted probe list as its workspace actions, so it is a simulated state snapshot, not a full InfiAgent implementation;
- `critic_cycle` reached **4.67** judge and **0.867** coverage; the pure critic often found no gaps, so the final version falls back to a small checklist when the critic is silent;
- `cyclic_summary_3` is still strong (**4.47**) but costs **5.40** LLM calls;
- `subgoal_recall` is cheaper (**3.00** calls) and reaches **4.20**, but its subgoal planner misses cross-domain legal/tax facts;
- `voi_cycle` is cheap and precise, but the value threshold is still hand-tuned and loses coverage;
- `constraint_gate` remains the best one-call safety layer: **4.00** judge at **1.00** call;
- `cyclic_10` does not hit the cap: early stopping fires before round 10;
- the original early-stop code broke on the **first duplicate probe**, so later probes in the same round were never tried. It now tries all unique probes and stops only when the whole round adds nothing;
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
