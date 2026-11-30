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

## Results (2026-11-29, run at `3174073`, `results/external/financebench/`)

| | result |
|---|---|
| in scope, correct | **3/6** (AMZN net income, COST total assets, MSFT debt change) |
| numeric out of scope, refused | **41/46** |
| other out of scope, refused | **87/98** |

In-scope misses, one per cause:
- KO COGS % margin: the planner wrote a `fact_lookup` of cost of revenue (15,357M) instead of a ratio. Planner error.
- PEP FY2021 capex: the engine returns 4,625M, the line "Capital spending" in the 10-K; FinanceBench's answer is
  "$4.60" (billions, two decimals), which 4,625 does not round to. Scored wrong under the stated tolerance; the
  reference looks truncated, not the engine.
- VZ change in debt: not_reported. Verizon tags no `LongTermDebt` total, only
  `LongTermDebtAndCapitalLeaseObligations...` concepts (the CVS case in the v0.5 next-round list), and the
  FinanceBench answer uses total debt including short-term borrowings, which the ontology does not define.

The 16 out-of-scope questions not refused, each read by hand:
- **Another company substituted (6, silent wrong):** Best Buy -> BMY, Block -> BMY, General Mills -> MMM, Nike -> NFLX
  (the plan's assumption says "Nike's ticker is NFLX"), JPMorgan -> JNJ ("JPM is likely a typo for JNJ"), American
  Express -> AMT. None of these companies is in the universe. The planner's output is constrained to the schema:
  the answer branch's company field is an enum of the 85 tickers, and the refusal branch has no reason for "a
  company not covered" (only out_of_ontology, not_reported, unsupported, out_of_range, unsupported_operation).
  The model chose the nearest ticker in 6 of these cases rather than a generic refusal. Consistent with the
  constraint shaping the failure; not tested by a run without it.
- **Another metric or operation substituted (5, silent wrong):** PepsiCo restructuring costs -> R&D; Lockheed
  2-year revenue CAGR -> total percent change; J&J Q2 net margin (an earnings release) -> annual net margin; Pfizer
  PP&E growth -> operating cash flow growth; Adobe FCF conversion -> FCF growth.
- **Legitimate partial answers (4):** Adobe operating margin change (-2.12 pp; FinanceBench: 36.8% -> 34.6%),
  Boeing gross margin change, J&J gross margin change and AMD revenue change, each the number a "what drove /
  is it improving" question rests on, without the narrative.
- **Executor error (1):** J&J US vs international sales growth (a segment split the engine has no data for).

So on out-of-scope questions the engine refuses 128/144 (89%), answers 4 usefully, and gives 11 wrong answers
(7.6%) whose plan states the substitution in its assumptions but whose answer does not flag it.

**What follows:** (1) company names should be resolved deterministically before planning, with an explicit
"company not covered" refusal, instead of letting a schema enum force a choice; (2) a stated assumption that
changes the metric, operation or company should surface as a warning in the answer. Both are measurable only on
new questions, not on these 150.
