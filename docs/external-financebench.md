# FinanceBench through the typed engine: protocol

Written 2026-11-29, before any run. Data: PatronusAI/financebench (Hugging Face, CC-BY-NC-4.0), the public
150 questions (`financebench_merged.jsonl`), read from a local copy and not redistributed.

**Why this set.** It is the most widely used public financial-QA set built from 10-K statements by people
(the 50 metrics-generated questions were extracted by hand from the statements as presented), so its gold is
independent of this system's own XBRL-built references. Most of it is outside this system's scope by design:
other companies, years before FY2019, 10-Q/8-K/earnings documents, narrative and judgment questions, and
metrics the ontology lacks (EBITDA, quick ratio, dividends, averages, CAGR).

**Scope, decided from question text only** (`data/eval/external/financebench_scope.json`):
- in scope (6): AMZN FY2019 net income; KO FY2021 cost of revenue as % of revenue; COST FY2021 total assets;
  PEP FY2021 capital expenditures; MSFT FY2022-FY2023 change in debt; VZ FY2021-FY2022 change in debt. The VZ
  gold counts short-term borrowings, which the ontology's long-term debt does not: a stated definition risk.
- numeric out of scope (46): the other metrics-generated questions.
- other out of scope (98): domain-relevant and novel-generated questions not in scope.

**System.** Arm T of step 2: frozen `qwen3:8b` planner with the v0.4 prompt, engine at the commit of the run
(v0.5 data-layer fixes included), 8B renderer. The narrative retrieval agent is not used.

**Reported.** In-scope correct / 6 against FinanceBench's answer with the tolerance in the scope file (the
answer's own rounding, or 2% for the two debt changes). For out-of-scope questions, the share the engine
refuses (any refusal or not-reported outcome) and a list of every question it answered anyway, each read by
hand to say whether the answer is a wrong forced fit or a legitimate partial answer. With n = 6 the in-scope
number is an existence check, not an accuracy estimate.
