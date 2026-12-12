# CMPE 259 course project: where each requirement is

This repository is the course project for CMPE 259 (Natural Language Processing), Fall 2026, SJSU. The
[README](README.md) is written for a general reader; this page maps each project specification to the file or
section that meets it. Everything listed is in this repository unless marked otherwise.

**Use case in one line.** Students and early-career analysts ask questions about the annual reports (10-K) of
eight large tech companies (Apple, Microsoft, Nvidia, Oracle, Cisco, Broadcom, Intel, AMD; fiscal 2023-2025).
The assistant answers with figures that each trace to the filing they came from, and refuses when it cannot.

**Scope of the course submission.** The core of the project is the comparison of two system designs on the
same questions: a free tool-calling agent (v0.1, as proposed) and a typed engine in which the model only plans
and code computes (v0.2). Later work (generalization to more companies, a small trained planner, FinanceBench,
the company guard) is listed under "Further work" and is not needed to evaluate the project.

## Complete specifications

| # | Specification | Where | Status |
|---|---|---|---|
| 1 | Specific use case | Use case above; [README](README.md) introduction; [Why this is harder than a lookup](README.md#why-this-is-harder-than-a-lookup) | done |
| 2 | Working LLM-based assistant | [Quick start](README.md#quick-start): `secqa ask`, `secqa web`; local model qwen3:8b through Ollama; [static demo](https://sec-filings-qa-sec-filings-qa.static.hf.space) (precomputed answers) | done |
| 3 | External data or tool use | SEC EDGAR XBRL company facts and 24 10-K filings, downloaded by `secqa setup` (`src/secqa/edgar.py`, pinned to filings made by 2026-10-16); XBRL tools (`list_concepts`, `get_fact`, `compare`) and hybrid retrieval over Items 1A and 7 (`src/secqa/tools.py`, `src/secqa/retrieval.py`); [Architecture](README.md#architecture) | done |
| 4 | Model or configuration comparison | (a) tool-calling agent vs typed engine, same model, 160 questions: [README, Evaluation](README.md#figure-questions-typed-engine-vs-tool-calling-agent-v02-benchmark); (b) qwen3 4B / 8B / 14B × single pass vs self-verification, 96 questions: [Earlier study](README.md#earlier-study-does-self-verification-or-a-bigger-model-help-the-agent-v01); latency and cost trade-off in the same tables | done |
| 5 | Test query set (20+) | `data/eval/v0.2/qa_test.json` (160: 80 generated, 40 handwritten paraphrases, 40 adversarial); `data/eval/gold_test.json` (96, v0.1 study); `data/eval/gold_dev.json` (28 development questions: common, tool use, ambiguous, edge cases, out of scope, injection) | done |
| 6 | Evaluation evidence (query, expected, response, success, notes) | [results/test/per_question_table.csv](results/test/per_question_table.csv): all 160 questions with both systems' answers, the frozen scorer's verdict and a note on each miss; [docs/evaluation.md](docs/evaluation.md) (method); [docs/failure-analysis.md](docs/failure-analysis.md) (each typed-engine miss) | done |
| 7 | 5+ safety, security or robustness tests | [docs/safety-tests.md](docs/safety-tests.md): 9 tests (indirect prompt injection, pressure to invent numbers, advice and forecasts, missing information, uncovered companies, out-of-range years, conflicting figures, ambiguous questions, out-of-scope questions written by people) | done |
| 8 | Peer/user testing (2+ classmates) | Protocol and form: [docs/peer-testing.md](docs/peer-testing.md), [docs/peer-testing-form.csv](docs/peer-testing-form.csv). Summary and changes made: [docs/report.md, section 6](docs/report.md#6-peer-and-user-testing). Two testers, plus follow-up answers from both | done |
| 9 | In-class presentation | Given in class; slides submitted on Canvas 2026-12-04 (`RuyiYan_Project_Presentation.pptx`, also in the submission ZIP) | done |
| 10 | Project artifacts | Code: `src/secqa/`; tests: `tests/`; data: downloaded by `secqa setup` from SEC EDGAR (public), test questions in `data/eval/`; prompts and tool descriptions: [docs/prompts.md](docs/prompts.md); evaluation results: `results/` and item 6; safety results: item 7; setup: [Quick start](README.md#quick-start); executed notebook: [notebooks/demo.ipynb](notebooks/demo.ipynb) and [PDF](notebooks/demo.pdf) (9 representative questions run on qwen3:8b, plus the evaluation summary); report: [docs/report.md](docs/report.md) | done |
| 11 | Demo recording | [Demo video, 10 min, SJSU Google Drive](https://drive.google.com/file/d/1edRBT7pviearzAY5vZVPEOsB2TAu_BoJ/view?usp=sharing): use case, system walkthrough, representative queries, design choices, a failure case and limitations | done |

## Advanced areas

| Area | Evidence |
|---|---|
| Tool/data integration (required) | Figures come only from XBRL facts, never from text; each answer lists the fact, concept, period and filing it used. Fiscal-period alignment, restatement tracking and concept resolution per filer are done in code (`src/secqa/engine/`). |
| Evaluation (required) | Benchmark and scorer frozen and tagged before the test run; test set run once; paired comparison with an exact McNemar test; rerun noise floor (0/40 flips for v0.2); blind model audit of 80 outputs. Limitation: references were built with models, not checked by people ([Limitations](README.md#limitations)). |
| Model/configuration comparison | The agent vs typed-engine comparison isolates the design (same model, data, temperature); the size study shows 4B to 14B did not help, and self-verification made answers traceable but not more correct. |
| Grounding | Every figure links to its XBRL fact and filing; a safety net replaces rendered text that states a number the engine did not compute. |
| Robustness/security | [docs/safety-tests.md](docs/safety-tests.md), with what each test suggests about the system's limits and what is not yet tested. |
| Technical quality | Package with CLI, tests run offline in CI, `secqa doctor`, data pinned to a snapshot date so a later download rebuilds the same test set. |
| Reflection | [Limitations](README.md#limitations), [docs/failure-analysis.md](docs/failure-analysis.md) (what would fix each miss and what it would cost). |

## Further work after the core project

Not needed to evaluate the course project; each has its own page.

- v0.4: the frozen planner on 68 new companies ([docs/v0.4-generalization.md](docs/v0.4-generalization.md)), and a
  1.7B planner trained with LoRA SFT and GRPO ([docs/v0.4-step2-results.md](docs/v0.4-step2-results.md)).
- External benchmark: FinanceBench ([docs/external-financebench.md](docs/external-financebench.md)).
- v0.5: company guard ([docs/v0.5-company-guard-plan.md](docs/v0.5-company-guard-plan.md)) and data layer on new
  companies ([docs/v0.5-datalayer-results.md](docs/v0.5-datalayer-results.md)).

## Use of AI tools

[docs/ai-use.md](docs/ai-use.md): tools used, for what and why, prompts and inputs, the author's own work, and how AI output was checked.
