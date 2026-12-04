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
- `pinned_profile` — always inject pinned profile/policy records, plus one retrieval.
- `entity_index` — retrieve records matching query entities, plus one retrieval.
- `mid_turn` — retrieve for the original query and every scripted or LLM-generated mid-generation probe.
- `cyclic_3` — up to 3 retrieval cycles. A cycle stops early if a new probe returns only records that were already seen and used.
- `hybrid` — pinned records + entity retrieval + up to two probes.

The `cyclic_3` strategy implements the "generate → retrieve → continue, max 3 cycles, stop on duplicate retrieval" idea.

## Deterministic results

No API key needed. BM25 with scripted probes.

```text
strategy         coverage  precision  pollution  forbidden  unnecessary  tokens  calls  score
turn_once           0.133      0.691      0.297          1            0    16.4   1.00  -0.049
pinned_profile      0.433      0.617      0.352          1            2    24.9   1.00   0.224
entity_index        0.133      0.691      0.297          1            0    16.4   1.00  -0.049
mid_turn            1.000      0.807      0.165          2            0    35.9   2.93   0.851
cyclic_3            1.000      0.812      0.158          2            0    34.7   2.73   0.854
hybrid              0.867      0.679      0.291          2            2    36.8   2.73   0.654
```

What this run says:

- one-shot retrieval misses many cross-domain facts;
- always injecting the profile helps coverage but pollutes negative controls;
- scripted mid-turn probes recover all required facts in this suite;
- `cyclic_3` matches `mid_turn` coverage with fewer calls and tokens;
- on the pollution stress case, `cyclic_3` used **57 tokens / 3 calls** versus **75 tokens / 5 calls** for `mid_turn`, with the same coverage.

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

Current LLM results (`deepseek-chat`, 15 cases, 75 runs):

```text
strategy         coverage  precision  pollution  judge  facts  action  behavior  halluc  llm calls  retrievals  tokens
turn_once           0.133      0.691      0.297   3.33   0.40    1.00      0.93    0.13       1.00        1.00    16.4
pinned_profile      0.433      0.617      0.352   3.73   0.53    1.00      1.00    0.07       1.00        1.00    24.9
entity_index        0.133      0.691      0.297   3.60   0.40    1.00      1.00    0.13       1.00        1.00    16.4
mid_turn            0.467      0.709      0.273   3.27   0.40    1.00      0.93    0.13       2.07        2.20    22.3
cyclic_3            0.600      0.698      0.257   3.33   0.40    1.00      1.00    0.13       2.13        2.47    26.9
```

Observations:

- `pinned_profile` is cheap and strong on stable facts; it solved the restaurant case by always keeping allergy and cuisine preference in context;
- `cyclic_3` recovered more required context than `mid_turn`, but not always better answers; retrieval coverage is not answer usage;
- in `allergy_lunch`, the allergy fact reached the context for `mid_turn` and `cyclic_3`, but the generated answer still ignored it;
- in `restaurant_menu_allergy`, `cyclic_3` produced the intended answer: Italian restaurant, nut-free dishes, explicit warnings about nut dishes;
- ambiguity is where mid-turn recall helps most: `two_contacts` needs both people in context before the model can ask the right clarifying question.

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
