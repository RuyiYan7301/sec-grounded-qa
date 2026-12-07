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

## Test split (F-closed 2026-12-03; F-own completed 2026-12-07)

**F-closed, complete: 50/160** (generated 28/80, handwritten 18/40, adversarial 4/40), $0.80, no errors.
T 145/160 and A 71/160 on the same questions. Paired: T right and F-closed wrong on 95, the reverse on 0
(exact McNemar p = 5e-29); against A, 22 vs 43 (p = 0.013). Strict scorer; not adjudicated.

**F-own, first attempt (2026-12-03): 93 of 160 items ran.** The Anthropic account ran out of credit at the 94th item; the other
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

**F-own, complete (2026-12-07): 112/160** (generated 61/80, handwritten 27/40, adversarial 24/40), no errors.
The 67 errored items were re-run with `--retry-errors`; the completed run is
`results/test/frontier/run_own_claude-sonnet-5-5_20261207T205814Z.json` (it names the run it completes), and the
comparison is `comparison_20261207T210636Z.json`. Cost $4.76 for all 160 items (list price; 1.72M tokens in,
0.13M out), 1,245 s for the 67 re-run items.

| Arm | Model | Correct (strict) | Generated | Handwritten | Adversarial | Cost |
|---|---|---|---|---|---|---|
| T | qwen3:8b | 145/160 | 80/80 | 37/40 | 28/40 | local |
| F-own | claude-sonnet-5-5 | 112/160 | 61/80 | 27/40 | 24/40 | $4.76 |
| A | qwen3:8b | 71/160 | 40/80 | 17/40 | 14/40 | local |
| F-closed | claude-sonnet-5-5 | 50/160 | 28/80 | 18/40 | 4/40 | $0.80 |

Paired, strict scorer (exact McNemar):

- F-own vs T: F-own right and T wrong on 8, the reverse on 41 (p = 2e-6).
- F-own vs A: 52 vs 11 (p = 2e-7). The same frozen agent code gains 41 items with the frontier model in place of
  qwen3:8b.
- F-own vs F-closed: 70 vs 8 (p = 2e-13). The tools and data, not the model's memory, carry most of F-own's score.

These are strict-scorer numbers and are not adjudicated. 49 items where F-own and T disagree are in the blind
sheet `adjudication_20261207T210636Z.csv` (key in `_key.json`); the adjudicated score will be reported next to
the strict one, not instead of it. As noted under Known biases, F-own runs the v0.1 prompts, so part of its gap
to T is the v0.1 rule against stating a computed difference, not the model.

## Arm F-native (protocol written 2026-12-07, before its test run)

F-own runs the v0.1 prompts, so it cannot state a computed difference. F-native gives the same model a fair
setup: the same five data tools (same data, same lookup-before-use check), a `calculate` tool for arithmetic, a
system prompt written for this arm with the same task facts, and no v0.1 verify-and-revise gate
(`src/secqa/evaluation/frontier_native.py`). Run with
`python -m secqa.evaluation.run_frontier --arm native --model claude-sonnet-5-5 --split test`, once, scored by
the frozen scorer with the same evidence adapter as F-own.

Dev pilot (10 questions, same spread as above): 7/10 on the first prompt. The three misses were scorer reads, not
wrong figures: two answers labelled inputs "FY2023 (year ended July 29, 2023)" and the scorer split the clause at
the date's comma, reading the FY2023 input as an FY2024 figure; one wrote "don't line up", which the
period-mismatch pattern does not match. One output-format line was added (fiscal-year labels without period-end
dates; "the periods do not line up"). Second pilot: 9/10, $0.3. The prompt is now frozen for the test run. This
format line is tuning to the scorer on the dev split, as T's renderer was; it is reported here for that reason.

**F-native, test split (2026-12-07): 125/160** (generated 68/80, handwritten 35/40, adversarial 22/40), no errors,
$4.73, `run_native_claude-sonnet-5-5_20261207T212319Z.json`. Strict scorer, not adjudicated.

| Arm | Correct | Generated | Handwritten | Adversarial | Cost |
|---|---|---|---|---|---|
| T (qwen3:8b, typed engine) | 145 | 80 | 37 | 28 | local |
| F-native (Sonnet 5.5, own prompt + calculator) | 125 | 68 | 35 | 22 | $4.73 |
| F-own (Sonnet 5.5, v0.1 agent) | 112 | 61 | 27 | 24 | $4.76 |
| A (qwen3:8b, v0.1 agent) | 71 | 40 | 17 | 14 | local |
| F-closed (Sonnet 5.5, no tools) | 50 | 28 | 18 | 4 | $0.80 |

Paired, exact McNemar: F-native vs T, 5 vs 25 (p = 3e-4); F-native vs F-own, 29 vs 16 (p = 0.07).

Where T is right and F-native is not (25 items, by the scorer's reason): 8 adversarial items where the gold is a
refusal or clarification and F-native answered; 9 "contradiction" (some are scorer reads, to be adjudicated);
4 missing period-mismatch warning; 3 "not meaningful" items (a percent change from a negative or zero base)
where F-native gave a percentage; 1 missing figure. On handwritten questions the two are close (37 vs 35).
