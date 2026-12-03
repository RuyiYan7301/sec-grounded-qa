# Frontier-model baseline: protocol

Written on 2026-12-03, after a 10-question pilot on the dev split and before any frontier run on the test split.

## Question

How do a hosted frontier model given this project's tools, and the same model with no tools, compare with the
typed engine (qwen3:8b, 145/160) and the v0.1 agent (qwen3:8b, 71/160) on the frozen 160-question test split?

## Arms

| Arm | System | Model |
|---|---|---|
| T | typed engine, frozen test run (`results/test/pipeline/run_61b72567_20261116T174624Z.json`) | qwen3:8b |
| A | v0.1 agent, frozen test run | qwen3:8b |
| F-own | the frozen v0.1 agent code and prompts, verify mode, the frontier model in place of qwen3:8b (also as its own judge) | claude-sonnet-5-5 |
| F-closed | the model alone, no tools, no data (memory probe) | claude-sonnet-5-5 |

Harness: `python -m secqa.evaluation.run_frontier --arm {own,closed} --model claude-sonnet-5-5 --split test`
with `SECQA_BACKEND=anthropic`. The model runs at its default settings (adaptive thinking, default effort).
Each arm runs once on the test split. A provider error is recorded as a wrong answer, not retried.

Not in this round: the same model with edgartools (planned arm F-edgar), and a second model family.

## Scoring

1. **Headline: the frozen scorer (2.1)**, unchanged, the same adapter as the v0.1 arm (evidence = facts the
   agent's tools returned). Reported with McNemar against T and against A.
2. **Adjudicated score, reported next to it, never instead of it.** The strict scorer was written for this
   project's answer style. In the pilot it marked one answer wrong that states the gold figure (2.5% vs 2.489%,
   flagged "contradiction"). Every item where F-own and T disagree is adjudicated by a person who sees the
   question, the gold and the answer, not the system name, by one rule: the answer states the gold figure
   (within the item's tolerance) for the right company, metric and fiscal year, or correctly declines when the
   gold outcome is a refusal. Adjudication has not been done yet.
3. Also reported per arm: cost (list price), tokens, latency, refusal accuracy, required-warning recall.

## Known biases

- The gold is the 2026-10-16 snapshot; a model answering from memory may give a figure later restated.
- F-own runs this project's v0.1 prompts, which forbid stating any number a tool did not return (so the model
  will not subtract two values it looked up; pilot item A-dev-gen-017). That is the v0.1 design, not a limit of
  the model. A frontier model with its own prompt and a calculator would likely do better on change questions.
- T was developed on the dev split, so the pilot comparison (T 10/10 on the same 10 dev items) is not a fair one.

## Pilot (dev split, 10 questions spread over the file)

| Arm | Correct (strict) | Cost | Tokens in / out | Time |
|---|---|---|---|---|
| T (qwen3:8b) | 10/10 | local | | |
| F-own (Sonnet 5.5) | 8/10 | $0.34 | 125,916 / 8,468 | 79 s |
| F-closed (Sonnet 5.5) | 4/10 | $0.05 | 967 / 5,297 | 46 s |

Projected test-split cost at the pilot's rate: about $5.40 (F-own) and $0.90 (F-closed).

## Test split (2026-12-03), incomplete

**F-closed, complete: 50/160** (generated 28/80, handwritten 18/40, adversarial 4/40), $0.80, no errors.
T 145/160 and A 71/160 on the same questions. Paired: T right and F-closed wrong on 95, the reverse on 0
(exact McNemar p = 5e-29); against A, 22 vs 43 (p = 0.013). Strict scorer; not adjudicated.

**F-own, incomplete: 93 of 160 items ran.** The Anthropic account ran out of credit at the 94th item; the other
67 ended in HTTP 400 "credit balance is too low". That is a failed run, not 67 wrong answers, so no 160-item
score is reported. The errored items will be re-run with `--retry-errors` (the new file names the one it
completes); the 93 finished items are kept as they are. $2.91 for the 93 items.

On the 93 finished items (80 generated, 13 handwritten; no adversarial items, so this is the easy end of the
file): F-own 72, T 93, A 50, F-closed 35. Of F-own's 21 misses under the strict scorer, unadjudicated:

- 8 are change questions where F-own gave both reported values but not the difference, because the v0.1
  prompt forbids stating a number no tool returned (the v0.1 design; see Known biases);
- 4 are answers its own verify step withheld ("I could not verify an answer...");
- 7 are marked "contradiction" or "missing" with a figure stated; some look right to a reader (A-test-gen-054
  says 30.2% for a gold of 30.19%; A-test-han-005 gives the gold $43.151B) and some are wrong (A-test-gen-013
  reports equity including noncontrolling interests, $126.4B, where the gold is $114.3B). These are what the
  adjudication step is for;
- 2 say the figure is not reported: free cash flow (A-test-han-007, which the gold computes) and Microsoft's
  cost of revenue (A-test-gen-023).
