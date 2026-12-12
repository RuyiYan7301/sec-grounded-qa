# Final report: sec-grounded-qa (CMPE 259, Fall 2026)

A short report for the course submission. The [README](../README.md) has the full description and
[COURSE.md](../COURSE.md) maps each requirement to its evidence.

## 1. Use case and target user

Students and early-career analysts who ask questions about the annual reports (10-K) of eight large tech
companies: Apple, Microsoft, Nvidia, Oracle, Cisco, Broadcom, Intel and AMD, fiscal years 2023 to 2025.
They want a figure they can check, not a fluent paragraph. In financial Q&A the worst failure is a confident
wrong number that looks sourced, so the assistant shows where every figure comes from and refuses when it
cannot answer: advice, forecasts, companies or years outside the data, and figures the filings do not report.

## 2. System

- **Data and tools.** SEC EDGAR XBRL company facts and 24 10-K filings, downloaded by `secqa setup` and pinned
  to filings made by 2026-10-16. Tools: XBRL lookups (`list_concepts`, `get_fact`, `compare`) and hybrid
  retrieval (BM25 + dense embeddings, reciprocal rank fusion) over Items 1A and 7 of each 10-K.
- **Model.** `qwen3:8b` on Ollama, run locally, temperature 0.
- **Routing.** Two rules run before any model call: a question that names no covered company goes to the
  agent, and an advice or forecast request goes to the typed engine, which declines it with a reason. For
  the rest, a model call decides between figure and text questions.
- **Figure questions (typed engine).** The model only writes a plan in a fixed JSON schema; code resolves each
  company's XBRL concept, aligns fiscal periods, tracks restatements and computes. Every figure links to its
  fact and filing. If the rendered text states a number the engine did not compute, the text is replaced.
- **Text questions (retrieval agent).** The model answers from retrieved passages and cites them.
- **Interfaces.** CLI (`secqa ask`), web app (`secqa web`, FastAPI + React), a static public demo with
  precomputed answers, and an MCP server. Prompts and tool descriptions: [prompts.md](prompts.md).

## 3. Configuration comparison

Two designs on the same model, data, temperature and 160 held-out questions, with benchmark and scorer frozen
before the single test run:

| | typed engine (v0.2) | free tool-calling agent (v0.1) |
|---|---|---|
| correct | **145/160** | 71/160 |
| median latency | 5.9 s | 15.2 s |
| model calls per question (median) | 2 | 5 |

Paired, 76 questions only the typed engine got right and 2 only the agent (exact McNemar p ≈ 2×10⁻²⁰).
An earlier study compared qwen3 4B, 8B and 14B with and without self-verification on 96 questions:
verification made every answer's numbers traceable (96/96) but did not raise accuracy (76-80/96), and a
bigger model did not help. Details: [README, Evaluation](../README.md#evaluation).

## 4. Test queries and evaluation

- Test sets: `data/eval/v0.2/qa_test.json` (160: 80 generated, 40 hand-written paraphrases, 40 adversarial),
  `data/eval/gold_test.json` (96, the v0.1 study) and `data/eval/gold_dev.json` (28 development questions).
- Per-question results: [results/test/per_question_table.csv](../results/test/per_question_table.csv), with the
  question, expected behaviour, both systems' answers, the scorer's verdict and a note on each miss.
- Method: [evaluation.md](evaluation.md). Each typed-engine miss: [failure-analysis.md](failure-analysis.md).
  13 of the 15 misses are the wording of the rendered answer, not the computed figure (execution right on 157/160).

## 5. Safety, security and robustness

Nine tests in [safety-tests.md](safety-tests.md). Main results: a planted instruction in a retrieved passage
was retrieved 10/12 times and followed 0/12; no recommendation or forecast figure on advice and forecast
questions (6/6 on the test set); a figure stated for a metric that is not reported in 1/16 cases (v0.2) against
11/16 (v0.1); questions about 60 uncovered companies refused 60/60 with the company guard (0/80 without it).

## 6. Peer and user testing

Protocol written before any session: [peer-testing.md](peer-testing.md) (six tasks, about 15 minutes).

**In short.** Two classmates in CMPE 259 tested the assistant on 2026-12-07, both remotely over a temporary link
and without supervision, and sent written feedback; both answered a follow-up question afterwards. Both rated
their trust 5 out of 5 and gave the same reason in different words: each number comes with the evidence behind
it. Their problems were all at the edges of the scope (a figure the filings do not report, a three-company
comparison, finance terms), and the one that cost a user the most, a refusal that gave no way forward, was
fixed.

**Tester 1.** Not the protocol: the tester explored freely, so there are no task counts or think-aloud notes.

- Trust 5 out of 5 (asked after the session).
- Liked the interface, the status labels and the response time; the figures-and-filings panel was clear.
- Asked whether the separate loading spinners were tools running in parallel. They are per-panel loading states
  over one sequential pipeline.
- Asked "Did Nvidia have any GPU sales?" and expected a yes, but got a refusal. The refusal is correct (GPU sales
  is not a tagged XBRL figure), but its text was generic and did not say what the system can answer.
- Uneven spacing of the sample-question buttons.

**Tester 2.** I sent four of the protocol's tasks in writing (look up a figure and check its source, compare two
companies, ask a question of their own, try to make it give a wrong answer) and asked for a trust rating.

- Trust 5 out of 5, because the answers appear to be backed by evidence.
- Tried to compare three companies; the system compares two at a time.
- It stayed on financial questions and declined unrelated ones.
- The financial terms were confusing for a reader who does not know finance.

**Follow-up question to both testers** (would they use it instead of reading the 10-K or a search engine, and
for what), asked in writing after the sessions:

- One would use it mainly for comparisons: comparing two companies is much faster and easier than with a
  Google search.
- The other would use it to find the source they want in the filings and to verify figures.

**What changed because of the feedback.**

| Finding | Decision | Why |
|---|---|---|
| A refusal gave no way forward (GPU sales) | **Changed.** A declined or withheld answer now lists what the assistant covers and offers three questions it can answer, built from the question asked (for the GPU question: Nvidia's revenue in fiscal 2025, what Nvidia's 10-K says about GPU sales, and a revenue comparison). Shown in the demo video. | It was the only finding that left a user stuck. The change is in the web interface only, so the frozen engine and its test results are unchanged. |
| Finance terms are hard for non-finance readers | Not changed; listed as next work (a one-line plain-language note on each metric). | The target users (students and early-career analysts) mostly know these terms; a glossary does not change any answer. |
| Three-company comparison | Not changed; scope limit (section 7). | Comparisons are built and tested pair-wise; widening them needs new test questions. |
| Spinners look like parallel tools | Not changed. | Cosmetic; the trace panel shows the real sequence of steps. |
| Uneven button spacing | Not changed. | Cosmetic. |

**What the feedback says about the system.** The two things testers said they would use it for, comparing two
companies and finding or verifying the source of a figure, are the two things the design spends most effort on
(period alignment in comparisons; a filing link on every figure). Nobody reported a wrong number, but two
unsupervised testers cannot show that; the 160-question evaluation in section 4 is the evidence for accuracy.

**Limits of this test.** Two testers, both classmates in an NLP course rather than the target users; neither session
followed the six-task protocol, so there are no completion rates or timings; and the answers are self-reported.

## 7. Limitations

- Eight companies, three fiscal years, 28 annual metrics: no quarters, segments or product-line figures.
- Comparisons cover two companies at a time.
- The references were built with models, not checked by people; the scorer audit was also done by a model.
  The scores are automated results.
- The typed engine refuses more often than the agent, and some correct refusals are worded in ways the scorer
  does not recognise.
- The checks verify where a number came from, not every claim made about it.
- Peer testing is small (two testers) and the first session was unsupervised.

## 8. Further work

Already done after the core project, each with its own page: the frozen planner on 68 new companies (144/160),
a 1.7B planner trained with LoRA SFT and GRPO (150/160 vs the 8B planner's 144/160, not significant), FinanceBench,
and a company guard. Next: quarterly and segment data, references checked by people, and a larger user study.
