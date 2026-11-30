# Human verification worksheet: data/eval/v0.2/qa_test.json

For each item, open the filing link, find the statement line, and record in verdicts.csv whether the expected answer is right. For refusals (not_reported, out_of_range, ...), check that the refusal is the right response. Judge from the filing, not from this worksheet's excerpts alone.

## A-test-gen-001  (generated)

**Q:** How much was Broadcom's operating income in FY2023?

**Expected outcome:** answer

**Expected value:** $16,207.0 million (16,207,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AVGO operating_income FY2023** (period ending 2023-10-29): $16,207.0 million (16,207,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general and administrative 4,211 4,959 1,592
  Amortization of acquisition-related intangible assets 2,031 3,244 1,394
  Restructuring and other charges 591 1,533 244
  Total operating expenses 17,810 19,046 8,483
> Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512

  Amortization of acquisition-related intangible assets 8,062 9,267 3,247
  Stock-based compensation 7,568 5,670 2,171
  Restructuring and other charges 667 1,787 248
  Acquisition-related costs 216 549 252
> Operating income $ 25,484 $ 13,463 $ 16,207
  Geographic Information
  Net revenue by country is based primarily on the geographic shipment or delivery location as specified by the distributors, OEMs, contract manufacturers, channel partners, or software customers who purchased our products
```

## A-test-gen-002  (generated)

**Q:** What was AMD's stock-based compensation expense in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $1,407.0 million (1,407,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD share_based_compensation FY2024** (period ending 2024-12-28): $1,407.0 million (1,407,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Balance, end of period $ 17 $ 17 $ 17
  Additional paid-in capital
  Balance, beginning of period $ 61,362 $ 59,676 $ 58,005
  Common stock issued under employee equity plans 285 279 273
> Stock-based compensation 1,638 1,407 1,384
  Issuance of common stock to settle convertible debt — — 1
  Reissuance of treasury stock 80 — —

  Income from discontinued operations, net of tax (66) — —
  Adjustments to reconcile net income to net cash provided by operating activities:
  Depreciation and amortization 750 671 642
  Amortization of acquisition-related intangibles 2,254 2,393 2,811
> Stock-based compensation 1,638 1,407 1,384
  (Gains) losses on long-term investments, net (341) — (1)
  Deferred income taxes 248 (1,163) (1,019)

  2023
  (In millions)
  Operating loss:
  Amortization of acquisition-related intangibles $ 2,254 $ 2,394 $ 2,811
> Stock-based compensation expense 1,638 1,407 1,384
  Acquisition-related and other costs 228 186 258
  Restructuring charges — 186 —
```

## A-test-gen-003  (generated)

**Q:** How much was Nvidia's selling, general and administrative expense in FY2023?

**Expected outcome:** answer

**Expected value:** $2,440.0 million (2,440,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA selling_general_administrative FY2023** (period ending 2023-01-29): $2,440.0 million (2,440,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of revenue 32,639 16,621 11,618
  Gross profit 97,858 44,301 15,356
  Operating expenses
  Research and development 12,914 8,675 7,339
> Sales, general and administrative 3,491 2,654 2,440
  Acquisition termination cost — — 1,353
  Total operating expenses 16,405 11,329 11,132
```

## A-test-gen-004  (generated)

**Q:** What was Apple's net cash from operating activities in fiscal 2023?

**Expected outcome:** answer

**Expected value:** $110,543.0 million (110,543,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_cash_flow FY2023** (period ending 2023-09-30): $110,543.0 million (110,543,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Inventories 1,400 (1,046) (1,618)
  Other current and non-current assets (9,197) (11,731) (5,684)
  Accounts payable 902 6,020 (1,889)
  Other current and non-current liabilities (11,076) 15,552 3,031
> Cash generated by operating activities 111,482 118,254 110,543
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
```

## A-test-gen-005  (generated)

**Q:** What was Apple's selling, general and administrative expense in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $26,097.0 million (26,097,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL selling_general_administrative FY2024** (period ending 2024-09-28): $26,097.0 million (26,097,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses for 2025, 2024 and 2023 were as follows (dollars in millions):
  2025 Change 2024 Change 2023
  Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
> Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932
  Percentage of total net sales 7 % 7 % 7 %
  Total operating expenses $ 62,151 8 % $ 57,467 5 % $ 54,847

  Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
> Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
```

## A-test-gen-006  (generated)

**Q:** How much was AMD's weighted-average basic shares outstanding in FY2024?

**Expected outcome:** answer

**Expected value:** 1,620,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD weighted_shares_basic FY2024** (period ending 2024-12-28): 1,620,000,000 shares
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings from continuing operations - diluted $ 2.61 $ 1.00 $ 0.53
  Earnings from discontinued operations - diluted 0.04 — —
  Diluted earnings per share $ 2.65 $ 1.00 $ 0.53
  Shares used in per share calculation
> Basic 1,624 1,620 1,614
  Diluted 1,636 1,637 1,625
  See accompanying notes to the Consolidated Financial Statements.

  December 27, 2025 December 28, 2024
  Cost/ Amortized Cost Gross Unrealized Gains Gross Unrealized Losses Estimated Fair Value Cost/ Amortized Cost Gross Unrealized Gains Gross Unrealized Losses Estimated Fair Value
  (in millions) (in millions)
  Money market funds $ 620 $ — $ — $ 620 $ 1,496 $ — $ — $ 1,496
> Corporate debt securities 4,974 2 — 4,976 1,621 — (1) 1,620
  U.S. government and agency securities 3,065 2 — 3,067 544 — — 544
  Non-U.S. government and agency securities 501 — — 501 195 — — 195

  Income from continuing operations $ 4,269 $ 1,641 $ 854
  Income from discontinued operations 66 — —
  Net income $ 4,335 $ 1,641 $ 854
  Denominator
> Basic weighted average shares 1,624 1,620 1,614
  Potentially dilutive shares from employee equity plans 12 17 11
  Diluted weighted average shares 1,636 1,637 1,625
```

## A-test-gen-007  (generated)

**Q:** Report Apple's operating income for fiscal year 2025.

**Expected outcome:** answer

**Expected value:** $133,050.0 million (133,050,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_income FY2025** (period ending 2025-09-27): $133,050.0 million (133,050,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (95,699) (58,617) (35,141) (13,779) (17,724) — (220,960)
  Research and development — — — — — (34,550) (34,550)
  Selling and marketing (10,174) (4,676) (2,319) (969) (1,386) — (19,524)
  General and administrative — — — — — (8,077) (8,077)
> Operating income/(loss) $ 72,480 $ 47,739 $ 26,917 $ 13,955 $ 14,586 $ (42,627) $ 133,050
  2024
  Americas Europe
```

## A-test-gen-008  (generated)

**Q:** How much was Apple's net cash from operating activities in FY2025?

**Expected outcome:** answer

**Expected value:** $111,482.0 million (111,482,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_cash_flow FY2025** (period ending 2025-09-27): $111,482.0 million (111,482,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Inventories 1,400 (1,046) (1,618)
  Other current and non-current assets (9,197) (11,731) (5,684)
  Accounts payable 902 6,020 (1,889)
  Other current and non-current liabilities (11,076) 15,552 3,031
> Cash generated by operating activities 111,482 118,254 110,543
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
```

## A-test-gen-009  (generated)

**Q:** Report AMD's cost of revenue for fiscal year 2024.

**Expected outcome:** answer

**Expected value:** $13,060.0 million (13,060,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD cost_of_revenue FY2024** (period ending 2024-12-28): $13,060.0 million (13,060,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except per share amounts)
  Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
> Total cost of sales 17,487 13,060 12,220
  Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
```

## A-test-gen-010  (generated)

**Q:** What was Intel's gross profit in fiscal 2023?

**Expected outcome:** answer

**Expected value:** $21,711.0 million (21,711,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC gross_profit FY2023** (period ending 2023-12-30): $21,711.0 million (21,711,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
> Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
  Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %

  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
> Gross profit 18,375 17,345 21,711
  Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
```

## A-test-gen-011  (generated)

**Q:** Report AMD's weighted-average diluted shares outstanding for fiscal year 2025.

**Expected outcome:** answer

**Expected value:** 1,636,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD weighted_shares_diluted FY2025** (period ending 2025-12-27): 1,636,000,000 shares
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings from discontinued operations - diluted 0.04 — —
  Diluted earnings per share $ 2.65 $ 1.00 $ 0.53
  Shares used in per share calculation
  Basic 1,624 1,620 1,614
> Diluted 1,636 1,637 1,625
  See accompanying notes to the Consolidated Financial Statements.
  58

  Net income $ 4,335 $ 1,641 $ 854
  Denominator
  Basic weighted average shares 1,624 1,620 1,614
  Potentially dilutive shares from employee equity plans 12 17 11
> Diluted weighted average shares 1,636 1,637 1,625
  Earnings per share:
  Earnings per share from continuing operations - basic $ 2.63 $ 1.01 $ 0.53
```

## A-test-gen-012  (generated)

**Q:** How much was Apple's income tax expense in FY2023?

**Expected outcome:** answer

**Expected value:** $16,741.0 million (16,741,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL income_tax_expense FY2023** (period ending 2023-09-30): $16,741.0 million (16,741,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Apple Inc. | 2025 Form 10-K | 24
  Provision for Income Taxes
  Provision for income taxes, effective tax rate and statutory federal income tax rate for 2025, 2024 and 2023 were as follows (dollars in millions):
  2025 2024 2023
> Provision for income taxes $ 20,719 $ 29,749 $ 16,741
  Effective tax rate 15.6 % 24.1 % 14.7 %
  Statutory federal income tax rate 21 % 21 % 21 %

  Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
> Provision for income taxes 20,719 29,749 16,741
  Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:

  Foreign:
  Current 8,891 25,483 8,750
  Deferred 604 347 669
  Total 9,495 25,830 9,419
> Provision for income taxes $ 20,719 $ 29,749 $ 16,741
  Foreign pretax earnings were $82.0 billion, $77.3 billion and $72.9 billion in 2025, 2024 and 2023, respectively.
  Apple Inc. | 2025 Form 10-K | 40
```

## A-test-gen-013  (generated)

**Q:** What was Intel's total stockholders' equity at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $114,281.0 million (114,281,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC stockholders_equity FY2025** (period ending 2025-12-27): $114,281.0 million (114,281,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Preferred stock, $0.001 par value, 50 shares authorized; none issued — —
  Common stock, $0.001 par value, 10,000 shares authorized; 4,994 shares issued and outstanding (4,330 issued and outstanding in 2024) and capital in excess of par value 65,185 50,949
  Accumulated other comprehensive income (loss) 113 (711)
  Retained earnings 48,983 49,032
> Total Intel stockholders' equity 114,281 99,270
  Non-controlling interests 12,079 5,762
  Total stockholders' equity 126,360 105,032
```

## A-test-gen-014  (generated)

**Q:** How much was AMD's stock-based compensation expense in FY2025?

**Expected outcome:** answer

**Expected value:** $1,638.0 million (1,638,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD share_based_compensation FY2025** (period ending 2025-12-27): $1,638.0 million (1,638,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Balance, end of period $ 17 $ 17 $ 17
  Additional paid-in capital
  Balance, beginning of period $ 61,362 $ 59,676 $ 58,005
  Common stock issued under employee equity plans 285 279 273
> Stock-based compensation 1,638 1,407 1,384
  Issuance of common stock to settle convertible debt — — 1
  Reissuance of treasury stock 80 — —

  Income from discontinued operations, net of tax (66) — —
  Adjustments to reconcile net income to net cash provided by operating activities:
  Depreciation and amortization 750 671 642
  Amortization of acquisition-related intangibles 2,254 2,393 2,811
> Stock-based compensation 1,638 1,407 1,384
  (Gains) losses on long-term investments, net (341) — (1)
  Deferred income taxes 248 (1,163) (1,019)

  2023
  (In millions)
  Operating loss:
  Amortization of acquisition-related intangibles $ 2,254 $ 2,394 $ 2,811
> Stock-based compensation expense 1,638 1,407 1,384
  Acquisition-related and other costs 228 186 258
  Restructuring charges — 186 —
```

## A-test-gen-015  (generated)

**Q:** How much was Nvidia's research and development expense in FY2025?

**Expected outcome:** answer

**Expected value:** $12,914.0 million (12,914,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA research_and_development FY2025** (period ending 2025-01-26): $12,914.0 million (12,914,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Jan 25, 2026 Jan 26, 2025 $
  Change %
  Change
  ($ in millions)
> Research and development $ 18,497 $ 12,914 $ 5,583 43 %
  Sales, general and administrative 4,579 3,491 1,088 31 %
  Total operating expenses $ 23,076 $ 16,405 $ 6,671 41 %

  Revenue $ 215,938 $ 130,497 $ 60,922
  Cost of revenue 62,475 32,639 16,621
  Gross profit 153,463 97,858 44,301
  Operating expenses
> Research and development 18,497 12,914 8,675
  Sales, general and administrative 4,579 3,491 2,654
  Total operating expenses 23,076 16,405 11,329
```

## A-test-gen-016  (generated)

**Q:** How much was Intel's capital expenditures in FY2023?

**Expected outcome:** answer

**Expected value:** $25,750.0 million (25,750,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC capital_expenditures FY2023** (period ending 2023-12-30): $25,750.0 million (25,750,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other assets and liabilities (1,250) 2,223 (484)
  Total adjustments 9,671 27,521 9,796
  Net cash provided by (used for) operating activities 9,697 8,288 11,471
  Cash flows provided by (used for) investing activities:
> Additions to property, plant and equipment (14,646) (23,944) (25,750)
  Proceeds from capital-related government incentives 1,577 1,936 1,011
  Purchases of short-term investments (24,319) (37,940) (44,414)
```

## A-test-gen-017  (generated)

**Q:** What was Intel's goodwill at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $23,912.0 million (23,912,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC goodwill FY2025** (period ending 2025-12-27): $23,912.0 million (23,912,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other current assets 10,815 9,586
  Total current assets 63,688 47,324
  Property, plant and equipment, net 105,414 107,919
  Equity investments 8,512 5,383
> Goodwill 23,912 24,693
  Identified intangible assets, net 2,772 3,691
  Other long-term assets 7,131 7,475

  Network and Edge 2,780 — (2,780) — —
  Mobileye1 8,306 — — — 8,306
  Altera 781 (781) — — —
  All Other 263 — (86) — 177
> Total $ 24,693 $ (781) $ — $ — $ 23,912
  (In Millions) Dec 30, 2023 Acquisitions Transfers Impairments Dec 28, 2024
  Client Computing $ 4,749 $ — $ (130) $ — $ 4,619
```

## A-test-gen-018  (generated)

**Q:** Report Nvidia's total operating expenses for fiscal year 2025.

**Expected outcome:** answer

**Expected value:** $16,405.0 million (16,405,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA operating_expenses FY2025** (period ending 2025-01-26): $16,405.0 million (16,405,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Jan 25, 2026 Jan 26, 2025 Change
  ($ in millions, except per share data)
  Revenue $ 215,938 $ 130,497 Up 65%
  Gross margin 71.1 % 75.0 % -3.9 pts
> Operating expenses $ 23,076 $ 16,405 Up 41%
  Operating income $ 130,387 $ 81,453 Up 60%
  Net income $ 120,067 $ 72,880 Up 65%

  Change
  ($ in millions)
  Research and development $ 18,497 $ 12,914 $ 5,583 43 %
  Sales, general and administrative 4,579 3,491 1,088 31 %
> Total operating expenses $ 23,076 $ 16,405 $ 6,671 41 %
  The increases in research and development expenses for fiscal year 2026 were driven by a 29% increase in compensation and benefits expense, including stock-based compensation, reflecting employee growth and compensation 
  41

  Gross profit 153,463 97,858 44,301
  Operating expenses
  Research and development 18,497 12,914 8,675
  Sales, general and administrative 4,579 3,491 2,654
> Total operating expenses 23,076 16,405 11,329
  Operating income 130,387 81,453 32,972
  Interest income 2,300 1,786 866
```

## A-test-gen-019  (generated)

**Q:** Report Microsoft's income tax expense for fiscal year 2023.

**Expected outcome:** answer

**Expected value:** $16,950.0 million (16,950,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MSFT income_tax_expense FY2023** (period ending 2023-06-30): $16,950.0 million (16,950,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  89,311
  Provision for income taxes
  21,795
  19,651
> 16,950
  Net income
  $

  21,795
  $
  19,651
  $
> 16,950
  U.S. and foreign components of income before income taxes were as follows:
  (In millions)
```

## A-test-gen-020  (generated)

**Q:** Report Intel's cost of revenue for fiscal year 2024.

**Expected outcome:** answer

**Expected value:** $35,756.0 million (35,756,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC cost_of_revenue FY2024** (period ending 2024-12-28): $35,756.0 million (35,756,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue1 Amount
  % of Net
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
> Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
  Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %

  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
> Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
  Research and development 13,774 16,546 16,046
```

## A-test-gen-021  (generated)

**Q:** What was Intel's selling, general and administrative expense in each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **INTC selling_general_administrative FY2023** (period ending 2023-12-30): $5,634.0 million (5,634,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
  Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
> Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %
  Operating income (loss) (2,214) (4.2) % (11,678) (22.0) % 93 0.2 %

  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
  Research and development 13,774 16,546 16,046
> Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
  Operating expenses 20,589 29,023 21,618
```
- **INTC selling_general_administrative FY2024** (period ending 2024-12-28): $5,507.0 million (5,507,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
  Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
> Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %
  Operating income (loss) (2,214) (4.2) % (11,678) (22.0) % 93 0.2 %

  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
  Research and development 13,774 16,546 16,046
> Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
  Operating expenses 20,589 29,023 21,618
```
- **INTC selling_general_administrative FY2025** (period ending 2025-12-27): $4,624.0 million (4,624,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
  Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
> Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %
  Operating income (loss) (2,214) (4.2) % (11,678) (22.0) % 93 0.2 %

  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
  Research and development 13,774 16,546 16,046
> Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
  Operating expenses 20,589 29,023 21,618
```

## A-test-gen-022  (generated)

**Q:** What was Apple's operating income in each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **AAPL operating_income FY2023** (period ending 2023-09-30): $114,301.0 million (114,301,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (92,394) (54,101) (39,787) (11,542) (16,313) — (214,137)
  Research and development — — — — — (29,915) (29,915)
  Selling and marketing (9,658) (4,095) (2,444) (827) (1,236) — (18,260)
  General and administrative — — — — — (6,672) (6,672)
> Operating income/(loss) $ 60,508 $ 36,098 $ 30,328 $ 11,888 $ 12,066 $ (36,587) $ 114,301
  Apple Inc. | 2025 Form 10-K | 47
  The following tables show net sales for 2025, 2024 and 2023 and long-lived assets as of September 27, 2025 and September 28, 2024 for countries that individually accounted for 10% or more of the respective totals, as wel
```
- **AAPL operating_income FY2024** (period ending 2024-09-28): $123,216.0 million (123,216,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (89,587) (55,197) (37,519) (11,744) (16,305) — (210,352)
  Research and development — — — — — (31,370) (31,370)
  Selling and marketing (9,802) (4,341) (2,351) (854) (1,291) — (18,639)
  General and administrative — — — — — (7,458) (7,458)
> Operating income/(loss) $ 67,656 $ 41,790 $ 27,082 $ 12,454 $ 13,062 $ (38,828) $ 123,216
  2023
  Americas Europe
```
- **AAPL operating_income FY2025** (period ending 2025-09-27): $133,050.0 million (133,050,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (95,699) (58,617) (35,141) (13,779) (17,724) — (220,960)
  Research and development — — — — — (34,550) (34,550)
  Selling and marketing (10,174) (4,676) (2,319) (969) (1,386) — (19,524)
  General and administrative — — — — — (8,077) (8,077)
> Operating income/(loss) $ 72,480 $ 47,739 $ 26,917 $ 13,955 $ 14,586 $ (42,627) $ 133,050
  2024
  Americas Europe
```

## A-test-gen-023  (generated)

**Q:** List Microsoft's cost of revenue for FY2023 through FY2025.

**Expected outcome:** answer

- **MSFT cost_of_revenue FY2023** (period ending 2023-06-30): $65,863.0 million (65,863,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  48,059
  Total cost of revenue
  87,831
  74,114
> 65,863
  Gross margin
  193,893

  211,915
  Cost of revenue
  87,831
  74,114
> 65,863
  Operating expenses
  65,365
```
- **MSFT cost_of_revenue FY2024** (period ending 2024-06-30): $74,114.0 million (74,114,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  58,842
  Total cost of revenue
  106,374
  87,831
> 74,114
  Gross margin
  225,465

  245,122
  Cost of revenue
  106,374
  87,831
> 74,114
  Operating expenses
  70,228
```
- **MSFT cost_of_revenue FY2025** (period ending 2025-06-30): $87,831.0 million (87,831,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  281,724
  18%
  Cost of revenue
  106,374
> 87,831
  21%
  Operating expenses

  74,330
  58,842
  Total cost of revenue
  106,374
> 87,831
  74,114
  Gross margin

  $
  245,122
  Cost of revenue
  106,374
> 87,831
  74,114
  Operating expenses
```

## A-test-gen-024  (generated)

**Q:** List Apple's total liabilities at each fiscal year end from FY2023 through FY2025.

**Expected outcome:** answer

- **AAPL total_liabilities FY2023** (period ending 2023-09-30): $290,437.0 million (290,437,000,000)
  - filing: 10-K 0000320193-24-000123 -> https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Non-current liabilities:
  Term debt 85,750 95,281
  Other non-current liabilities 45,888 49,848
  Total non-current liabilities 131,638 145,129
> Total liabilities 308,030 290,437
  Commitments and contingencies
  Shareholders' equity:
```
- **AAPL total_liabilities FY2024** (period ending 2024-09-28): $308,030.0 million (308,030,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Non-current liabilities:
  Term debt 78,328 85,750
  Other non-current liabilities 41,549 45,888
  Total non-current liabilities 119,877 131,638
> Total liabilities 285,508 308,030
  Commitments and contingencies
  Shareholders' equity:
```
- **AAPL total_liabilities FY2025** (period ending 2025-09-27): $285,508.0 million (285,508,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Non-current liabilities:
  Term debt 78,328 85,750
  Other non-current liabilities 41,549 45,888
  Total non-current liabilities 119,877 131,638
> Total liabilities 285,508 308,030
  Commitments and contingencies
  Shareholders' equity:
```

## A-test-gen-025  (generated)

**Q:** What was Apple's cash and cash equivalents at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **AAPL cash_and_equivalents FY2023** (period ending 2023-09-30): $29,965.0 million (29,965,000,000)
  - filing: 10-K 0000320193-24-000123 -> https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2024 September 30,
  2023
  ASSETS:
  Current assets:
> Cash and cash equivalents $ 29,943 $ 29,965
  Marketable securities 35,228 31,590
  Accounts receivable, net 33,410 29,508

  Corporate debt securities 76,840 6 (5,956) 70,890 20 12,627 58,243
  Municipal securities 628 — (26) 602 — 192 410
  Mortgage- and asset-backed securities 22,365 6 (2,735) 19,636 — 344 19,292
  Subtotal 144,470 18 (11,657) 132,831 1,125 31,162 100,544
> Total (3) $ 173,752 $ 30 $ (11,683) $ 162,099 $ 29,965 $ 31,590 $ 100,544
  (1)The valuation techniques used to measure the fair values of the Company's Level 2 financial instruments, which generally have counterparties with high credit ratings, are based on quoted market prices or model-driven 
  (2)As of September 28, 2024, cash and cash equivalents included $2.6 billion held in escrow and restricted from general use. These restricted cash and cash equivalents were designated to settle the Company's obligation r
```
- **AAPL cash_and_equivalents FY2024** (period ending 2024-09-28): $29,943.0 million (29,943,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 September 28,
  2024
  ASSETS:
  Current assets:
> Cash and cash equivalents $ 35,934 $ 29,943
  Marketable securities 18,763 35,228
  Accounts receivable, net 39,777 33,410

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Cash, cash equivalents, and restricted cash and cash equivalents, beginning balances $ 29,943 $ 30,737 $ 24,977
  Operating activities:
  Net income 112,010 93,736 96,995

  Proceeds from/(Repayments of) commercial paper, net (2,032) 3,960 (3,978)
  Other (111) (361) (581)
  Cash used in financing activities (120,686) (121,983) (108,488)
  Increase/(Decrease) in cash, cash equivalents, and restricted cash and cash equivalents 5,991 (794) 5,760
> Cash, cash equivalents, and restricted cash and cash equivalents, ending balances $ 35,934 $ 29,943 $ 30,737
  Supplemental cash flow disclosure:
  Cash paid for income taxes, net $ 43,369 $ 26,102 $ 18,679
```
- **AAPL cash_and_equivalents FY2025** (period ending 2025-09-27): $35,934.0 million (35,934,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 September 28,
  2024
  ASSETS:
  Current assets:
> Cash and cash equivalents $ 35,934 $ 29,943
  Marketable securities 18,763 35,228
  Accounts receivable, net 39,777 33,410

  Proceeds from/(Repayments of) commercial paper, net (2,032) 3,960 (3,978)
  Other (111) (361) (581)
  Cash used in financing activities (120,686) (121,983) (108,488)
  Increase/(Decrease) in cash, cash equivalents, and restricted cash and cash equivalents 5,991 (794) 5,760
> Cash, cash equivalents, and restricted cash and cash equivalents, ending balances $ 35,934 $ 29,943 $ 30,737
  Supplemental cash flow disclosure:
  Cash paid for income taxes, net $ 43,369 $ 26,102 $ 18,679

  Corporate debt securities 47,210 266 (916) 46,560 — 10,623 35,937
  Municipal securities 207 — (2) 205 — 119 86
  Mortgage- and asset-backed securities 24,130 126 (1,252) 23,004 — 94 22,910
  Subtotal 100,493 559 (3,025) 98,027 2,395 17,909 77,723
> Total $ 134,711 $ 736 $ (3,027) $ 132,420 $ 35,934 $ 18,763 $ 77,723
  2024
  Adjusted
```

## A-test-gen-026  (generated)

**Q:** What was Apple's stock-based compensation expense in each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **AAPL share_based_compensation FY2023** (period ending 2023-09-30): $10,833.0 million (10,833,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating activities:
  Net income 112,010 93,736 96,995
  Adjustments to reconcile net income to cash generated by operating activities:
  Depreciation and amortization 11,698 11,445 11,519
> Share-based compensation expense 12,863 11,688 10,833
  Other (89) (2,266) (2,227)
  Changes in operating assets and liabilities:

  The total vesting-date fair value of RSUs was $17.1 billion, $15.8 billion and $15.9 billion for 2025, 2024 and 2023, respectively. The majority of RSUs that vested in 2025, 2024 and 2023 were net share settled such that
  Share-Based Compensation
  The following table shows share-based compensation expense and the related income tax benefit included in the Consolidated Statements of Operations for 2025, 2024 and 2023 (in millions):
  2025 2024 2023
> Share-based compensation expense $ 12,863 $ 11,688 $ 10,833
  Income tax benefit related to share-based compensation expense $ (3,602) $ (3,350) $ (3,421)
  As of September 27, 2025, the total unrecognized compensation cost related to outstanding RSUs was $21.8 billion, which the Company expects to recognize over a weighted-average period of 2.5 years.
```
- **AAPL share_based_compensation FY2024** (period ending 2024-09-28): $11,688.0 million (11,688,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating activities:
  Net income 112,010 93,736 96,995
  Adjustments to reconcile net income to cash generated by operating activities:
  Depreciation and amortization 11,698 11,445 11,519
> Share-based compensation expense 12,863 11,688 10,833
  Other (89) (2,266) (2,227)
  Changes in operating assets and liabilities:

  The total vesting-date fair value of RSUs was $17.1 billion, $15.8 billion and $15.9 billion for 2025, 2024 and 2023, respectively. The majority of RSUs that vested in 2025, 2024 and 2023 were net share settled such that
  Share-Based Compensation
  The following table shows share-based compensation expense and the related income tax benefit included in the Consolidated Statements of Operations for 2025, 2024 and 2023 (in millions):
  2025 2024 2023
> Share-based compensation expense $ 12,863 $ 11,688 $ 10,833
  Income tax benefit related to share-based compensation expense $ (3,602) $ (3,350) $ (3,421)
  As of September 27, 2025, the total unrecognized compensation cost related to outstanding RSUs was $21.8 billion, which the Company expects to recognize over a weighted-average period of 2.5 years.
```
- **AAPL share_based_compensation FY2025** (period ending 2025-09-27): $12,863.0 million (12,863,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating activities:
  Net income 112,010 93,736 96,995
  Adjustments to reconcile net income to cash generated by operating activities:
  Depreciation and amortization 11,698 11,445 11,519
> Share-based compensation expense 12,863 11,688 10,833
  Other (89) (2,266) (2,227)
  Changes in operating assets and liabilities:

  The total vesting-date fair value of RSUs was $17.1 billion, $15.8 billion and $15.9 billion for 2025, 2024 and 2023, respectively. The majority of RSUs that vested in 2025, 2024 and 2023 were net share settled such that
  Share-Based Compensation
  The following table shows share-based compensation expense and the related income tax benefit included in the Consolidated Statements of Operations for 2025, 2024 and 2023 (in millions):
  2025 2024 2023
> Share-based compensation expense $ 12,863 $ 11,688 $ 10,833
  Income tax benefit related to share-based compensation expense $ (3,602) $ (3,350) $ (3,421)
  As of September 27, 2025, the total unrecognized compensation cost related to outstanding RSUs was $21.8 billion, which the Company expects to recognize over a weighted-average period of 2.5 years.
```

## A-test-gen-027  (generated)

**Q:** What was Broadcom's cash and cash equivalents at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **AVGO cash_and_equivalents FY2023** (period ending 2023-10-29): $14,189.0 million (14,189,000,000)
  - filing: 10-K 0001730168-24-000139 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016824000139/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2023
  (In millions, except par value)
  ASSETS
  Current assets:
> Cash and cash equivalents $ 9,348 $ 14,189
  Trade accounts receivable, net 4,416 3,154
  Inventory 1,760 1,898

  Issuance of common stock 190 122 114
  Other (63) (12) (17)
  Net cash used in financing activities (1,733) (15,623) (15,816)
  Net change in cash and cash equivalents (4,841) 1,773 253
> Cash and cash equivalents at beginning of period 14,189 12,416 12,163
  Cash and cash equivalents at end of period $ 9,348 $ 14,189 $ 12,416
  Supplemental disclosure of cash flow information:

  Other (63) (12) (17)
  Net cash used in financing activities (1,733) (15,623) (15,816)
  Net change in cash and cash equivalents (4,841) 1,773 253
  Cash and cash equivalents at beginning of period 14,189 12,416 12,163
> Cash and cash equivalents at end of period $ 9,348 $ 14,189 $ 12,416
  Supplemental disclosure of cash flow information:
  Cash paid for interest $ 3,250 $ 1,503 $ 1,386
```
- **AVGO cash_and_equivalents FY2024** (period ending 2024-11-03): $9,348.0 million (9,348,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  42
  Table of Contents
  Working Capital
  Working capital increased to $13,059 million at November 2, 2025 from $2,898 million at November 3, 2024. The increase was primarily attributable to the following:
> •Cash and cash equivalents increased to $16,178 million at November 2, 2025 from $9,348 million at November 3, 2024 primarily due to $27,537 million in net cash provided by operating activities, partially offset by $11,1
  •Trade accounts receivable, net increased to $7,145 million at November 2, 2025 from $4,416 million at November 3, 2024 primarily due to higher billings.
  •Other current assets increased to $5,980 million at November 2, 2025 from $4,071 million at November 3, 2024 primarily from higher software contract assets, offset in part by lower prepaid taxes and the sale of assets h

  2024
  (In millions, except par value)
  ASSETS
  Current assets:
> Cash and cash equivalents $ 16,178 $ 9,348
  Trade accounts receivable, net 7,145 4,416
  Inventory 2,270 1,760

  Issuance of common stock 221 190 122
  Other (84) (63) (12)
  Net cash used in financing activities (20,127) (1,733) (15,623)
  Net change in cash and cash equivalents 6,830 (4,841) 1,773
> Cash and cash equivalents at beginning of period 9,348 14,189 12,416
  Cash and cash equivalents at end of period $ 16,178 $ 9,348 $ 14,189
  Supplemental disclosure of cash flow information:
```
- **AVGO cash_and_equivalents FY2025** (period ending 2025-11-02): $16,178.0 million (16,178,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  The benefit from income taxes was $397 million for fiscal year 2025, and was primarily due to the recognition of uncertain tax benefits from expiration of statutes of limitations and audit settlements, and excess tax ben
  The provision for income taxes was $3,748 million for fiscal year 2024, and was primarily due to the impact of a non-recurring intra-group transfer of certain IP rights to the United States as a result of supply chain re
  Liquidity and Capital Resources
  The following section discusses our principal liquidity and capital resources as well as our primary liquidity requirements and uses of cash. Our cash and cash equivalents are maintained in highly liquid investments with
> Our primary sources of liquidity as of November 2, 2025 consisted of: (i) $16,178 million in cash and cash equivalents, (ii) cash we expect to generate from operations and (iii) available capacity under our $7.5 billion 
  Our short-term and long-term liquidity requirements primarily arise from: (i) working capital requirements, (ii) research and development and capital expenditure needs, (iii) cash dividend payments (if and when declared 
  We believe that our cash and cash equivalents on hand, cash flows from operations and our revolving credit facility will provide sufficient liquidity to operate our business and fund our current obligations for at least 

  42
  Table of Contents
  Working Capital
  Working capital increased to $13,059 million at November 2, 2025 from $2,898 million at November 3, 2024. The increase was primarily attributable to the following:
> •Cash and cash equivalents increased to $16,178 million at November 2, 2025 from $9,348 million at November 3, 2024 primarily due to $27,537 million in net cash provided by operating activities, partially offset by $11,1
  •Trade accounts receivable, net increased to $7,145 million at November 2, 2025 from $4,416 million at November 3, 2024 primarily due to higher billings.
  •Other current assets increased to $5,980 million at November 2, 2025 from $4,071 million at November 3, 2024 primarily from higher software contract assets, offset in part by lower prepaid taxes and the sale of assets h

  2024
  (In millions, except par value)
  ASSETS
  Current assets:
> Cash and cash equivalents $ 16,178 $ 9,348
  Trade accounts receivable, net 7,145 4,416
  Inventory 2,270 1,760
```

## A-test-gen-028  (generated)

**Q:** What was Intel's inventory at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **INTC inventory FY2023** (period ending 2023-12-30): $11,127.0 million (11,127,000,000)
  - filing: 10-K 0000050863-25-000009 -> https://www.sec.gov/Archives/edgar/data/50863/000005086325000009/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 8,249 $ 7,079
  Short-term investments 13,813 17,955
  Accounts receivable, net 3,478 3,402
> Inventories 12,198 11,127
  Other current assets 9,586 3,706
  Total current assets 47,324 43,269

  Years Ended (In Millions) Dec 28, 2024 Dec 30, 2023
  Raw materials $ 1,344 $ 1,166
  Work in process 7,432 6,203
  Finished goods 3,422 3,758
> Total inventories $ 12,198 $ 11,127
  Financial Statements
  Notes to Consolidated Financial Statements
```
- **INTC inventory FY2024** (period ending 2024-12-28): $12,198.0 million (12,198,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Accounts receivable, net 3,839 3,478
> Inventories 11,618 12,198
  Other current assets 10,815 9,586
  Total current assets 63,688 47,324

  (In Millions) Dec 27, 2025 Dec 28, 2024
  Raw materials $ 993 $ 1,344
  Work in process 7,840 7,432
  Finished goods 2,785 3,422
> Total inventories $ 11,618 $ 12,198
  Property, Plant and Equipment
  (In Millions) Dec 27, 2025 Dec 28, 2024
```
- **INTC inventory FY2025** (period ending 2025-12-27): $11,618.0 million (11,618,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Accounts receivable, net 3,839 3,478
> Inventories 11,618 12,198
  Other current assets 10,815 9,586
  Total current assets 63,688 47,324

  (In Millions) Dec 27, 2025 Dec 28, 2024
  Raw materials $ 993 $ 1,344
  Work in process 7,840 7,432
  Finished goods 2,785 3,422
> Total inventories $ 11,618 $ 12,198
  Property, Plant and Equipment
  (In Millions) Dec 27, 2025 Dec 28, 2024
```

## A-test-gen-029  (generated)

**Q:** Compare Apple's and Intel's operating income for fiscal 2024.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL operating_income FY2024** (period ending 2024-09-28): $123,216.0 million (123,216,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (89,587) (55,197) (37,519) (11,744) (16,305) — (210,352)
  Research and development — — — — — (31,370) (31,370)
  Selling and marketing (9,802) (4,341) (2,351) (854) (1,291) — (18,639)
  General and administrative — — — — — (7,458) (7,458)
> Operating income/(loss) $ 67,656 $ 41,790 $ 27,082 $ 12,454 $ 13,062 $ (38,828) $ 123,216
  2023
  Americas Europe
```
- **INTC operating_income FY2024** (period ending 2024-12-28): $-11,678.0 million (-11,678,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
  Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %
> Operating income (loss) (2,214) (4.2) % (11,678) (22.0) % 93 0.2 %
  Gains (losses) on equity investments, net 514 1.0 % 242 0.5 % 40 0.1 %
  Interest and other, net 3,257 6.2 % 226 0.4 % 629 1.2 %

  Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
  Operating expenses 20,589 29,023 21,618
> Operating income (loss) (2,214) (11,678) 93
  Gains (losses) on equity investments, net 514 242 40
  Interest and other, net 3,257 226 629

  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
  Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
> Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
  Year Ended (In Millions) Dec 30, 2023
  Intel Products
```

## A-test-gen-030  (generated)

**Q:** Compare Apple's and Broadcom's cost of revenue for fiscal 2023.

**Expected outcome:** answer

- **AAPL cost_of_revenue FY2023** (period ending 2023-09-30): $214,137.0 million (214,137,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
  Services 26,844 25,119 24,855
> Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:

  Greater
  China Japan Rest of
  Asia Pacific Corporate Total
  Net sales $ 162,560 $ 94,294 $ 72,559 $ 24,257 $ 29,615 $ — $ 383,285
> Cost of sales (92,394) (54,101) (39,787) (11,542) (16,313) — (214,137)
  Research and development — — — — — (29,915) (29,915)
  Selling and marketing (9,658) (4,095) (2,444) (827) (1,236) — (18,260)
```
- **AVGO cost_of_revenue FY2023** (period ending 2023-10-29): $11,129.0 million (11,129,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of products sold 12,115 9,805 8,641
  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
> Total cost of revenue 20,593 19,065 11,129
  Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
```

## A-test-gen-031  (generated)

**Q:** Which was larger in fiscal 2023, Apple's or Intel's net income attributable to the company, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL net_income FY2023** (period ending 2023-09-30): $96,995.0 million (96,995,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
  Provision for income taxes 20,719 29,749 16,741
> Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Net income $ 112,010 $ 93,736 $ 96,995
  Other comprehensive income/(loss):
  Change in foreign currency translation, net of tax (267) 395 (765)

  Share-based compensation 13,246 12,034 11,138
  Ending balances 93,568 83,276 73,812
  Accumulated deficit:
  Beginning balances (19,154) (214) (3,068)
> Net income 112,010 93,736 96,995
  Dividends and dividend equivalents declared (15,413) (15,218) (14,996)
  Common stock withheld related to net share settlement of equity awards (1,655) (1,612) (2,099)
```
- **INTC net_income FY2023** (period ending 2023-12-30): $1,689.0 million (1,689,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Earnings Non-Controlling Interests Total
  (In Millions, Except Per Share Amounts) Number of
  Shares Amount
  Balance as of December 31, 2022 4,137 $ 31,580 $ (562) $ 70,405 $ 1,863 $ 103,286
> Net income (loss) — — — 1,689 (14) 1,675
  Other comprehensive income (loss) — — 347 — — 347
  Proceeds from sales of subsidiary shares
```

## A-test-gen-032  (generated)

**Q:** Compare Nvidia's and Microsoft's long-term debt for fiscal 2024.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **NVDA long_term_debt FY2024** (period ending 2024-01-28): $9,709.0 million (9,709,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  3.50% Notes Due 2040 15.2 3.54% 1,000 1,000
  3.50% Notes Due 2050 25.2 3.54% 2,000 2,000
  3.70% Notes Due 2060 35.2 3.73% 500 500
  Unamortized debt discount and issuance costs (37) (41)
> Net carrying amount 8,463 9,709
  Less short-term portion — (1,250)
  Total long-term portion $ 8,463 $ 8,459
```
- **MSFT long_term_debt FY2024** (period ending 2024-06-30): $44,937.0 million (44,937,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (4,976
  )
  Total debt
  43,151
> 44,937
  Current portion of long-term debt
  (2,999
```

## A-test-gen-033  (generated)

**Q:** Compare Apple's and AMD's cost of revenue for fiscal 2025.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL cost_of_revenue FY2025** (period ending 2025-09-27): $220,960.0 million (220,960,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
  Services 26,844 25,119 24,855
> Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:

  Greater
  China Japan Rest of
  Asia Pacific Corporate Total
  Net sales $ 178,353 $ 111,032 $ 64,377 $ 28,703 $ 33,696 $ — $ 416,161
> Cost of sales (95,699) (58,617) (35,141) (13,779) (17,724) — (220,960)
  Research and development — — — — — (34,550) (34,550)
  Selling and marketing (10,174) (4,676) (2,319) (969) (1,386) — (19,524)
```
- **AMD cost_of_revenue FY2025** (period ending 2025-12-27): $17,487.0 million (17,487,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except per share amounts)
  Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
> Total cost of sales 17,487 13,060 12,220
  Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
```

## A-test-gen-034  (generated)

**Q:** Compare Microsoft's and AMD's revenue for fiscal 2023.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **MSFT revenue FY2023** (period ending 2023-06-30): $211,915.0 million (211,915,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  147,216
  Total revenue
  281,724
  245,122
> 211,915
  Cost of revenue:
  Product

  281,724
  $
  245,122
  $
> 211,915
  Cost of revenue
  87,831

  281,724
  $
  245,122
  $
> 211,915
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```
- **AMD revenue FY2023** (period ending 2023-12-30): $22,680.0 million (22,680,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942

  Client 10,640 7,054 4,651
  Gaming 3,910 2,595 6,212
  Total Client and Gaming 14,550 9,649 10,863
  Embedded 3,454 3,557 5,321
> Total net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097 $ 5,229

  China (including Hong Kong) 7,751 6,231 3,417
  Taiwan 5,186 3,301 1,841
  Singapore 4,284 3,614 2,231
  Other regions 6,055 3,946 7,354
> Total sales to external customers $ 34,639 $ 25,785 $ 22,680
  No customer accounted for at least 10% of the Company's consolidated net revenue in fiscal years 2025 and 2024. One Client and Gaming segment customer accounted for 18% of consolidated net revenue in fiscal year 2023.
  The following table summarizes property and equipment, net by geographic areas:
```

## A-test-gen-035  (generated)

**Q:** Which was larger in fiscal 2023, Apple's or AMD's stock-based compensation expense, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL share_based_compensation FY2023** (period ending 2023-09-30): $10,833.0 million (10,833,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating activities:
  Net income 112,010 93,736 96,995
  Adjustments to reconcile net income to cash generated by operating activities:
  Depreciation and amortization 11,698 11,445 11,519
> Share-based compensation expense 12,863 11,688 10,833
  Other (89) (2,266) (2,227)
  Changes in operating assets and liabilities:

  The total vesting-date fair value of RSUs was $17.1 billion, $15.8 billion and $15.9 billion for 2025, 2024 and 2023, respectively. The majority of RSUs that vested in 2025, 2024 and 2023 were net share settled such that
  Share-Based Compensation
  The following table shows share-based compensation expense and the related income tax benefit included in the Consolidated Statements of Operations for 2025, 2024 and 2023 (in millions):
  2025 2024 2023
> Share-based compensation expense $ 12,863 $ 11,688 $ 10,833
  Income tax benefit related to share-based compensation expense $ (3,602) $ (3,350) $ (3,421)
  As of September 27, 2025, the total unrecognized compensation cost related to outstanding RSUs was $21.8 billion, which the Company expects to recognize over a weighted-average period of 2.5 years.
```
- **AMD share_based_compensation FY2023** (period ending 2023-12-30): $1,384.0 million (1,384,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Balance, end of period $ 17 $ 17 $ 17
  Additional paid-in capital
  Balance, beginning of period $ 61,362 $ 59,676 $ 58,005
  Common stock issued under employee equity plans 285 279 273
> Stock-based compensation 1,638 1,407 1,384
  Issuance of common stock to settle convertible debt — — 1
  Reissuance of treasury stock 80 — —

  Income from discontinued operations, net of tax (66) — —
  Adjustments to reconcile net income to net cash provided by operating activities:
  Depreciation and amortization 750 671 642
  Amortization of acquisition-related intangibles 2,254 2,393 2,811
> Stock-based compensation 1,638 1,407 1,384
  (Gains) losses on long-term investments, net (341) — (1)
  Deferred income taxes 248 (1,163) (1,019)

  2023
  (In millions)
  Operating loss:
  Amortization of acquisition-related intangibles $ 2,254 $ 2,394 $ 2,811
> Stock-based compensation expense 1,638 1,407 1,384
  Acquisition-related and other costs 228 186 258
  Restructuring charges — 186 —
```

## A-test-gen-036  (generated)

**Q:** Which was larger in fiscal 2024, Microsoft's or AMD's gross profit, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **MSFT gross_profit FY2024** (period ending 2024-06-30): $171,008.0 million (171,008,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  74,114
  Gross margin
  225,465
  193,893
> 171,008
  Research and development
  35,562
```
- **AMD gross_profit FY2024** (period ending 2024-12-28): $12,725.0 million (12,725,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except for percentages)
  Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946
> Gross profit 17,152 12,725
  Gross margin 50
  % 49 %

  Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
> Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
```

## A-test-gen-037  (generated)

**Q:** Compare Apple's and Intel's total stockholders' equity for fiscal 2025.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL stockholders_equity FY2025** (period ending 2025-09-27): $73,733.0 million (73,733,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Shareholders' equity:
  Common stock and additional paid-in capital, $0.00001 par value: 50,400,000 shares authorized; 14,773,260 and 15,116,786 shares issued and outstanding, respectively 93,568 83,276
  Accumulated deficit (14,264) (19,154)
  Accumulated other comprehensive loss (5,571) (7,172)
> Total shareholders' equity 73,733 56,950
  Total liabilities and shareholders' equity $ 359,241 $ 364,980
  See accompanying Notes to Consolidated Financial Statements.

  Accumulated other comprehensive loss:
  Beginning balances (7,172) (11,452) (11,109)
  Other comprehensive income/(loss) 1,601 4,280 (343)
  Ending balances (5,571) (7,172) (11,452)
> Total shareholders' equity, ending balances $ 73,733 $ 56,950 $ 62,146
  Dividends and dividend equivalents declared per share or RSU $ 1.02 $ 0.98 $ 0.94
  See accompanying Notes to Consolidated Financial Statements.
```
- **INTC stockholders_equity FY2025** (period ending 2025-12-27): $114,281.0 million (114,281,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Preferred stock, $0.001 par value, 50 shares authorized; none issued — —
  Common stock, $0.001 par value, 10,000 shares authorized; 4,994 shares issued and outstanding (4,330 issued and outstanding in 2024) and capital in excess of par value 65,185 50,949
  Accumulated other comprehensive income (loss) 113 (711)
  Retained earnings 48,983 49,032
> Total Intel stockholders' equity 114,281 99,270
  Non-controlling interests 12,079 5,762
  Total stockholders' equity 126,360 105,032
```

## A-test-gen-038  (generated)

**Q:** Compare Broadcom's and Intel's inventory for fiscal 2025.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AVGO inventory FY2025** (period ending 2025-11-02): $2,270.0 million (2,270,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  ASSETS
  Current assets:
  Cash and cash equivalents $ 16,178 $ 9,348
  Trade accounts receivable, net 7,145 4,416
> Inventory 2,270 1,760
  Other current assets 5,980 4,071
  Total current assets 31,573 19,595

  (In millions)
  Finished goods $ 682 $ 504
  Work-in-process 1,280 970
  Raw materials 308 286
> Total inventory $ 2,270 $ 1,760
  64
  Table of Contents
```
- **INTC inventory FY2025** (period ending 2025-12-27): $11,618.0 million (11,618,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Accounts receivable, net 3,839 3,478
> Inventories 11,618 12,198
  Other current assets 10,815 9,586
  Total current assets 63,688 47,324

  (In Millions) Dec 27, 2025 Dec 28, 2024
  Raw materials $ 993 $ 1,344
  Work in process 7,840 7,432
  Finished goods 2,785 3,422
> Total inventories $ 11,618 $ 12,198
  Property, Plant and Equipment
  (In Millions) Dec 27, 2025 Dec 28, 2024
```

## A-test-gen-039  (generated)

**Q:** What was the dollar change in Nvidia's cash and cash equivalents between FY2024 and FY2025?

**Expected outcome:** answer

**Expected value:** $1,309.0 million (1,309,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA cash_and_equivalents FY2024** (period ending 2024-01-28): $7,280.0 million (7,280,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Refer to Note 13 of the Notes to the Consolidated Financial Statements in Part IV, Item 15 of this Annual Report on Form 10-K for additional information.
  Liquidity and Capital Resources
  Jan 26, 2025 Jan 28, 2024
  (In millions)
> Cash and cash equivalents $ 8,589 $ 7,280
  Marketable securities 34,621 18,704
  Cash, cash equivalents, and marketable securities $ 43,210 $ 25,984

  (In millions, except par value)
  Jan 26, 2025 Jan 28, 2024
  Assets
  Current assets:
> Cash and cash equivalents $ 8,589 $ 7,280
  Marketable securities 34,621 18,704
  Accounts receivable, net 23,065 9,999

  Principal payments on property and equipment and intangible assets (129) (74) (58)
  Other — (1) (2)
  Net cash used in financing activities (42,359) (13,633) (11,617)
  Change in cash and cash equivalents 1,309 3,891 1,399
> Cash and cash equivalents at beginning of period 7,280 3,389 1,990
  Cash and cash equivalents at end of period $ 8,589 $ 7,280 $ 3,389
  Supplemental disclosures of cash flow information:
```
- **NVDA cash_and_equivalents FY2025** (period ending 2025-01-26): $8,589.0 million (8,589,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Refer to Note 13 of the Notes to the Consolidated Financial Statements in Part IV, Item 15 of this Annual Report on Form 10-K for additional information.
  Liquidity and Capital Resources
  Jan 25, 2026 Jan 26, 2025
  (In millions)
> Cash and cash equivalents $ 10,605 $ 8,589
  Marketable securities 51,951 34,621
  Cash, cash equivalents, and marketable securities $ 62,556 $ 43,210

  (In millions, except par value)
  Jan 25, 2026 Jan 26, 2025
  Assets
  Current assets:
> Cash and cash equivalents $ 10,605 $ 8,589
  Marketable securities 51,951 34,621
  Accounts receivable, net 38,466 23,065

  Repayment of debt — (1,250) (1,250)
  Other (9) — (1)
  Net cash used in financing activities (48,474) (42,359) (13,633)
  Change in cash and cash equivalents 2,016 1,309 3,891
> Cash and cash equivalents at beginning of period 8,589 7,280 3,389
  Cash and cash equivalents at end of period $ 10,605 $ 8,589 $ 7,280
  Supplemental disclosures of cash flow information:
```

## A-test-gen-040  (generated)

**Q:** By how much did Nvidia's research and development expense change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** $1,336.0 million (1,336,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA research_and_development FY2023** (period ending 2023-01-29): $7,339.0 million (7,339,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue $ 130,497 $ 60,922 $ 26,974
  Cost of revenue 32,639 16,621 11,618
  Gross profit 97,858 44,301 15,356
  Operating expenses
> Research and development 12,914 8,675 7,339
  Sales, general and administrative 3,491 2,654 2,440
  Acquisition termination cost — — 1,353
```
- **NVDA research_and_development FY2024** (period ending 2024-01-28): $8,675.0 million (8,675,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue $ 215,938 $ 130,497 $ 60,922
  Cost of revenue 62,475 32,639 16,621
  Gross profit 153,463 97,858 44,301
  Operating expenses
> Research and development 18,497 12,914 8,675
  Sales, general and administrative 4,579 3,491 2,654
  Total operating expenses 23,076 16,405 11,329
```

## A-test-gen-041  (generated)

**Q:** By how much did Apple's selling, general and administrative expense change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** $1,504.0 million (1,504,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL selling_general_administrative FY2024** (period ending 2024-09-28): $26,097.0 million (26,097,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses for 2025, 2024 and 2023 were as follows (dollars in millions):
  2025 Change 2024 Change 2023
  Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
> Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932
  Percentage of total net sales 7 % 7 % 7 %
  Total operating expenses $ 62,151 8 % $ 57,467 5 % $ 54,847

  Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
> Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
```
- **AAPL selling_general_administrative FY2025** (period ending 2025-09-27): $27,601.0 million (27,601,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses for 2025, 2024 and 2023 were as follows (dollars in millions):
  2025 Change 2024 Change 2023
  Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
> Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932
  Percentage of total net sales 7 % 7 % 7 %
  Total operating expenses $ 62,151 8 % $ 57,467 5 % $ 54,847

  Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
> Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
```

## A-test-gen-042  (generated)

**Q:** What was the dollar change in Microsoft's gross profit between FY2024 and FY2025?

**Expected outcome:** answer

**Expected value:** $22,885.0 million (22,885,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MSFT gross_profit FY2024** (period ending 2024-06-30): $171,008.0 million (171,008,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  74,114
  Gross margin
  225,465
  193,893
> 171,008
  Research and development
  35,562
```
- **MSFT gross_profit FY2025** (period ending 2025-06-30): $193,893.0 million (193,893,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  281,724
  18%
  Gross margin
  225,465
> 193,893
  16%
  Operating income

  87,831
  74,114
  Gross margin
  225,465
> 193,893
  171,008
  Research and development
```

## A-test-gen-043  (generated)

**Q:** By how much did Apple's net cash from operating activities change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** $7,711.0 million (7,711,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_cash_flow FY2023** (period ending 2023-09-30): $110,543.0 million (110,543,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Inventories 1,400 (1,046) (1,618)
  Other current and non-current assets (9,197) (11,731) (5,684)
  Accounts payable 902 6,020 (1,889)
  Other current and non-current liabilities (11,076) 15,552 3,031
> Cash generated by operating activities 111,482 118,254 110,543
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
```
- **AAPL operating_cash_flow FY2024** (period ending 2024-09-28): $118,254.0 million (118,254,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Inventories 1,400 (1,046) (1,618)
  Other current and non-current assets (9,197) (11,731) (5,684)
  Accounts payable 902 6,020 (1,889)
  Other current and non-current liabilities (11,076) 15,552 3,031
> Cash generated by operating activities 111,482 118,254 110,543
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
```

## A-test-gen-044  (generated)

**Q:** By how much did Apple's capital expenditures change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** $-1,512.0 million (-1,512,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL capital_expenditures FY2023** (period ending 2023-09-30): $10,959.0 million (10,959,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
  Proceeds from maturities of marketable securities 40,907 51,211 39,686
  Proceeds from sales of marketable securities 12,890 11,135 5,828
> Payments for acquisition of property, plant and equipment (12,715) (9,447) (10,959)
  Other (1,480) (1,308) (1,337)
  Cash generated by investing activities 15,195 2,935 3,705
```
- **AAPL capital_expenditures FY2024** (period ending 2024-09-28): $9,447.0 million (9,447,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
  Proceeds from maturities of marketable securities 40,907 51,211 39,686
  Proceeds from sales of marketable securities 12,890 11,135 5,828
> Payments for acquisition of property, plant and equipment (12,715) (9,447) (10,959)
  Other (1,480) (1,308) (1,337)
  Cash generated by investing activities 15,195 2,935 3,705
```

## A-test-gen-045  (generated)

**Q:** By how much did AMD's stock-based compensation expense change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** $23.0 million (23,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD share_based_compensation FY2023** (period ending 2023-12-30): $1,384.0 million (1,384,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Balance, end of period $ 17 $ 17 $ 17
  Additional paid-in capital
  Balance, beginning of period $ 61,362 $ 59,676 $ 58,005
  Common stock issued under employee equity plans 285 279 273
> Stock-based compensation 1,638 1,407 1,384
  Issuance of common stock to settle convertible debt — — 1
  Reissuance of treasury stock 80 — —

  Income from discontinued operations, net of tax (66) — —
  Adjustments to reconcile net income to net cash provided by operating activities:
  Depreciation and amortization 750 671 642
  Amortization of acquisition-related intangibles 2,254 2,393 2,811
> Stock-based compensation 1,638 1,407 1,384
  (Gains) losses on long-term investments, net (341) — (1)
  Deferred income taxes 248 (1,163) (1,019)

  2023
  (In millions)
  Operating loss:
  Amortization of acquisition-related intangibles $ 2,254 $ 2,394 $ 2,811
> Stock-based compensation expense 1,638 1,407 1,384
  Acquisition-related and other costs 228 186 258
  Restructuring charges — 186 —
```
- **AMD share_based_compensation FY2024** (period ending 2024-12-28): $1,407.0 million (1,407,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Balance, end of period $ 17 $ 17 $ 17
  Additional paid-in capital
  Balance, beginning of period $ 61,362 $ 59,676 $ 58,005
  Common stock issued under employee equity plans 285 279 273
> Stock-based compensation 1,638 1,407 1,384
  Issuance of common stock to settle convertible debt — — 1
  Reissuance of treasury stock 80 — —

  Income from discontinued operations, net of tax (66) — —
  Adjustments to reconcile net income to net cash provided by operating activities:
  Depreciation and amortization 750 671 642
  Amortization of acquisition-related intangibles 2,254 2,393 2,811
> Stock-based compensation 1,638 1,407 1,384
  (Gains) losses on long-term investments, net (341) — (1)
  Deferred income taxes 248 (1,163) (1,019)

  2023
  (In millions)
  Operating loss:
  Amortization of acquisition-related intangibles $ 2,254 $ 2,394 $ 2,811
> Stock-based compensation expense 1,638 1,407 1,384
  Acquisition-related and other costs 228 186 258
  Restructuring charges — 186 —
```

## A-test-gen-046  (generated)

**Q:** What was the dollar change in Broadcom's cost of revenue between FY2024 and FY2025?

**Expected outcome:** answer

**Expected value:** $1,528.0 million (1,528,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AVGO cost_of_revenue FY2024** (period ending 2024-11-03): $19,065.0 million (19,065,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of products sold 12,115 9,805 19 19
  Cost of subscriptions and services 2,371 2,983 4 6
  Amortization of acquisition-related intangible assets 6,031 6,023 9 12
  Restructuring charges 76 254 — —
> Total cost of revenue 20,593 19,065 32 37
  Gross margin 43,294 32,509 68 63
  Research and development 10,977 9,310 17 18

  Cost of products sold 12,115 9,805 8,641
  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
> Total cost of revenue 20,593 19,065 11,129
  Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
```
- **AVGO cost_of_revenue FY2025** (period ending 2025-11-02): $20,593.0 million (20,593,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of products sold 12,115 9,805 19 19
  Cost of subscriptions and services 2,371 2,983 4 6
  Amortization of acquisition-related intangible assets 6,031 6,023 9 12
  Restructuring charges 76 254 — —
> Total cost of revenue 20,593 19,065 32 37
  Gross margin 43,294 32,509 68 63
  Research and development 10,977 9,310 17 18

  Cost of products sold 12,115 9,805 8,641
  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
> Total cost of revenue 20,593 19,065 11,129
  Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
```

## A-test-gen-047  (generated)

**Q:** What was the dollar change in Microsoft's cost of revenue between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $8,251.0 million (8,251,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MSFT cost_of_revenue FY2023** (period ending 2023-06-30): $65,863.0 million (65,863,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  48,059
  Total cost of revenue
  87,831
  74,114
> 65,863
  Gross margin
  193,893

  211,915
  Cost of revenue
  87,831
  74,114
> 65,863
  Operating expenses
  65,365
```
- **MSFT cost_of_revenue FY2024** (period ending 2024-06-30): $74,114.0 million (74,114,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  58,842
  Total cost of revenue
  106,374
  87,831
> 74,114
  Gross margin
  225,465

  245,122
  Cost of revenue
  106,374
  87,831
> 74,114
  Operating expenses
  70,228
```

## A-test-gen-048  (generated)

**Q:** What was the dollar change in AMD's gross profit between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $2,265.0 million (2,265,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD gross_profit FY2023** (period ending 2023-12-30): $10,460.0 million (10,460,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
> Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
```
- **AMD gross_profit FY2024** (period ending 2024-12-28): $12,725.0 million (12,725,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except for percentages)
  Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946
> Gross profit 17,152 12,725
  Gross margin 50
  % 49 %

  Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
> Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
```

## A-test-gen-049  (generated)

**Q:** What was the year-over-year percent change in AMD's income tax expense in fiscal 2024?

**Expected outcome:** not_meaningful

- **AMD income_tax_expense FY2023** (period ending 2023-12-30): $-346.0 million (-346,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
  Other income (expense), net 577 181 197
  Income from continuing operations before income taxes and equity income 4,140 1,989 492
> Income tax provision (benefit) (103) 381 (346)
  Equity income in investee 26 33 16
  Income from continuing operations, net of tax 4,269 1,641 854

  U.S. federal 308 (311) (860)
  U.S. state and local (16) 6 (29)
  Non-U.S. (40) (858) (130)
  Total 252 (1,163) (1,019)
> Income tax provision (benefit) $ (103) $ 381 $ (346)
  87
  Table of Contents

  Research credits (232) (169)
  GILTI and other foreign inclusion (133) (138)
  Stock-based and non-deductible compensation (101) (17)
  Other 13 16
> Income tax provision (benefit) $ 381 $ (346)
  88
  Table of Contents
```
- **AMD income_tax_expense FY2024** (period ending 2024-12-28): $381.0 million (381,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Marketing, general and administrative 4,144 2,735
  Amortization of acquisition-related intangibles 1,223 1,448
  Interest expense (131) (92)
  Other income (expense), net 577 181
> Income tax provision (benefit) (103) 381
  Income from discontinued operations, net of tax 66 —
  Gross Margin

  Other Income (expense), net
  Other income (expense), net is primarily comprised of interest income from short-term investments, changes in valuation of long-term investments and foreign currency transaction gains and losses.
  Other income (expense), net of $577 million in 2025 increased by $396 million compared to $181 million in 2024, primarily due to higher unrealized gains from long-term investments compared to the prior year.
  Income Tax Provision (Benefit)
> We recorded an income tax benefit of $103 million and an income tax provision of $381 million in 2025 and 2024, respectively, representing effective tax rates of (2.5%) and 19%, respectively. The decrease in income tax p
  In July 2025, the One Big Beautiful Bill Act (OBBBA) was enacted into law. For fiscal year 2025, the primary impact of the OBBBA to our tax provision was the accelerated expensing of domestic R&D activities which decreas
  Global Minimum Tax

  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
  Other income (expense), net 577 181 197
  Income from continuing operations before income taxes and equity income 4,140 1,989 492
> Income tax provision (benefit) (103) 381 (346)
  Equity income in investee 26 33 16
  Income from continuing operations, net of tax 4,269 1,641 854
```

## A-test-gen-050  (generated)

**Q:** By what percentage did Nvidia's income tax expense change from fiscal 2023 to fiscal 2024?

**Expected outcome:** not_meaningful

- **NVDA income_tax_expense FY2023** (period ending 2023-01-29): $-187.0 million (-187,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Interest expense (247) (257) (262)
  Other, net 1,034 237 (48)
  Other income (expense), net 2,573 846 (43)
  Income before income tax 84,026 33,818 4,181
> Income tax expense (benefit) 11,146 4,058 (187)
  Net income $ 72,880 $ 29,760 $ 4,368
  Net income per share:

  Accrued payroll and related expenses 848 675
  Deferred revenue (2) 837 764
  Operating leases 288 228
  Licenses and royalties 175 182
> Unsettled share repurchases 132 187
  Other 228 199
  Total accrued and other current liabilities $ 11,737 $ 6,682

  Federal (4,515) (2,499) (2,165)
  State (242) (206) —
  Foreign 280 216 1
  Total deferred (4,477) (2,489) (2,164)
> Income tax expense (benefit) $ 11,146 $ 4,058 $ (187)
  Income before income tax consists of the following:
  Year Ended
```
- **NVDA income_tax_expense FY2024** (period ending 2024-01-28): $4,058.0 million (4,058,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Interest expense (259) (247) (257)
  Other income, net 9,022 1,034 237
  Total other income, net 11,063 2,573 846
  Income before income tax 141,450 84,026 33,818
> Income tax expense 21,383 11,146 4,058
  Net income $ 120,067 $ 72,880 $ 29,760
  Net income per share:

  Federal (1,364) (4,515) (2,499)
  State (885) (242) (206)
  Foreign 825 280 216
  Total deferred (1,424) (4,477) (2,489)
> Income tax expense $ 21,383 $ 11,146 $ 4,058
  72
  Table of Contents

  Stock-based compensation (2,097) (2.5) % (741) (2.2) %
  U.S. federal research and development tax credit (990) (1.2) % (431) (1.3) %
  Foreign tax rate differential (984) (1.2) % (467) (1.4) %
  Other (6) — % (117) (0.3) %
> Income tax expense $ 11,146 13.3 % $ 4,058 12.0 %
  In July 2025, the OBBBA was enacted into law and contains several changes to key U.S. federal income tax laws. We have recognized the tax effects of currently effective OBBBA provisions in our results for fiscal year 202
  The amount of cash paid for income taxes (net of refunds) for the fiscal year ended January 25, 2026 is as follows:
```

## A-test-gen-051  (generated)

**Q:** By what percentage did Intel's income tax expense change from fiscal 2023 to fiscal 2024?

**Expected outcome:** not_meaningful

- **INTC income_tax_expense FY2023** (period ending 2023-12-30): $-913.0 million (-913,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income (loss) (2,214) (4.2) % (11,678) (22.0) % 93 0.2 %
  Gains (losses) on equity investments, net 514 1.0 % 242 0.5 % 40 0.1 %
  Interest and other, net 3,257 6.2 % 226 0.4 % 629 1.2 %
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
> Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %

  In 2025, interest and other, net, increased primarily due to a gain recognized from the sale of 51% of Altera, which resulted in a $5.6 billion pre-tax gain. This was partially offset by a $1.8 billion net loss from the 
  Provision for (Benefit from) Taxes
  Years Ended ($ In Millions) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Income (loss) before taxes $ 1,557 $ (11,210) $ 762
> Provision for (benefit from) taxes $ 1,531 $ 8,023 $ (913)
  Effective tax rate 98.3 % 71.6 % (119.8) %
  2025 vs. 2024

  Operating income (loss) (2,214) (11,678) 93
  Gains (losses) on equity investments, net 514 242 40
  Interest and other, net 3,257 226 629
  Income (loss) before taxes 1,557 (11,210) 762
> Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
```
- **INTC income_tax_expense FY2024** (period ending 2024-12-28): $8,023.0 million (8,023,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income (loss) (2,214) (4.2) % (11,678) (22.0) % 93 0.2 %
  Gains (losses) on equity investments, net 514 1.0 % 242 0.5 % 40 0.1 %
  Interest and other, net 3,257 6.2 % 226 0.4 % 629 1.2 %
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
> Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %

  In 2025, interest and other, net, increased primarily due to a gain recognized from the sale of 51% of Altera, which resulted in a $5.6 billion pre-tax gain. This was partially offset by a $1.8 billion net loss from the 
  Provision for (Benefit from) Taxes
  Years Ended ($ In Millions) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Income (loss) before taxes $ 1,557 $ (11,210) $ 762
> Provision for (benefit from) taxes $ 1,531 $ 8,023 $ (913)
  Effective tax rate 98.3 % 71.6 % (119.8) %
  2025 vs. 2024

  Operating income (loss) (2,214) (11,678) 93
  Gains (losses) on equity investments, net 514 242 40
  Interest and other, net 3,257 226 629
  Income (loss) before taxes 1,557 (11,210) 762
> Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
```

## A-test-gen-052  (generated)

**Q:** What was the year-over-year percent change in Nvidia's inventory in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 90.83680424081787 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **NVDA inventory FY2024** (period ending 2024-01-28): $5,282.0 million (5,282,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 8,589 $ 7,280
  Marketable securities 34,621 18,704
  Accounts receivable, net 23,065 9,999
> Inventories 10,080 5,282
  Prepaid expenses and other current assets 3,771 3,080
  Total current assets 80,126 44,345

  Inventories: (In millions)
  Raw materials $ 3,408 $ 1,719
  Work in process 3,399 1,505
  Finished goods 3,273 2,058
> Total inventories (1) $ 10,080 $ 5,282
  (1) In fiscal years 2025 and 2024, we recorded an inventory provision of $1.6 billion and $774 million, respectively, in cost of revenue.
  Jan 26, 2025 Jan 28, 2024 Estimated
```
- **NVDA inventory FY2025** (period ending 2025-01-26): $10,080.0 million (10,080,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 10,605 $ 8,589
  Marketable securities 51,951 34,621
  Accounts receivable, net 38,466 23,065
> Inventories 21,403 10,080
  Prepaid expenses and other current assets 3,180 3,771
  Total current assets 125,605 80,126

  Inventories: (In millions)
  Raw materials $ 3,807 $ 3,408
  Work in process 8,822 3,399
  Finished goods 8,774 3,273
> Total inventories (1) $ 21,403 $ 10,080
  (1) In fiscal years 2026 and 2025, we recorded inventory provisions of $4.0 billion and $1.6 billion, respectively, in cost of revenue.
  Jan 25, 2026 Jan 26, 2025 Estimated
```

## A-test-gen-053  (generated)

**Q:** By what percentage did Apple's long-term debt change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** -6.190643686246922 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL long_term_debt FY2024** (period ending 2024-09-28): $96,662.0 million (96,662,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  4.07% – 4.83% —
  Total term debt principal 91,281 97,341
  Unamortized premium/(discount) and issuance costs, net (309) (321)
  Hedge accounting fair value adjustments (294) (358)
> Total term debt 90,678 96,662
  Less: Current portion of term debt (12,350) (10,912)
  Total non-current portion of term debt $ 78,328 $ 85,750
```
- **AAPL long_term_debt FY2025** (period ending 2025-09-27): $90,678.0 million (90,678,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  4.07% – 4.83% —
  Total term debt principal 91,281 97,341
  Unamortized premium/(discount) and issuance costs, net (309) (321)
  Hedge accounting fair value adjustments (294) (358)
> Total term debt 90,678 96,662
  Less: Current portion of term debt (12,350) (10,912)
  Total non-current portion of term debt $ 78,328 $ 85,750
```

## A-test-gen-054  (generated)

**Q:** By what percentage did Microsoft's total stockholders' equity change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 30.18770942135455 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT stockholders_equity FY2023** (period ending 2023-06-30): $206,223.0 million (206,223,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  343,479
  $
  268,477
  $
> 206,223
  Cash dividends declared per common share
  $
```
- **MSFT stockholders_equity FY2024** (period ending 2024-06-30): $268,477.0 million (268,477,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  442,387
  $
  343,479
  $
> 268,477
  Cash dividends declared per common share
  $
```

## A-test-gen-055  (generated)

**Q:** What was the year-over-year percent change in Nvidia's net cash from operating activities in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 128.1559273762905 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **NVDA operating_cash_flow FY2024** (period ending 2024-01-28): $28,090.0 million (28,090,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Prepaid expenses and other assets 577 (395) (1,522)
  Accounts payable 3,096 3,357 1,531
  Accrued and other current liabilities 5,257 4,278 2,025
  Other long-term liabilities 1,844 1,221 514
> Net cash provided by operating activities 102,718 64,089 28,090
  Cash flows from investing activities:
  Proceeds from sales of marketable securities 15,157 495 50
```
- **NVDA operating_cash_flow FY2025** (period ending 2025-01-26): $64,089.0 million (64,089,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Table of Contents
  Year Ended
  Jan 25, 2026 Jan 26, 2025
  (In millions)
> Net cash provided by operating activities $ 102,718 $ 64,089
  Net cash used in investing activities $ (52,228) $ (20,421)
  Net cash used in financing activities $ (48,474) $ (42,359)

  Prepaid expenses and other assets 577 (395) (1,522)
  Accounts payable 3,096 3,357 1,531
  Accrued and other current liabilities 5,257 4,278 2,025
  Other long-term liabilities 1,844 1,221 514
> Net cash provided by operating activities 102,718 64,089 28,090
  Cash flows from investing activities:
  Proceeds from sales of marketable securities 15,157 495 50
```

## A-test-gen-056  (generated)

**Q:** By what percentage did Microsoft's net cash from operating activities change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 35.356580119202576 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT operating_cash_flow FY2023** (period ending 2023-06-30): $87,582.0 million (87,582,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  553
  Net cash from operations
  136,162
  118,548
> 87,582
  Financing
  Proceeds from issuance (repayments) of debt, maturities of 90 days or less, net
```
- **MSFT operating_cash_flow FY2024** (period ending 2024-06-30): $118,548.0 million (118,548,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  749
  Net cash from operations
  182,935
  136,162
> 118,548
  Financing
  Proceeds from issuance (repayments) of debt, maturities of 90 days or less, net
```

## A-test-gen-057  (generated)

**Q:** By what percentage did Broadcom's income tax expense change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 269.2610837438424 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO income_tax_expense FY2023** (period ending 2023-10-29): $1,015.0 million (1,015,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512
  Income from continuing operations before income taxes 22,729 9,916 15,097
> Provision for (benefit from) income taxes (397) 3,748 1,015
  Income from continuing operations 23,126 6,168 14,082
  Loss from discontinued operations, net of income taxes — (273) —

  Federal (1,844) 1,855 (499)
  State (257) (70) (31)
  Foreign 68 180 29
  Total (2,033) 1,965 (501)
> Total provision for (benefit from) income taxes $ (397) $ 3,748 $ 1,015
  The following is a reconciliation of our effective tax rate to the statutory federal tax rate:
  Fiscal Year
```
- **AVGO income_tax_expense FY2024** (period ending 2024-11-03): $3,748.0 million (3,748,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  41
  Table of Contents
  Provision for (benefit from) income taxes. On July 4, 2025, the United States enacted the One Big Beautiful Bill Act, which allows for the immediate expensing of domestic research and development costs and certain capita
  The benefit from income taxes was $397 million for fiscal year 2025, and was primarily due to the recognition of uncertain tax benefits from expiration of statutes of limitations and audit settlements, and excess tax ben
> The provision for income taxes was $3,748 million for fiscal year 2024, and was primarily due to the impact of a non-recurring intra-group transfer of certain IP rights to the United States as a result of supply chain re
  Liquidity and Capital Resources
  The following section discusses our principal liquidity and capital resources as well as our primary liquidity requirements and uses of cash. Our cash and cash equivalents are maintained in highly liquid investments with

  Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512
  Income from continuing operations before income taxes 22,729 9,916 15,097
> Provision for (benefit from) income taxes (397) 3,748 1,015
  Income from continuing operations 23,126 6,168 14,082
  Loss from discontinued operations, net of income taxes — (273) —

  Federal (1,844) 1,855 (499)
  State (257) (70) (31)
  Foreign 68 180 29
  Total (2,033) 1,965 (501)
> Total provision for (benefit from) income taxes $ (397) $ 3,748 $ 1,015
  The following is a reconciliation of our effective tax rate to the statutory federal tax rate:
  Fiscal Year
```

## A-test-gen-058  (generated)

**Q:** By what percentage did Broadcom's total operating expenses change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 124.51962749027467 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO operating_expenses FY2023** (period ending 2023-10-29): $8,483.0 million (8,483,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
  Amortization of acquisition-related intangible assets 2,031 3,244 1,394
  Restructuring and other charges 591 1,533 244
> Total operating expenses 17,810 19,046 8,483
  Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
```
- **AVGO operating_expenses FY2024** (period ending 2024-11-03): $19,046.0 million (19,046,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 10,977 9,310 17 18
  Selling, general and administrative 4,211 4,959 7 10
  Amortization of acquisition-related intangible assets 2,031 3,244 3 6
  Restructuring and other charges 591 1,533 1 3
> Total operating expenses 17,810 19,046 28 37
  Operating income $ 25,484 $ 13,463 40 % 26 %
  In fiscal year 2025, we included upfront license revenue of $7,800 million within products revenue. To conform to the current year presentation, we reclassified $4,601 million of upfront license revenue from subscription

  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
  Amortization of acquisition-related intangible assets 2,031 3,244 1,394
  Restructuring and other charges 591 1,533 244
> Total operating expenses 17,810 19,046 8,483
  Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
```

## A-test-gen-059  (generated)

**Q:** By what percentage did Broadcom's goodwill change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 124.20681281927932 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO goodwill FY2023** (period ending 2023-10-29): $43,653.0 million (43,653,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  7. Goodwill and Intangible Assets
  Goodwill
  Semiconductor Solutions Infrastructure Software Total
  (In millions)
> Balance as of October 29, 2023 $ 26,001 $ 17,652 $ 43,653
  Acquisition of VMware — 54,206 54,206
  Acquisition of Seagate's SoC operations 14 — 14
```
- **AVGO goodwill FY2024** (period ending 2024-11-03): $97,873.0 million (97,873,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other current assets 5,980 4,071
  Total current assets 31,573 19,595
  Long-term assets:
  Property, plant and equipment, net 2,530 2,521
> Goodwill 97,801 97,873
  Intangible assets, net 32,273 40,583
  Other long-term assets 6,915 5,073

  (In millions)
  Balance as of October 29, 2023 $ 26,001 $ 17,652 $ 43,653
  Acquisition of VMware — 54,206 54,206
  Acquisition of Seagate's SoC operations 14 — 14
> Balance as of November 3, 2024 26,015 71,858 97,873
  Sales of businesses (2) (70) (72)
  Balance as of November 2, 2025 $ 26,013 $ 71,788 $ 97,801
```

## A-test-gen-060  (generated)

**Q:** By what percentage did AMD's total operating expenses change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 7.6150710806243165 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AMD operating_expenses FY2023** (period ending 2023-12-30): $10,059.0 million (10,059,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
> Total operating expenses 13,458 10,825 10,059
  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
```
- **AMD operating_expenses FY2024** (period ending 2024-12-28): $10,825.0 million (10,825,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
> Total operating expenses 13,458 10,825 10,059
  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
```

## A-test-gen-061  (generated)

**Q:** By how many percentage points did Apple's R&D as a share of revenue change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 0.2174026549315658 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL research_and_development FY2023** (period ending 2023-09-30): $29,915.0 million (29,915,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  The Company's future gross margins can be impacted by a variety of factors, as discussed in Part I, Item 1A of this Form 10-K under the heading "Risk Factors." As a result, the Company believes, in general, gross margins
  Operating Expenses
  Operating expenses for 2025, 2024 and 2023 were as follows (dollars in millions):
  2025 Change 2024 Change 2023
> Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
  Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932

  Services 26,844 25,119 24,855
  Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:
> Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847

  China Japan Rest of
  Asia Pacific Corporate Total
  Net sales $ 162,560 $ 94,294 $ 72,559 $ 24,257 $ 29,615 $ — $ 383,285
  Cost of sales (92,394) (54,101) (39,787) (11,542) (16,313) — (214,137)
> Research and development — — — — — (29,915) (29,915)
  Selling and marketing (9,658) (4,095) (2,444) (827) (1,236) — (18,260)
  General and administrative — — — — — (6,672) (6,672)
```
- **AAPL revenue FY2023** (period ending 2023-09-30): $383,285.0 million (383,285,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **AAPL research_and_development FY2024** (period ending 2024-09-28): $31,370.0 million (31,370,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  The Company's future gross margins can be impacted by a variety of factors, as discussed in Part I, Item 1A of this Form 10-K under the heading "Risk Factors." As a result, the Company believes, in general, gross margins
  Operating Expenses
  Operating expenses for 2025, 2024 and 2023 were as follows (dollars in millions):
  2025 Change 2024 Change 2023
> Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
  Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932

  Services 26,844 25,119 24,855
  Total cost of sales 220,960 210,352 214,137
  Gross margin 195,201 180,683 169,148
  Operating expenses:
> Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847

  China Japan Rest of
  Asia Pacific Corporate Total
  Net sales $ 167,045 $ 101,328 $ 66,952 $ 25,052 $ 30,658 $ — $ 391,035
  Cost of sales (89,587) (55,197) (37,519) (11,744) (16,305) — (210,352)
> Research and development — — — — — (31,370) (31,370)
  Selling and marketing (9,802) (4,341) (2,351) (854) (1,291) — (18,639)
  General and administrative — — — — — (7,458) (7,458)
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-gen-062  (generated)

**Q:** By how many percentage points did Apple's net margin change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** 2.943808351874372 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL net_income FY2024** (period ending 2024-09-28): $93,736.0 million (93,736,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
  Provision for income taxes 20,719 29,749 16,741
> Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Net income $ 112,010 $ 93,736 $ 96,995
  Other comprehensive income/(loss):
  Change in foreign currency translation, net of tax (267) 395 (765)

  Share-based compensation 13,246 12,034 11,138
  Ending balances 93,568 83,276 73,812
  Accumulated deficit:
  Beginning balances (19,154) (214) (3,068)
> Net income 112,010 93,736 96,995
  Dividends and dividend equivalents declared (15,413) (15,218) (14,996)
  Common stock withheld related to net share settlement of equity awards (1,655) (1,612) (2,099)
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **AAPL net_income FY2025** (period ending 2025-09-27): $112,010.0 million (112,010,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
  Provision for income taxes 20,719 29,749 16,741
> Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Net income $ 112,010 $ 93,736 $ 96,995
  Other comprehensive income/(loss):
  Change in foreign currency translation, net of tax (267) 395 (765)

  Share-based compensation 13,246 12,034 11,138
  Ending balances 93,568 83,276 73,812
  Accumulated deficit:
  Beginning balances (19,154) (214) (3,068)
> Net income 112,010 93,736 96,995
  Dividends and dividend equivalents declared (15,413) (15,218) (14,996)
  Common stock withheld related to net share settlement of equity awards (1,655) (1,612) (2,099)
```
- **AAPL revenue FY2025** (period ending 2025-09-27): $416,161.0 million (416,161,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-gen-063  (generated)

**Q:** By how many percentage points did AMD's net margin change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** 6.150630249430002 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AMD net_income FY2024** (period ending 2024-12-28): $1,641.0 million (1,641,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other income (expense), net 577 181 197
  Income from continuing operations before income taxes and equity income 4,140 1,989 492
  Income tax provision (benefit) (103) 381 (346)
  Equity income in investee 26 33 16
> Income from continuing operations, net of tax 4,269 1,641 854
  Income from discontinued operations, net of tax 66 — —
  Net income $ 4,335 $ 1,641 $ 854

  Income tax provision (benefit) (103) 381 (346)
  Equity income in investee 26 33 16
  Income from continuing operations, net of tax 4,269 1,641 854
  Income from discontinued operations, net of tax 66 — —
> Net income $ 4,335 $ 1,641 $ 854
  Earnings per share
  Earnings from continuing operations - basic $ 2.63 $ 1.01 $ 0.53

  2025 December 28,
  2024 December 30,
  2023
  (In millions)
> Net income $ 4,335 $ 1,641 $ 854
  Other comprehensive income (loss), net of tax
  Net change in unrealized gains (losses) on cash flow hedges 66 (59) 31
```
- **AMD revenue FY2024** (period ending 2024-12-28): $25,785.0 million (25,785,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Client 10,640 7,054
  Gaming 3,910 2,595
  Total Client and Gaming 14,550 9,649
  Embedded 3,454 3,557
> Total net revenue $ 34,639 $ 25,785
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097

  Comparison of Gross Margin, Expenses, Interest Expense, Other Income (expense) and Income Taxes
  The following is a summary of certain Consolidated Statement of Operations data for 2025 and 2024:
  December 27, 2025 December 28, 2024
  (In millions, except for percentages)
> Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946

  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
```
- **AMD net_income FY2025** (period ending 2025-12-27): $4,335.0 million (4,335,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income tax provision (benefit) (103) 381 (346)
  Equity income in investee 26 33 16
  Income from continuing operations, net of tax 4,269 1,641 854
  Income from discontinued operations, net of tax 66 — —
> Net income $ 4,335 $ 1,641 $ 854
  Earnings per share
  Earnings from continuing operations - basic $ 2.63 $ 1.01 $ 0.53

  2025 December 28,
  2024 December 30,
  2023
  (In millions)
> Net income $ 4,335 $ 1,641 $ 854
  Other comprehensive income (loss), net of tax
  Net change in unrealized gains (losses) on cash flow hedges 66 (59) 31

  Common stock repurchases for tax withholding on employee equity plans (625) (730) (430)
  Balance, end of period $ (7,079) $ (6,106) $ (4,514)
  Retained earnings (accumulated deficit)
  Balance, beginning of period $ 2,364 $ 723 $ (131)
> Net income 4,335 1,641 854
  Balance, end of period $ 6,699 $ 2,364 $ 723
  Accumulated other comprehensive loss
```
- **AMD revenue FY2025** (period ending 2025-12-27): $34,639.0 million (34,639,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Client 10,640 7,054
  Gaming 3,910 2,595
  Total Client and Gaming 14,550 9,649
  Embedded 3,454 3,557
> Total net revenue $ 34,639 $ 25,785
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097

  Comparison of Gross Margin, Expenses, Interest Expense, Other Income (expense) and Income Taxes
  The following is a summary of certain Consolidated Statement of Operations data for 2025 and 2024:
  December 27, 2025 December 28, 2024
  (In millions, except for percentages)
> Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946

  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
```

## A-test-gen-064  (generated)

**Q:** How did Apple's operating margin move between FY2024 and FY2025, in percentage points?

**Expected outcome:** answer

**Expected value:** 0.46057689251631784 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL operating_income FY2024** (period ending 2024-09-28): $123,216.0 million (123,216,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (89,587) (55,197) (37,519) (11,744) (16,305) — (210,352)
  Research and development — — — — — (31,370) (31,370)
  Selling and marketing (9,802) (4,341) (2,351) (854) (1,291) — (18,639)
  General and administrative — — — — — (7,458) (7,458)
> Operating income/(loss) $ 67,656 $ 41,790 $ 27,082 $ 12,454 $ 13,062 $ (38,828) $ 123,216
  2023
  Americas Europe
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **AAPL operating_income FY2025** (period ending 2025-09-27): $133,050.0 million (133,050,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (95,699) (58,617) (35,141) (13,779) (17,724) — (220,960)
  Research and development — — — — — (34,550) (34,550)
  Selling and marketing (10,174) (4,676) (2,319) (969) (1,386) — (19,524)
  General and administrative — — — — — (8,077) (8,077)
> Operating income/(loss) $ 72,480 $ 47,739 $ 26,917 $ 13,955 $ 14,586 $ (42,627) $ 133,050
  2024
  Americas Europe
```
- **AAPL revenue FY2025** (period ending 2025-09-27): $416,161.0 million (416,161,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-gen-065  (generated)

**Q:** By how many percentage points did Broadcom's gross margin change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** -5.896198389676643 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO gross_profit FY2023** (period ending 2023-10-29): $24,690.0 million (24,690,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
  Total cost of revenue 20,593 19,065 11,129
> Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
```
- **AVGO revenue FY2023** (period ending 2023-10-29): $35,819.0 million (35,819,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except per share data)
  Net revenue:
  Products $ 44,847 $ 34,960 $ 28,949
  Subscriptions and services 19,040 16,614 6,870
> Total net revenue 63,887 51,574 35,819
  Cost of revenue:
  Cost of products sold 12,115 9,805 8,641

  Americas Asia Pacific Europe, the Middle East and Africa Total
  (In millions)
  Products $ 3,591 $ 23,272 $ 2,086 $ 28,949
  Subscriptions and services 4,688 648 1,534 6,870
> Total $ 8,279 $ 23,920 $ 3,620 $ 35,819
  Although we recognize revenue for the majority of our products when title and control transfer in Penang, Malaysia, we disclose revenue by region based primarily on the geographic shipment location or delivery location s
  Contract Balances

  Research and development 2,550 2,707 844
  Selling, general and administrative 1,812 2,488 539
  Operating income $ 20,765 $ 13,977 $ 5,639
  Total:
> Net revenue $ 63,887 $ 51,574 $ 35,819
  Cost of revenue 13,642 12,115 9,062
  Research and development 5,957 5,847 3,740
```
- **AVGO gross_profit FY2024** (period ending 2024-11-03): $32,509.0 million (32,509,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of subscriptions and services 2,371 2,983 4 6
  Amortization of acquisition-related intangible assets 6,031 6,023 9 12
  Restructuring charges 76 254 — —
  Total cost of revenue 20,593 19,065 32 37
> Gross margin 43,294 32,509 68 63
  Research and development 10,977 9,310 17 18
  Selling, general and administrative 4,211 4,959 7 10

  Infrastructure software 42 42
  Total net revenue 100 % 100 %
  Net revenue from our semiconductor solutions segment increased due to strong demand for our networking solutions, primarily custom AI accelerators and AI networking products. Net revenue from our infrastructure software 
  Gross Margin
> Gross margin was $43,294 million for fiscal year 2025 compared to $32,509 million for fiscal year 2024. The increase was primarily due to higher software revenue and strong product demand for our AI-related semiconductor
  As a percentage of net revenue, gross margin was 68% and 63% of net revenue for the fiscal years 2025 and 2024, respectively. The increase was primarily due to higher revenue impact on margin and higher infrastructure so
  Research and Development Expense

  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
  Total cost of revenue 20,593 19,065 11,129
> Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
```
- **AVGO revenue FY2024** (period ending 2024-11-03): $51,574.0 million (51,574,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Statements of Operations Data:
  Net revenue:
  Products $ 44,847 $ 34,960 70 % 68 %
  Subscriptions and services 19,040 16,614 30 32
> Total net revenue 63,887 51,574 100 100
  Cost of revenue:
  Cost of products sold 12,115 9,805 19 19

  2024 $ Change % Change
  (In millions, except percentages)
  Semiconductor solutions $ 36,858 $ 30,096 $ 6,762 22 %
  Infrastructure software 27,029 21,478 5,551 26 %
> Total net revenue $ 63,887 $ 51,574 $ 12,313 24 %
  Fiscal Year Ended
  Net Revenue by Segment November 2, 2025 November 3, 2024

  (In millions, except per share data)
  Net revenue:
  Products $ 44,847 $ 34,960 $ 28,949
  Subscriptions and services 19,040 16,614 6,870
> Total net revenue 63,887 51,574 35,819
  Cost of revenue:
  Cost of products sold 12,115 9,805 8,641
```

## A-test-gen-066  (generated)

**Q:** How did Intel's R&D as a share of revenue move between FY2024 and FY2025, in percentage points?

**Expected outcome:** answer

**Expected value:** -5.098526987050411 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **INTC research_and_development FY2024** (period ending 2024-12-28): $16,546.0 million (16,546,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
> Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %

  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
> Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
```
- **INTC revenue FY2024** (period ending 2024-12-28): $53,101.0 million (53,101,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  Year Ended (In Millions) Dec 28, 2024
  Intel Products
  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
> Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
  Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
```
- **INTC research_and_development FY2025** (period ending 2025-12-27): $13,774.0 million (13,774,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
> Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %

  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
> Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
```
- **INTC revenue FY2025** (period ending 2025-12-27): $52,853.0 million (52,853,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  All Other
  Corporate Unallocated
  Intersegment Eliminations
  Total Consolidated
> Revenue $ 32,228 $ 16,919 $ 49,147 $ 17,826 $ 3,563 $ — $ (17,683) $ 52,853
  Cost of sales and operating expenses 22,911 13,497 36,408 28,144 3,299 5,518 (18,302) 55,067
  Operating income (loss) $ 9,317 $ 3,422 $ 12,739 $ (10,318) $ 264 $ (5,518) $ 619 $ (2,214)
```

## A-test-gen-067  (generated)

**Q:** How did Microsoft's net margin move between FY2023 and FY2024, in percentage points?

**Expected outcome:** answer

**Expected value:** 1.8097350656903433 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT net_income FY2023** (period ending 2023-06-30): $72,361.0 million (72,361,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  101,832
  $
  88,136
  $
> 72,361
  Earnings per share:
  Basic

  101,832
  $
  88,136
  $
> 72,361
  Other comprehensive income (loss), net of tax:
  Net change related to derivatives

  101,832
  $
  88,136
  $
> 72,361
  Adjustments to reconcile net income to net cash from operations:
  Depreciation, amortization, and other
```
- **MSFT revenue FY2023** (period ending 2023-06-30): $211,915.0 million (211,915,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  147,216
  Total revenue
  281,724
  245,122
> 211,915
  Cost of revenue:
  Product

  281,724
  $
  245,122
  $
> 211,915
  Cost of revenue
  87,831

  281,724
  $
  245,122
  $
> 211,915
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```
- **MSFT net_income FY2024** (period ending 2024-06-30): $88,136.0 million (88,136,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  133,749
  $
  101,832
  $
> 88,136
  31%
  16%

  133,749
  $
  101,832
  $
> 88,136
  Earnings per share:
  Basic

  133,749
  $
  101,832
  $
> 88,136
  Other comprehensive income (loss), net of tax:
  Net change related to derivatives
```
- **MSFT revenue FY2024** (period ending 2024-06-30): $245,122.0 million (245,122,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  180,349
  Total revenue
  331,839
  281,724
> 245,122
  Cost of revenue:
  Product

  331,839
  $
  281,724
  $
> 245,122
  Cost of revenue
  106,374

  331,839
  $
  281,724
  $
> 245,122
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```

## A-test-gen-068  (generated)

**Q:** By how many percentage points did AMD's R&D as a share of revenue change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** -1.6797480725362746 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AMD research_and_development FY2024** (period ending 2024-12-28): $6,456.0 million (6,456,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Amortization of acquisition-related intangibles 1,031 946
  Gross profit 17,152 12,725
  Gross margin 50
  % 49 %
> Research and development 8,091 6,456
  Marketing, general and administrative 4,144 2,735
  Amortization of acquisition-related intangibles 1,223 1,448

  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
  Gross profit 17,152 12,725 10,460
> Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
```
- **AMD revenue FY2024** (period ending 2024-12-28): $25,785.0 million (25,785,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Client 10,640 7,054
  Gaming 3,910 2,595
  Total Client and Gaming 14,550 9,649
  Embedded 3,454 3,557
> Total net revenue $ 34,639 $ 25,785
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097

  Comparison of Gross Margin, Expenses, Interest Expense, Other Income (expense) and Income Taxes
  The following is a summary of certain Consolidated Statement of Operations data for 2025 and 2024:
  December 27, 2025 December 28, 2024
  (In millions, except for percentages)
> Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946

  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
```
- **AMD research_and_development FY2025** (period ending 2025-12-27): $8,091.0 million (8,091,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Amortization of acquisition-related intangibles 1,031 946
  Gross profit 17,152 12,725
  Gross margin 50
  % 49 %
> Research and development 8,091 6,456
  Marketing, general and administrative 4,144 2,735
  Amortization of acquisition-related intangibles 1,223 1,448

  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
  Gross profit 17,152 12,725 10,460
> Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
```
- **AMD revenue FY2025** (period ending 2025-12-27): $34,639.0 million (34,639,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Client 10,640 7,054
  Gaming 3,910 2,595
  Total Client and Gaming 14,550 9,649
  Embedded 3,454 3,557
> Total net revenue $ 34,639 $ 25,785
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097

  Comparison of Gross Margin, Expenses, Interest Expense, Other Income (expense) and Income Taxes
  The following is a summary of certain Consolidated Statement of Operations data for 2025 and 2024:
  December 27, 2025 December 28, 2024
  (In millions, except for percentages)
> Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946

  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
```

## A-test-gen-069  (generated)

**Q:** What was Broadcom's gross margin in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 63.03369915073487 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO gross_profit FY2024** (period ending 2024-11-03): $32,509.0 million (32,509,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of subscriptions and services 2,371 2,983 4 6
  Amortization of acquisition-related intangible assets 6,031 6,023 9 12
  Restructuring charges 76 254 — —
  Total cost of revenue 20,593 19,065 32 37
> Gross margin 43,294 32,509 68 63
  Research and development 10,977 9,310 17 18
  Selling, general and administrative 4,211 4,959 7 10

  Infrastructure software 42 42
  Total net revenue 100 % 100 %
  Net revenue from our semiconductor solutions segment increased due to strong demand for our networking solutions, primarily custom AI accelerators and AI networking products. Net revenue from our infrastructure software 
  Gross Margin
> Gross margin was $43,294 million for fiscal year 2025 compared to $32,509 million for fiscal year 2024. The increase was primarily due to higher software revenue and strong product demand for our AI-related semiconductor
  As a percentage of net revenue, gross margin was 68% and 63% of net revenue for the fiscal years 2025 and 2024, respectively. The increase was primarily due to higher revenue impact on margin and higher infrastructure so
  Research and Development Expense

  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
  Total cost of revenue 20,593 19,065 11,129
> Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
```
- **AVGO revenue FY2024** (period ending 2024-11-03): $51,574.0 million (51,574,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Statements of Operations Data:
  Net revenue:
  Products $ 44,847 $ 34,960 70 % 68 %
  Subscriptions and services 19,040 16,614 30 32
> Total net revenue 63,887 51,574 100 100
  Cost of revenue:
  Cost of products sold 12,115 9,805 19 19

  2024 $ Change % Change
  (In millions, except percentages)
  Semiconductor solutions $ 36,858 $ 30,096 $ 6,762 22 %
  Infrastructure software 27,029 21,478 5,551 26 %
> Total net revenue $ 63,887 $ 51,574 $ 12,313 24 %
  Fiscal Year Ended
  Net Revenue by Segment November 2, 2025 November 3, 2024

  (In millions, except per share data)
  Net revenue:
  Products $ 44,847 $ 34,960 $ 28,949
  Subscriptions and services 19,040 16,614 6,870
> Total net revenue 63,887 51,574 35,819
  Cost of revenue:
  Cost of products sold 12,115 9,805 8,641
```

## A-test-gen-070  (generated)

**Q:** Calculate Intel's net margin for FY2024.

**Expected outcome:** answer

**Expected value:** -35.321368712453626 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **INTC net_income FY2024** (period ending 2024-12-28): $-18,756.0 million (-18,756,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Share-based compensation — 3,088 — — 141 3,229
  Restricted stock unit withholdings (16) (683) — 150 — (533)
  Cash dividends declared ($0.74 per share of common stock) — — — (3,088) — (3,088)
  Balance as of December 30, 2023 4,228 $ 36,649 $ (215) $ 69,156 $ 4,375 $ 109,965
> Net income (loss) — — — (18,756) (477) (19,233)
  Other comprehensive income (loss) — — (496) — — (496)
  Net proceeds from partner contributions — 11,012 — — 1,702 12,714
```
- **INTC revenue FY2024** (period ending 2024-12-28): $53,101.0 million (53,101,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  Year Ended (In Millions) Dec 28, 2024
  Intel Products
  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
> Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
  Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
```

## A-test-gen-071  (generated)

**Q:** What was Apple's operating margin in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 31.510222870075566 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL operating_income FY2024** (period ending 2024-09-28): $123,216.0 million (123,216,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
  Total operating expenses 62,151 57,467 54,847
> Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736

  Cost of sales (89,587) (55,197) (37,519) (11,744) (16,305) — (210,352)
  Research and development — — — — — (31,370) (31,370)
  Selling and marketing (9,802) (4,341) (2,351) (854) (1,291) — (18,639)
  General and administrative — — — — — (7,458) (7,458)
> Operating income/(loss) $ 67,656 $ 41,790 $ 27,082 $ 12,454 $ 13,062 $ (38,828) $ 123,216
  2023
  Americas Europe
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-gen-072  (generated)

**Q:** What was Broadcom's net margin in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 11.430177996664986 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO net_income FY2024** (period ending 2024-11-03): $5,895.0 million (5,895,000,000)
  - filing: 10-K 0001730168-24-000139 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016824000139/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income from continuing operations before income taxes 9,916 15,097 12,434
  Provision for income taxes 3,748 1,015 939
  Income from continuing operations 6,168 14,082 11,495
  Loss from discontinued operations, net of income taxes (273) — —
> Net income 5,895 14,082 11,495
  Dividends on preferred stock — — (272)
  Net income attributable to common stock $ 5,895 $ 14,082 $ 11,223

  Income from continuing operations 6,168 14,082 11,495
  Loss from discontinued operations, net of income taxes (273) — —
  Net income 5,895 14,082 11,495
  Dividends on preferred stock — — (272)
> Net income attributable to common stock $ 5,895 $ 14,082 $ 11,223
  Basic income per share attributable to common stock:
  Income per share from continuing operations $ 1.33 $ 3.39 $ 2.74

  2024 October 29,
  2023 October 30,
  2022
  (In millions)
> Net income $ 5,895 $ 14,082 $ 11,495
  Other comprehensive income, net of tax:
  Change in unrealized gain on derivative instruments (1) 290 37
```
- **AVGO revenue FY2024** (period ending 2024-11-03): $51,574.0 million (51,574,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Statements of Operations Data:
  Net revenue:
  Products $ 44,847 $ 34,960 70 % 68 %
  Subscriptions and services 19,040 16,614 30 32
> Total net revenue 63,887 51,574 100 100
  Cost of revenue:
  Cost of products sold 12,115 9,805 19 19

  2024 $ Change % Change
  (In millions, except percentages)
  Semiconductor solutions $ 36,858 $ 30,096 $ 6,762 22 %
  Infrastructure software 27,029 21,478 5,551 26 %
> Total net revenue $ 63,887 $ 51,574 $ 12,313 24 %
  Fiscal Year Ended
  Net Revenue by Segment November 2, 2025 November 3, 2024

  (In millions, except per share data)
  Net revenue:
  Products $ 44,847 $ 34,960 $ 28,949
  Subscriptions and services 19,040 16,614 6,870
> Total net revenue 63,887 51,574 35,819
  Cost of revenue:
  Cost of products sold 12,115 9,805 8,641
```

## A-test-gen-073  (generated)

**Q:** Calculate Nvidia's R&D as a share of revenue for FY2024.

**Expected outcome:** answer

**Expected value:** 14.239519385443684 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **NVDA research_and_development FY2024** (period ending 2024-01-28): $8,675.0 million (8,675,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue $ 215,938 $ 130,497 $ 60,922
  Cost of revenue 62,475 32,639 16,621
  Gross profit 153,463 97,858 44,301
  Operating expenses
> Research and development 18,497 12,914 8,675
  Sales, general and administrative 4,579 3,491 2,654
  Total operating expenses 23,076 16,405 11,329
```
- **NVDA revenue FY2024** (period ending 2024-01-28): $60,922.0 million (60,922,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Consolidated Statements of Income
  (In millions, except per share data)
  Year Ended
  Jan 25, 2026 Jan 26, 2025 Jan 28, 2024
> Revenue $ 215,938 $ 130,497 $ 60,922
  Cost of revenue 62,475 32,639 16,621
  Gross profit 153,463 97,858 44,301

  Revenue $ 116,193 $ 14,304 $ 130,497
  Other segment items (1) 33,318 9,219 42,537
  Operating income $ 82,875 $ 5,085 $ 87,960
  Year Ended Jan 28, 2024
> Revenue $ 47,405 $ 13,517 $ 60,922
  Other segment items (1) 15,389 7,671 23,060
  Operating income $ 32,016 $ 5,846 $ 37,862

  United States $ 149,617 $ 77,482 $ 31,533
  Taiwan (2) 42,345 23,600 14,912
  China (including Hong Kong) 19,677 25,048 12,330
  Other 4,299 4,367 2,147
> Total revenue $ 215,938 $ 130,497 $ 60,922
  (1)In the third quarter of fiscal year 2026, we changed to revenue based upon the location of our customers' headquarters as we believe it provides a better representation of the geographic profile of our revenue. Prior 
  (2)In fiscal year 2026, we estimate 76% of Data Center revenue from Taiwan-headquartered customers was attributed to end customers based in the United States and Europe.
```

## A-test-gen-074  (generated)

**Q:** What was AMD's operating margin in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 10.664280146655504 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AMD operating_income FY2025** (period ending 2025-12-27): $3,694.0 million (3,694,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Data Center $ 3,603 $ 3,482
  Client and Gaming 2,855 1,187
  Embedded 1,243 1,421
  All other (4,007) (4,190)
> Total operating income $ 3,694 $ 1,900
  Data Center
  Data Center net revenue of $16.6 billion in 2025 increased by 32%, compared to net revenue of $12.6 billion in 2024. The increase was primarily driven by strong demand for our AMD EPYC™ processors and AMD Instinct™ GPU a

  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
  Total operating expenses 13,458 10,825 10,059
> Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
  Other income (expense), net 577 181 197

  Data Center $ 3,603 $ 3,482 $ 1,267
  Client and Gaming 2,855 1,187 925
  Embedded 1,243 1,421 2,628
  All Other (4,007) (4,190) (4,419)
> Total operating income $ 3,694 $ 1,900 $ 401
  The following table provides items included in All Other category:
  Year Ended
```
- **AMD revenue FY2025** (period ending 2025-12-27): $34,639.0 million (34,639,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Client 10,640 7,054
  Gaming 3,910 2,595
  Total Client and Gaming 14,550 9,649
  Embedded 3,454 3,557
> Total net revenue $ 34,639 $ 25,785
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097

  Comparison of Gross Margin, Expenses, Interest Expense, Other Income (expense) and Income Taxes
  The following is a summary of certain Consolidated Statement of Operations data for 2025 and 2024:
  December 27, 2025 December 28, 2024
  (In millions, except for percentages)
> Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946

  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
```

## A-test-gen-075  (generated)

**Q:** What did AMD originally report as its selling, general and administrative expense for fiscal 2024, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $2,735.0 million (2,735,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **AMD selling_general_administrative FY2024** (period ending 2024-12-28): $2,735.0 million (2,735,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Gross profit 17,152 12,725
  Gross margin 50
  % 49 %
  Research and development 8,091 6,456
> Marketing, general and administrative 4,144 2,735
  Amortization of acquisition-related intangibles 1,223 1,448
  Interest expense (131) (92)

  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
  Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
> Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
```

## A-test-gen-076  (generated)

**Q:** Has AMD's reported selling, general and administrative expense for fiscal 2023 been revised? Give the original and current figures.

**Expected outcome:** answer

**Expected value:** $2,318.0 million (2,318,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **AMD selling_general_administrative FY2023** (period ending 2023-12-30): $2,318.0 million (2,318,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Amortization of acquisition-related intangibles 1,031 946 942
  Total cost of sales 17,487 13,060 12,220
  Gross profit 17,152 12,725 10,460
  Research and development 8,091 6,456 5,872
> Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
```

## A-test-gen-077  (generated)

**Q:** What did Broadcom originally report as its weighted-average basic shares outstanding for fiscal 2023, and what is the figure now?

**Expected outcome:** answer

**Expected value:** 4,149,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **AVGO weighted_shares_basic FY2023** (period ending 2023-10-29): 4,149,000,000 shares
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.77 $ 1.23 $ 3.30
  Weighted-average shares used in per share calculations:
> Basic 4,712 4,624 4,149
  Diluted 4,853 4,778 4,272
  The accompanying notes are an integral part of these consolidated financial statements.

  Income from continuing operations $ 23,126 $ 6,168 $ 14,082
  Loss from discontinued operations, net of income taxes — (273) —
  Net income $ 23,126 $ 5,895 $ 14,082
  Denominator:
> Weighted-average shares outstanding - basic 4,712 4,624 4,149
  Dilutive effect of equity awards 141 154 123
  Weighted-average shares outstanding - diluted 4,853 4,778 4,272
```

## A-test-gen-078  (generated)

**Q:** Has Nvidia's reported weighted-average diluted shares outstanding for fiscal 2023 been revised? Give the original and current figures.

**Expected outcome:** answer

**Expected value:** 25,070,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **NVDA weighted_shares_diluted FY2023** (period ending 2023-01-29): 25,070,000,000 shares
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Basic $ 2.97 $ 1.21 $ 0.18
  Diluted $ 2.94 $ 1.19 $ 0.17
  Weighted average shares used in per share computation:
  Basic 24,555 24,690 24,870
> Diluted 24,804 24,940 25,070
  See accompanying Notes to the Consolidated Financial Statements.
  52

  Net income $ 72,880 $ 29,760 $ 4,368
  Denominator:
  Basic weighted average shares 24,555 24,690 24,870
  Dilutive impact of outstanding equity awards 249 250 200
> Diluted weighted average shares 24,804 24,940 25,070
  Net income per share:
  Basic (1) $ 2.97 $ 1.21 $ 0.18
```

## A-test-gen-079  (generated)

**Q:** Has Broadcom's reported weighted-average diluted shares outstanding for fiscal 2023 been revised? Give the original and current figures.

**Expected outcome:** answer

**Expected value:** 4,272,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **AVGO weighted_shares_diluted FY2023** (period ending 2023-10-29): 4,272,000,000 shares
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.77 $ 1.23 $ 3.30
  Weighted-average shares used in per share calculations:
  Basic 4,712 4,624 4,149
> Diluted 4,853 4,778 4,272
  The accompanying notes are an integral part of these consolidated financial statements.
  48

  Net income $ 23,126 $ 5,895 $ 14,082
  Denominator:
  Weighted-average shares outstanding - basic 4,712 4,624 4,149
  Dilutive effect of equity awards 141 154 123
> Weighted-average shares outstanding - diluted 4,853 4,778 4,272
  Basic income per share:
  Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39
```

## A-test-gen-080  (generated)

**Q:** Has Nvidia's reported basic earnings per share for fiscal 2024 been revised? Give the original and current figures.

**Expected outcome:** answer

**Expected value:** 1.21 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

**Required warnings:** restated

- **NVDA eps_basic FY2024** (period ending 2024-01-28): 1.21 USD/shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income tax 141,450 84,026 33,818
  Income tax expense 21,383 11,146 4,058
  Net income $ 120,067 $ 72,880 $ 29,760
  Net income per share:
> Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:

  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
  Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
> Basic (1) $ 4.93 $ 2.97 $ 1.21
  Diluted (2) $ 4.90 $ 2.94 $ 1.19
  Anti-dilutive equity awards excluded from diluted net income per share 41 51 150
```

## A-test-han-001  (handwritten)

**Q:** What did Apple spend in total operating expenses in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $57,467.0 million (57,467,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_expenses FY2024** (period ending 2024-09-28): $57,467.0 million (57,467,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
  Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932
  Percentage of total net sales 7 % 7 % 7 %
> Total operating expenses $ 62,151 8 % $ 57,467 5 % $ 54,847
  Percentage of total net sales 15 % 15 % 14 %
  Research and Development

  Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
> Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
```

## A-test-han-002  (handwritten)

**Q:** How much stock-based compensation did Microsoft record in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $11,974.0 million (11,974,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MSFT share_based_compensation FY2025** (period ending 2025-06-30): $11,974.0 million (11,974,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  29,433
  20,958
  Stock-based compensation expense
  12,405
> 11,974
  10,734
  Net recognized losses (gains) on investments and derivatives

  (5,712
  )
  Stock-based compensation expense
  12,405
> 11,974
  10,734
  Other, net

  Stock-based compensation expense
  $
  12,405
  $
> 11,974
  $
  10,734
```

## A-test-han-003  (handwritten)

**Q:** How much did Microsoft report in total liabilities for fiscal 2023?

**Expected outcome:** answer

**Expected value:** $205,753.0 million (205,753,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MSFT total_liabilities FY2023** (period ending 2023-06-30): $205,753.0 million (205,753,000,000)
  - filing: 10-K 0000950170-24-087843 -> https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  27,064
  17,981
  Total liabilities
  243,686
> 205,753
  Commitments and contingencies
  Stockholders' equity:
```

## A-test-han-004  (handwritten)

**Q:** What was Nvidia's diluted weighted average share count for fiscal 2023?

**Expected outcome:** answer

**Expected value:** 25,070,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA weighted_shares_diluted FY2023** (period ending 2023-01-29): 25,070,000,000 shares
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Basic $ 2.97 $ 1.21 $ 0.18
  Diluted $ 2.94 $ 1.19 $ 0.17
  Weighted average shares used in per share computation:
  Basic 24,555 24,690 24,870
> Diluted 24,804 24,940 25,070
  See accompanying Notes to the Consolidated Financial Statements.
  52

  Net income $ 72,880 $ 29,760 $ 4,368
  Denominator:
  Basic weighted average shares 24,555 24,690 24,870
  Dilutive impact of outstanding equity awards 249 250 200
> Diluted weighted average shares 24,804 24,940 25,070
  Net income per share:
  Basic (1) $ 2.97 $ 1.21 $ 0.18
```

## A-test-han-005  (handwritten)

**Q:** What was Microsoft's long-term debt balance at the end of FY2025?

**Expected outcome:** answer

**Expected value:** $43,151.0 million (43,151,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MSFT long_term_debt FY2025** (period ending 2025-06-30): $43,151.0 million (43,151,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (4,864
  )
  Total debt
  40,294
> 43,151
  Current portion of long-term debt
  (9,227
```

## A-test-han-006  (handwritten)

**Q:** How many basic weighted average shares did Intel have outstanding in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 4,530,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC weighted_shares_basic FY2025** (period ending 2025-12-27): 4,530,000,000 shares
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  Weighted average shares of common stock outstanding:
> Basic 4,530 4,280 4,190
  Diluted 4,530 4,280 4,212
  See accompanying notes.

  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  Weighted average shares of common stock outstanding:
  Basic 4,530 4,280 4,190
> Diluted 4,530 4,280 4,212
  See accompanying notes.
  Financial Statements

  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net income (loss) $ 26 $ (19,233) $ 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
  Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
> Weighted average shares of common stock outstanding—basic1 4,530 4,280 4,190
  Dilutive effect of employee equity incentive plans and stock issuances — — 22
  Weighted average shares of common stock outstanding—diluted 4,530 4,280 4,212
```

## A-test-han-007  (handwritten)

**Q:** How much free cash flow did Apple generate in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $98,767.0 million (98,767,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_cash_flow FY2025** (period ending 2025-09-27): $111,482.0 million (111,482,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Inventories 1,400 (1,046) (1,618)
  Other current and non-current assets (9,197) (11,731) (5,684)
  Accounts payable 902 6,020 (1,889)
  Other current and non-current liabilities (11,076) 15,552 3,031
> Cash generated by operating activities 111,482 118,254 110,543
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
```
- **AAPL capital_expenditures FY2025** (period ending 2025-09-27): $12,715.0 million (12,715,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Investing activities:
  Purchases of marketable securities (24,407) (48,656) (29,513)
  Proceeds from maturities of marketable securities 40,907 51,211 39,686
  Proceeds from sales of marketable securities 12,890 11,135 5,828
> Payments for acquisition of property, plant and equipment (12,715) (9,447) (10,959)
  Other (1,480) (1,308) (1,337)
  Cash generated by investing activities 15,195 2,935 3,705
```

## A-test-han-008  (handwritten)

**Q:** What was the value of Nvidia's inventories at the end of fiscal 2024?

**Expected outcome:** answer

**Expected value:** $5,282.0 million (5,282,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA inventory FY2024** (period ending 2024-01-28): $5,282.0 million (5,282,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 8,589 $ 7,280
  Marketable securities 34,621 18,704
  Accounts receivable, net 23,065 9,999
> Inventories 10,080 5,282
  Prepaid expenses and other current assets 3,771 3,080
  Total current assets 80,126 44,345

  Inventories: (In millions)
  Raw materials $ 3,408 $ 1,719
  Work in process 3,399 1,505
  Finished goods 3,273 2,058
> Total inventories (1) $ 10,080 $ 5,282
  (1) In fiscal years 2025 and 2024, we recorded an inventory provision of $1.6 billion and $774 million, respectively, in cost of revenue.
  Jan 26, 2025 Jan 28, 2024 Estimated
```

## A-test-han-009  (handwritten)

**Q:** How much inventory did Intel carry on its balance sheet at the close of fiscal 2024?

**Expected outcome:** answer

**Expected value:** $12,198.0 million (12,198,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC inventory FY2024** (period ending 2024-12-28): $12,198.0 million (12,198,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets:
  Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Accounts receivable, net 3,839 3,478
> Inventories 11,618 12,198
  Other current assets 10,815 9,586
  Total current assets 63,688 47,324

  (In Millions) Dec 27, 2025 Dec 28, 2024
  Raw materials $ 993 $ 1,344
  Work in process 7,840 7,432
  Finished goods 2,785 3,422
> Total inventories $ 11,618 $ 12,198
  Property, Plant and Equipment
  (In Millions) Dec 27, 2025 Dec 28, 2024
```

## A-test-han-010  (handwritten)

**Q:** What was Apple's basic weighted average share count in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 14,948,500,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL weighted_shares_basic FY2025** (period ending 2025-09-27): 14,948,500,000 shares
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16
  Diluted $ 7.46 $ 6.08 $ 6.13
  Shares used in computing earnings per share:
> Basic 14,948,500 15,343,783 15,744,231
  Diluted 15,004,697 15,408,095 15,812,547
  See accompanying Notes to Consolidated Financial Statements.

  2025 2024 2023
  Numerator:
  Net income $ 112,010 $ 93,736 $ 96,995
  Denominator:
> Weighted-average basic shares outstanding 14,948,500 15,343,783 15,744,231
  Effect of dilutive share-based awards 56,197 64,312 68,316
  Weighted-average diluted shares 15,004,697 15,408,095 15,812,547
```

## A-test-han-011  (handwritten)

**Q:** Show Broadcom's gross profit for each fiscal year from 2023 to 2025.

**Expected outcome:** answer

- **AVGO gross_profit FY2023** (period ending 2023-10-29): $24,690.0 million (24,690,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
  Total cost of revenue 20,593 19,065 11,129
> Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
```
- **AVGO gross_profit FY2024** (period ending 2024-11-03): $32,509.0 million (32,509,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of subscriptions and services 2,371 2,983 4 6
  Amortization of acquisition-related intangible assets 6,031 6,023 9 12
  Restructuring charges 76 254 — —
  Total cost of revenue 20,593 19,065 32 37
> Gross margin 43,294 32,509 68 63
  Research and development 10,977 9,310 17 18
  Selling, general and administrative 4,211 4,959 7 10

  Infrastructure software 42 42
  Total net revenue 100 % 100 %
  Net revenue from our semiconductor solutions segment increased due to strong demand for our networking solutions, primarily custom AI accelerators and AI networking products. Net revenue from our infrastructure software 
  Gross Margin
> Gross margin was $43,294 million for fiscal year 2025 compared to $32,509 million for fiscal year 2024. The increase was primarily due to higher software revenue and strong product demand for our AI-related semiconductor
  As a percentage of net revenue, gross margin was 68% and 63% of net revenue for the fiscal years 2025 and 2024, respectively. The increase was primarily due to higher revenue impact on margin and higher infrastructure so
  Research and Development Expense

  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
  Total cost of revenue 20,593 19,065 11,129
> Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
```
- **AVGO gross_profit FY2025** (period ending 2025-11-02): $43,294.0 million (43,294,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of subscriptions and services 2,371 2,983 4 6
  Amortization of acquisition-related intangible assets 6,031 6,023 9 12
  Restructuring charges 76 254 — —
  Total cost of revenue 20,593 19,065 32 37
> Gross margin 43,294 32,509 68 63
  Research and development 10,977 9,310 17 18
  Selling, general and administrative 4,211 4,959 7 10

  Infrastructure software 42 42
  Total net revenue 100 % 100 %
  Net revenue from our semiconductor solutions segment increased due to strong demand for our networking solutions, primarily custom AI accelerators and AI networking products. Net revenue from our infrastructure software 
  Gross Margin
> Gross margin was $43,294 million for fiscal year 2025 compared to $32,509 million for fiscal year 2024. The increase was primarily due to higher software revenue and strong product demand for our AI-related semiconductor
  As a percentage of net revenue, gross margin was 68% and 63% of net revenue for the fiscal years 2025 and 2024, respectively. The increase was primarily due to higher revenue impact on margin and higher infrastructure so
  Research and Development Expense

  Cost of subscriptions and services 2,371 2,983 631
  Amortization of acquisition-related intangible assets 6,031 6,023 1,853
  Restructuring charges 76 254 4
  Total cost of revenue 20,593 19,065 11,129
> Gross margin 43,294 32,509 24,690
  Research and development 10,977 9,310 5,253
  Selling, general and administrative 4,211 4,959 1,592
```

## A-test-han-012  (handwritten)

**Q:** Give Nvidia's diluted share count for fiscal 2023, fiscal 2024 and fiscal 2025.

**Expected outcome:** answer

- **NVDA weighted_shares_diluted FY2023** (period ending 2023-01-29): 25,070,000,000 shares
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Basic $ 2.97 $ 1.21 $ 0.18
  Diluted $ 2.94 $ 1.19 $ 0.17
  Weighted average shares used in per share computation:
  Basic 24,555 24,690 24,870
> Diluted 24,804 24,940 25,070
  See accompanying Notes to the Consolidated Financial Statements.
  52

  Net income $ 72,880 $ 29,760 $ 4,368
  Denominator:
  Basic weighted average shares 24,555 24,690 24,870
  Dilutive impact of outstanding equity awards 249 250 200
> Diluted weighted average shares 24,804 24,940 25,070
  Net income per share:
  Basic (1) $ 2.97 $ 1.21 $ 0.18
```
- **NVDA weighted_shares_diluted FY2024** (period ending 2024-01-28): 24,940,000,000 shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:
  Basic 24,359 24,555 24,690
> Diluted 24,514 24,804 24,940
  See accompanying Notes to the Consolidated Financial Statements.
  51

  Net income $ 120,067 $ 72,880 $ 29,760
  Denominator:
  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
> Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
  Basic (1) $ 4.93 $ 2.97 $ 1.21
```
- **NVDA weighted_shares_diluted FY2025** (period ending 2025-01-26): 24,804,000,000 shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:
  Basic 24,359 24,555 24,690
> Diluted 24,514 24,804 24,940
  See accompanying Notes to the Consolidated Financial Statements.
  51

  Net income $ 120,067 $ 72,880 $ 29,760
  Denominator:
  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
> Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
  Basic (1) $ 4.93 $ 2.97 $ 1.21
```

## A-test-han-013  (handwritten)

**Q:** What operating profit did Broadcom report in FY2023, FY2024 and FY2025?

**Expected outcome:** answer

- **AVGO operating_income FY2023** (period ending 2023-10-29): $16,207.0 million (16,207,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general and administrative 4,211 4,959 1,592
  Amortization of acquisition-related intangible assets 2,031 3,244 1,394
  Restructuring and other charges 591 1,533 244
  Total operating expenses 17,810 19,046 8,483
> Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512

  Amortization of acquisition-related intangible assets 8,062 9,267 3,247
  Stock-based compensation 7,568 5,670 2,171
  Restructuring and other charges 667 1,787 248
  Acquisition-related costs 216 549 252
> Operating income $ 25,484 $ 13,463 $ 16,207
  Geographic Information
  Net revenue by country is based primarily on the geographic shipment or delivery location as specified by the distributors, OEMs, contract manufacturers, channel partners, or software customers who purchased our products
```
- **AVGO operating_income FY2024** (period ending 2024-11-03): $13,463.0 million (13,463,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general and administrative 4,211 4,959 7 10
  Amortization of acquisition-related intangible assets 2,031 3,244 3 6
  Restructuring and other charges 591 1,533 1 3
  Total operating expenses 17,810 19,046 28 37
> Operating income $ 25,484 $ 13,463 40 % 26 %
  In fiscal year 2025, we included upfront license revenue of $7,800 million within products revenue. To conform to the current year presentation, we reclassified $4,601 million of upfront license revenue from subscription
  Net Revenue

  (In millions, except percentages)
  Semiconductor solutions $ 21,232 $ 16,759 $ 4,473 27 %
  Infrastructure software 20,765 13,977 6,788 49 %
  Unallocated expenses (16,513) (17,273) 760 (4) %
> Total operating income $ 25,484 $ 13,463 $ 12,021 89 %
  Operating income from our semiconductor solutions segment increased due to strong demand for our networking solutions, primarily custom AI accelerators and AI networking products.
  Higher operating income from our infrastructure software segment was primarily due to strong demand for our VCF product, including license revenue recognized on contracts where customers do not have the right to terminat

  Selling, general and administrative 4,211 4,959 1,592
  Amortization of acquisition-related intangible assets 2,031 3,244 1,394
  Restructuring and other charges 591 1,533 244
  Total operating expenses 17,810 19,046 8,483
> Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512
```
- **AVGO operating_income FY2025** (period ending 2025-11-02): $25,484.0 million (25,484,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general and administrative 4,211 4,959 7 10
  Amortization of acquisition-related intangible assets 2,031 3,244 3 6
  Restructuring and other charges 591 1,533 1 3
  Total operating expenses 17,810 19,046 28 37
> Operating income $ 25,484 $ 13,463 40 % 26 %
  In fiscal year 2025, we included upfront license revenue of $7,800 million within products revenue. To conform to the current year presentation, we reclassified $4,601 million of upfront license revenue from subscription
  Net Revenue

  (In millions, except percentages)
  Semiconductor solutions $ 21,232 $ 16,759 $ 4,473 27 %
  Infrastructure software 20,765 13,977 6,788 49 %
  Unallocated expenses (16,513) (17,273) 760 (4) %
> Total operating income $ 25,484 $ 13,463 $ 12,021 89 %
  Operating income from our semiconductor solutions segment increased due to strong demand for our networking solutions, primarily custom AI accelerators and AI networking products.
  Higher operating income from our infrastructure software segment was primarily due to strong demand for our VCF product, including license revenue recognized on contracts where customers do not have the right to terminat

  Selling, general and administrative 4,211 4,959 1,592
  Amortization of acquisition-related intangible assets 2,031 3,244 1,394
  Restructuring and other charges 591 1,533 244
  Total operating expenses 17,810 19,046 8,483
> Operating income 25,484 13,463 16,207
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512
```

## A-test-han-014  (handwritten)

**Q:** List AMD's total operating expenses for FY2023, FY2024, and FY2025.

**Expected outcome:** answer

- **AMD operating_expenses FY2023** (period ending 2023-12-30): $10,059.0 million (10,059,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
> Total operating expenses 13,458 10,825 10,059
  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
```
- **AMD operating_expenses FY2024** (period ending 2024-12-28): $10,825.0 million (10,825,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
> Total operating expenses 13,458 10,825 10,059
  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
```
- **AMD operating_expenses FY2025** (period ending 2025-12-27): $13,458.0 million (13,458,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 8,091 6,456 5,872
  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
> Total operating expenses 13,458 10,825 10,059
  Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
```

## A-test-han-015  (handwritten)

**Q:** Who earned more in fiscal 2024, Apple or Microsoft? Give each company's net income.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL net_income FY2024** (period ending 2024-09-28): $93,736.0 million (93,736,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
  Provision for income taxes 20,719 29,749 16,741
> Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Net income $ 112,010 $ 93,736 $ 96,995
  Other comprehensive income/(loss):
  Change in foreign currency translation, net of tax (267) 395 (765)

  Share-based compensation 13,246 12,034 11,138
  Ending balances 93,568 83,276 73,812
  Accumulated deficit:
  Beginning balances (19,154) (214) (3,068)
> Net income 112,010 93,736 96,995
  Dividends and dividend equivalents declared (15,413) (15,218) (14,996)
  Common stock withheld related to net share settlement of equity awards (1,655) (1,612) (2,099)
```
- **MSFT net_income FY2024** (period ending 2024-06-30): $88,136.0 million (88,136,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  133,749
  $
  101,832
  $
> 88,136
  31%
  16%

  133,749
  $
  101,832
  $
> 88,136
  Earnings per share:
  Basic

  133,749
  $
  101,832
  $
> 88,136
  Other comprehensive income (loss), net of tax:
  Net change related to derivatives
```

## A-test-han-016  (handwritten)

**Q:** How did Apple's FY2025 net sales compare with Intel's FY2025 revenue?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL revenue FY2025** (period ending 2025-09-27): $416,161.0 million (416,161,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **INTC revenue FY2025** (period ending 2025-12-27): $52,853.0 million (52,853,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  All Other
  Corporate Unallocated
  Intersegment Eliminations
  Total Consolidated
> Revenue $ 32,228 $ 16,919 $ 49,147 $ 17,826 $ 3,563 $ — $ (17,683) $ 52,853
  Cost of sales and operating expenses 22,911 13,497 36,408 28,144 3,299 5,518 (18,302) 55,067
  Operating income (loss) $ 9,317 $ 3,422 $ 12,739 $ (10,318) $ 264 $ (5,518) $ 619 $ (2,214)
```

## A-test-han-017  (handwritten)

**Q:** Put Apple's total assets next to AMD's for fiscal 2023.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL total_assets FY2023** (period ending 2023-09-30): $352,583.0 million (352,583,000,000)
  - filing: 10-K 0000320193-24-000123 -> https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Marketable securities 91,479 100,544
  Property, plant and equipment, net 45,680 43,715
  Other non-current assets 74,834 64,758
  Total non-current assets 211,993 209,017
> Total assets $ 364,980 $ 352,583
  LIABILITIES AND SHAREHOLDERS' EQUITY:
  Current liabilities:

  Common stock and additional paid-in capital, $0.00001 par value: 50,400,000 shares authorized; 15,116,786 and 15,550,061 shares issued and outstanding, respectively 83,276 73,812
  Accumulated deficit (19,154) (214)
  Accumulated other comprehensive loss (7,172) (11,452)
  Total shareholders' equity 56,950 62,146
> Total liabilities and shareholders' equity $ 364,980 $ 352,583
  See accompanying Notes to Consolidated Financial Statements.
  Apple Inc. | 2024 Form 10-K | 31
```
- **AMD total_assets FY2023** (period ending 2023-12-30): $67,885.0 million (67,885,000,000)
  - filing: 10-K 0000002488-25-000012 -> https://www.sec.gov/Archives/edgar/data/2488/000000248825000012/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Acquisition-related intangibles 18,930 21,363
  Investment: equity method 149 99
  Deferred tax assets, net 688 366
  Other non-current assets 3,146 2,805
> Total assets $ 69,226 $ 67,885
  LIABILITIES AND STOCKHOLDERS' EQUITY
  Current liabilities:

  Treasury stock, at cost (shares held: 58 and 47) (6,106) (4,514)
  Retained earnings 2,364 723
  Accumulated other comprehensive loss (69) (10)
  Total stockholders' equity 57,568 55,892
> Total liabilities and stockholders' equity $ 69,226 $ 67,885
  See accompanying notes to the Consolidated Financial Statements.
  55
```

## A-test-han-018  (handwritten)

**Q:** Compare the total assets Nvidia and Intel reported for FY2023.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **NVDA total_assets FY2023** (period ending 2023-01-29): $41,182.0 million (41,182,000,000)
  - filing: 10-K 0001045810-24-000029 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581024000029/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Goodwill 4,430 4,372
  Intangible assets, net 1,112 1,676
  Deferred income tax assets 6,081 3,396
  Other assets 4,500 3,820
> Total assets $ 65,728 $ 41,182
  Liabilities and Shareholders' Equity
  Current liabilities:

  Additional paid-in capital 13,132 11,971
  Accumulated other comprehensive income (loss) 27 (43)
  Retained earnings 29,817 10,171
  Total shareholders' equity 42,978 22,101
> Total liabilities and shareholders' equity $ 65,728 $ 41,182
  See accompanying notes to the consolidated financial statements.
  52
```
- **INTC total_assets FY2023** (period ending 2023-12-30): $191,572.0 million (191,572,000,000)
  - filing: 10-K 0000050863-25-000009 -> https://www.sec.gov/Archives/edgar/data/50863/000005086325000009/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Equity investments 5,383 5,829
  Goodwill 24,693 27,591
  Identified intangible assets, net 3,691 4,589
  Other long-term assets 7,475 13,647
> Total assets $ 196,485 $ 191,572
  Liabilities and stockholders' equity
  Current liabilities:

  Retained earnings 49,032 69,156
  Total Intel stockholders' equity 99,270 105,590
  Non-controlling interests 5,762 4,375
  Total stockholders' equity 105,032 109,965
> Total liabilities and stockholders' equity $ 196,485 $ 191,572
  See accompanying notes.
  Financial Statements Consolidated Balance Sheets
```

## A-test-han-019  (handwritten)

**Q:** Which company recorded more stock-based compensation in FY2025, Apple or AMD? Give both amounts.

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AAPL share_based_compensation FY2025** (period ending 2025-09-27): $12,863.0 million (12,863,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating activities:
  Net income 112,010 93,736 96,995
  Adjustments to reconcile net income to cash generated by operating activities:
  Depreciation and amortization 11,698 11,445 11,519
> Share-based compensation expense 12,863 11,688 10,833
  Other (89) (2,266) (2,227)
  Changes in operating assets and liabilities:

  The total vesting-date fair value of RSUs was $17.1 billion, $15.8 billion and $15.9 billion for 2025, 2024 and 2023, respectively. The majority of RSUs that vested in 2025, 2024 and 2023 were net share settled such that
  Share-Based Compensation
  The following table shows share-based compensation expense and the related income tax benefit included in the Consolidated Statements of Operations for 2025, 2024 and 2023 (in millions):
  2025 2024 2023
> Share-based compensation expense $ 12,863 $ 11,688 $ 10,833
  Income tax benefit related to share-based compensation expense $ (3,602) $ (3,350) $ (3,421)
  As of September 27, 2025, the total unrecognized compensation cost related to outstanding RSUs was $21.8 billion, which the Company expects to recognize over a weighted-average period of 2.5 years.
```
- **AMD share_based_compensation FY2025** (period ending 2025-12-27): $1,638.0 million (1,638,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Balance, end of period $ 17 $ 17 $ 17
  Additional paid-in capital
  Balance, beginning of period $ 61,362 $ 59,676 $ 58,005
  Common stock issued under employee equity plans 285 279 273
> Stock-based compensation 1,638 1,407 1,384
  Issuance of common stock to settle convertible debt — — 1
  Reissuance of treasury stock 80 — —

  Income from discontinued operations, net of tax (66) — —
  Adjustments to reconcile net income to net cash provided by operating activities:
  Depreciation and amortization 750 671 642
  Amortization of acquisition-related intangibles 2,254 2,393 2,811
> Stock-based compensation 1,638 1,407 1,384
  (Gains) losses on long-term investments, net (341) — (1)
  Deferred income taxes 248 (1,163) (1,019)

  2023
  (In millions)
  Operating loss:
  Amortization of acquisition-related intangibles $ 2,254 $ 2,394 $ 2,811
> Stock-based compensation expense 1,638 1,407 1,384
  Acquisition-related and other costs 228 186 258
  Restructuring charges — 186 —
```

## A-test-han-020  (handwritten)

**Q:** By how many dollars did Apple's total operating expenses change from FY2024 to FY2025? Give both figures.

**Expected outcome:** answer

**Expected value:** $4,684.0 million (4,684,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL operating_expenses FY2024** (period ending 2024-09-28): $57,467.0 million (57,467,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
  Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932
  Percentage of total net sales 7 % 7 % 7 %
> Total operating expenses $ 62,151 8 % $ 57,467 5 % $ 54,847
  Percentage of total net sales 15 % 15 % 14 %
  Research and Development

  Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
> Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
```
- **AAPL operating_expenses FY2025** (period ending 2025-09-27): $62,151.0 million (62,151,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total operating expenses (income statement, for the fiscal year)
  - Also called: operating expenses, total operating expenses, opex
  - Not the same as: CostsAndExpenses (also includes cost of revenue)
  - Not the same as: CostOfRevenue (cost of revenue only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development $ 34,550 10 % $ 31,370 5 % $ 29,915
  Percentage of total net sales 8 % 8 % 8 %
  Selling, general and administrative $ 27,601 6 % $ 26,097 5 % $ 24,932
  Percentage of total net sales 7 % 7 % 7 %
> Total operating expenses $ 62,151 8 % $ 57,467 5 % $ 54,847
  Percentage of total net sales 15 % 15 % 14 %
  Research and Development

  Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
  Selling, general and administrative 27,601 26,097 24,932
> Total operating expenses 62,151 57,467 54,847
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
```

## A-test-han-021  (handwritten)

**Q:** How much did Apple's net sales go up or down from fiscal 2023 to fiscal 2024, in dollars?

**Expected outcome:** answer

**Expected value:** $7,750.0 million (7,750,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AAPL revenue FY2023** (period ending 2023-09-30): $383,285.0 million (383,285,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-han-022  (handwritten)

**Q:** What was the dollar change in Intel's net income between fiscal 2024 and fiscal 2025?

**Expected outcome:** answer

**Expected value:** $18,489.0 million (18,489,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC net_income FY2024** (period ending 2024-12-28): $-18,756.0 million (-18,756,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Share-based compensation — 3,088 — — 141 3,229
  Restricted stock unit withholdings (16) (683) — 150 — (533)
  Cash dividends declared ($0.74 per share of common stock) — — — (3,088) — (3,088)
  Balance as of December 30, 2023 4,228 $ 36,649 $ (215) $ 69,156 $ 4,375 $ 109,965
> Net income (loss) — — — (18,756) (477) (19,233)
  Other comprehensive income (loss) — — (496) — — (496)
  Net proceeds from partner contributions — 11,012 — — 1,702 12,714
```
- **INTC net_income FY2025** (period ending 2025-12-27): $-267.0 million (-267,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Restricted stock unit withholdings (21) (862) — 231 — (631)
  Cash dividends declared ($0.38 per share of common stock) — — — (1,599) — (1,599)
  Balance as of December 28, 2024 4,330 $ 50,949 $ (711) $ 49,032 $ 5,762 $ 105,032
  Opening balance adjustment1 — — — 49 — 49
> Net income (loss) — — — (267) 293 26
  Other comprehensive income (loss) — — 824 — — 824
  Net proceeds from stock issuances and warrants2 580 11,835 — — — 11,835
```

## A-test-han-023  (handwritten)

**Q:** How many dollars of revenue did Intel gain or lose from FY2023 to FY2024?

**Expected outcome:** answer

**Expected value:** $-1,127.0 million (-1,127,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC revenue FY2023** (period ending 2023-12-30): $54,228.0 million (54,228,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  All Other
  Corporate Unallocated
  Intersegment Eliminations
  Total Consolidated
> Revenue $ 32,305 $ 15,980 $ 48,285 $ 18,504 $ 5,463 $ — $ (18,024) $ 54,228
  Cost of sales and operating expenses 22,177 15,035 37,212 25,587 3,956 5,199 (17,819) 54,135
  Operating income (loss) $ 10,128 $ 945 $ 11,073 $ (7,083) $ 1,507 $ (5,199) $ (205) $ 93
```
- **INTC revenue FY2024** (period ending 2024-12-28): $53,101.0 million (53,101,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  Year Ended (In Millions) Dec 28, 2024
  Intel Products
  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
> Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
  Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
```

## A-test-han-024  (handwritten)

**Q:** How much did Nvidia's income from operations change between FY2023 and FY2024? Include both amounts.

**Expected outcome:** answer

**Expected value:** $28,748.0 million (28,748,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **NVDA operating_income FY2023** (period ending 2023-01-29): $4,224.0 million (4,224,000,000)
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 12,914 8,675 7,339
  Sales, general and administrative 3,491 2,654 2,440
  Acquisition termination cost — — 1,353
  Total operating expenses 16,405 11,329 11,132
> Operating income 81,453 32,972 4,224
  Interest income 1,786 866 267
  Interest expense (247) (257) (262)

  Operating income (loss) $ 32,016 $ 5,846 $ (4,890) $ 32,972
  Year Ended Jan 29, 2023
  Revenue $ 15,068 $ 11,906 $ — $ 26,974
  Other segment items (1) 9,985 7,354
> Operating income (loss) $ 5,083 $ 4,552 $ (5,411) $ 4,224
  78
  Table of Contents
```
- **NVDA operating_income FY2024** (period ending 2024-01-28): $32,972.0 million (32,972,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating expenses
  Research and development 18,497 12,914 8,675
  Sales, general and administrative 4,579 3,491 2,654
  Total operating expenses 23,076 16,405 11,329
> Operating income 130,387 81,453 32,972
  Interest income 2,300 1,786 866
  Interest expense (259) (247) (257)
```

## A-test-han-025  (handwritten)

**Q:** What was the percentage change in Intel's net income from fiscal 2024 to fiscal 2025?

**Expected outcome:** not_meaningful

- **INTC net_income FY2024** (period ending 2024-12-28): $-18,756.0 million (-18,756,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Share-based compensation — 3,088 — — 141 3,229
  Restricted stock unit withholdings (16) (683) — 150 — (533)
  Cash dividends declared ($0.74 per share of common stock) — — — (3,088) — (3,088)
  Balance as of December 30, 2023 4,228 $ 36,649 $ (215) $ 69,156 $ 4,375 $ 109,965
> Net income (loss) — — — (18,756) (477) (19,233)
  Other comprehensive income (loss) — — (496) — — (496)
  Net proceeds from partner contributions — 11,012 — — 1,702 12,714
```
- **INTC net_income FY2025** (period ending 2025-12-27): $-267.0 million (-267,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Restricted stock unit withholdings (21) (862) — 231 — (631)
  Cash dividends declared ($0.38 per share of common stock) — — — (1,599) — (1,599)
  Balance as of December 28, 2024 4,330 $ 50,949 $ (711) $ 49,032 $ 5,762 $ 105,032
  Opening balance adjustment1 — — — 49 — 49
> Net income (loss) — — — (267) 293 26
  Other comprehensive income (loss) — — 824 — — 824
  Net proceeds from stock issuances and warrants2 580 11,835 — — — 11,835
```

## A-test-han-026  (handwritten)

**Q:** By what percent did Apple's total assets grow or shrink between the end of fiscal 2024 and the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** -1.5724149268453065 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL total_assets FY2024** (period ending 2024-09-28): $364,980.0 million (364,980,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Marketable securities 77,723 91,479
  Property, plant and equipment, net 49,834 45,680
  Other non-current assets 83,727 74,834
  Total non-current assets 211,284 211,993
> Total assets $ 359,241 $ 364,980
  LIABILITIES AND SHAREHOLDERS' EQUITY:
  Current liabilities:

  Common stock and additional paid-in capital, $0.00001 par value: 50,400,000 shares authorized; 14,773,260 and 15,116,786 shares issued and outstanding, respectively 93,568 83,276
  Accumulated deficit (14,264) (19,154)
  Accumulated other comprehensive loss (5,571) (7,172)
  Total shareholders' equity 73,733 56,950
> Total liabilities and shareholders' equity $ 359,241 $ 364,980
  See accompanying Notes to Consolidated Financial Statements.
  Apple Inc. | 2025 Form 10-K | 31
```
- **AAPL total_assets FY2025** (period ending 2025-09-27): $359,241.0 million (359,241,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Marketable securities 77,723 91,479
  Property, plant and equipment, net 49,834 45,680
  Other non-current assets 83,727 74,834
  Total non-current assets 211,284 211,993
> Total assets $ 359,241 $ 364,980
  LIABILITIES AND SHAREHOLDERS' EQUITY:
  Current liabilities:

  Common stock and additional paid-in capital, $0.00001 par value: 50,400,000 shares authorized; 14,773,260 and 15,116,786 shares issued and outstanding, respectively 93,568 83,276
  Accumulated deficit (14,264) (19,154)
  Accumulated other comprehensive loss (5,571) (7,172)
  Total shareholders' equity 73,733 56,950
> Total liabilities and shareholders' equity $ 359,241 $ 364,980
  See accompanying Notes to Consolidated Financial Statements.
  Apple Inc. | 2025 Form 10-K | 31
```

## A-test-han-027  (handwritten)

**Q:** By what percentage did Apple's gross margin dollars change from FY2024 to FY2025? Give both figures.

**Expected outcome:** answer

**Expected value:** 8.035066940442654 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL gross_profit FY2024** (period ending 2024-09-28): $180,683.0 million (180,683,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Gross margin:
  Products $ 112,887 $ 109,633 $ 108,803
  Services 82,314 71,050 60,345
> Total gross margin $ 195,201 $ 180,683 $ 169,148
  Gross margin percentage:
  Products 36.8 % 37.2 % 36.5 %

  Cost of sales:
  Products 194,116 185,233 189,282
  Services 26,844 25,119 24,855
  Total cost of sales 220,960 210,352 214,137
> Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
```
- **AAPL gross_profit FY2025** (period ending 2025-09-27): $195,201.0 million (195,201,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Gross margin:
  Products $ 112,887 $ 109,633 $ 108,803
  Services 82,314 71,050 60,345
> Total gross margin $ 195,201 $ 180,683 $ 169,148
  Gross margin percentage:
  Products 36.8 % 37.2 % 36.5 %

  Cost of sales:
  Products 194,116 185,233 189,282
  Services 26,844 25,119 24,855
  Total cost of sales 220,960 210,352 214,137
> Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
```

## A-test-han-028  (handwritten)

**Q:** How fast did Microsoft's revenue grow from fiscal 2023 to fiscal 2024, in percent?

**Expected outcome:** answer

**Expected value:** 15.66996201307128 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT revenue FY2023** (period ending 2023-06-30): $211,915.0 million (211,915,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  147,216
  Total revenue
  281,724
  245,122
> 211,915
  Cost of revenue:
  Product

  281,724
  $
  245,122
  $
> 211,915
  Cost of revenue
  87,831

  281,724
  $
  245,122
  $
> 211,915
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```
- **MSFT revenue FY2024** (period ending 2024-06-30): $245,122.0 million (245,122,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  180,349
  Total revenue
  331,839
  281,724
> 245,122
  Cost of revenue:
  Product

  331,839
  $
  281,724
  $
> 245,122
  Cost of revenue
  106,374

  331,839
  $
  281,724
  $
> 245,122
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```

## A-test-han-029  (handwritten)

**Q:** What was the percentage change in Microsoft's cost of products and services from FY2024 to FY2025? Include both amounts.

**Expected outcome:** answer

**Expected value:** 18.50797420190517 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT cost_of_revenue FY2024** (period ending 2024-06-30): $74,114.0 million (74,114,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  58,842
  Total cost of revenue
  106,374
  87,831
> 74,114
  Gross margin
  225,465

  245,122
  Cost of revenue
  106,374
  87,831
> 74,114
  Operating expenses
  70,228
```
- **MSFT cost_of_revenue FY2025** (period ending 2025-06-30): $87,831.0 million (87,831,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  281,724
  18%
  Cost of revenue
  106,374
> 87,831
  21%
  Operating expenses

  74,330
  58,842
  Total cost of revenue
  106,374
> 87,831
  74,114
  Gross margin

  $
  245,122
  Cost of revenue
  106,374
> 87,831
  74,114
  Operating expenses
```

## A-test-han-030  (handwritten)

**Q:** By what percentage did Intel's long-term debt change from the end of FY2023 to the end of FY2024?

**Expected outcome:** answer

**Expected value:** 1.5121990825315634 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **INTC long_term_debt FY2023** (period ending 2023-12-30): $49,266.0 million (49,266,000,000)
  - filing: 10-K 0000050863-25-000009 -> https://www.sec.gov/Archives/edgar/data/50863/000005086325000009/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In Millions) Dec 28, 2024 Dec 30, 2023
  Cash and cash equivalents $ 8,249 $ 7,079
  Short-term investments 13,813 17,955
  Total cash and short-term investments $ 22,062 $ 25,034
> Total debt $ 50,011 $ 49,266
  We suspended the declaration of quarterly dividends starting with Q4 2024. We are prohibited under our commercial CHIPS Act agreement from paying dividends for the next two years and are subject to limitations on the pay
  MD&A

  5.00%, due September 2052 4.24% 445 445
  Total senior notes and other borrowings 50,985 50,285
  Unamortized premium/discount, issuance costs and other (392) (445)
  Hedge accounting fair value adjustments (582) (574)
> Long-term debt 50,011 49,266
  Current portion of long-term debt2 (3,729) (2,288)
  Total long-term debt $ 46,282 $ 46,978
```
- **INTC long_term_debt FY2024** (period ending 2024-12-28): $50,011.0 million (50,011,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Long-term debt (balance sheet, at fiscal year end)
  - Also called: long-term debt, long term debt
  - Not the same as: LongTermDebtNoncurrent (noncurrent portion only)
  - Not the same as: LongTermDebtAndCapitalLeaseObligations (noncurrent portion only (taxonomy definition))
  - Not the same as: DebtLongtermAndShorttermCombinedAmount (includes short-term debt)
  - Not the same as: LongTermDebtCurrent (current portion only)
  - Not the same as: ProceedsFromIssuanceOfLongTermDebt (cash flow)
  - Not the same as: DebtInstrumentFaceAmount (face value of one instrument)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In Millions) Dec 27, 2025 Dec 28, 2024
  Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Total cash and short-term investments $ 37,416 $ 22,062
> Total debt $ 46,585 $ 50,011
  In 2025, we settled in cash $3.7 billion of our senior notes that matured in March 2025 and July 2025. We expect to replace or amend the 364-day $5.0 billion credit facility agreement prior to its maturity at the end of 
  Our total cash and investments and related cash flows may be affected by certain discretionary actions we may take with customers and suppliers to accelerate or delay certain cash receipts or payments to manage liquidity

  5.00%, due September 2052 4.24% 445 445
  Total senior notes and other borrowings 47,235 50,985
  Unamortized premium/discount, issuance costs and other (384) (392)
  Hedge accounting fair value adjustments (266) (582)
> Long-term debt 46,585 50,011
  Current portion of long-term debt2 (2,499) (3,729)
  Total long-term debt $ 44,086 $ 46,282
```

## A-test-han-031  (handwritten)

**Q:** How many percentage points did Apple's net profit margin change from FY2023 to FY2024?

**Expected outcome:** answer

**Expected value:** -1.3349784943764154 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL net_income FY2023** (period ending 2023-09-30): $96,995.0 million (96,995,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
  Provision for income taxes 20,719 29,749 16,741
> Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Net income $ 112,010 $ 93,736 $ 96,995
  Other comprehensive income/(loss):
  Change in foreign currency translation, net of tax (267) 395 (765)

  Share-based compensation 13,246 12,034 11,138
  Ending balances 93,568 83,276 73,812
  Accumulated deficit:
  Beginning balances (19,154) (214) (3,068)
> Net income 112,010 93,736 96,995
  Dividends and dividend equivalents declared (15,413) (15,218) (14,996)
  Common stock withheld related to net share settlement of equity awards (1,655) (1,612) (2,099)
```
- **AAPL revenue FY2023** (period ending 2023-09-30): $383,285.0 million (383,285,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **AAPL net_income FY2024** (period ending 2024-09-28): $93,736.0 million (93,736,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 133,050 123,216 114,301
  Other income/(expense), net (321) 269 (565)
  Income before provision for income taxes 132,729 123,485 113,736
  Provision for income taxes 20,719 29,749 16,741
> Net income $ 112,010 $ 93,736 $ 96,995
  Earnings per share:
  Basic $ 7.49 $ 6.11 $ 6.16

  September 27,
  2025 September 28,
  2024 September 30,
  2023
> Net income $ 112,010 $ 93,736 $ 96,995
  Other comprehensive income/(loss):
  Change in foreign currency translation, net of tax (267) 395 (765)

  Share-based compensation 13,246 12,034 11,138
  Ending balances 93,568 83,276 73,812
  Accumulated deficit:
  Beginning balances (19,154) (214) (3,068)
> Net income 112,010 93,736 96,995
  Dividends and dividend equivalents declared (15,413) (15,218) (14,996)
  Common stock withheld related to net share settlement of equity awards (1,655) (1,612) (2,099)
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-han-032  (handwritten)

**Q:** How many percentage points did Apple's gross margin percentage move from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 2.075220238026371 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AAPL gross_profit FY2023** (period ending 2023-09-30): $169,148.0 million (169,148,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Gross margin:
  Products $ 112,887 $ 109,633 $ 108,803
  Services 82,314 71,050 60,345
> Total gross margin $ 195,201 $ 180,683 $ 169,148
  Gross margin percentage:
  Products 36.8 % 37.2 % 36.5 %

  Cost of sales:
  Products 194,116 185,233 189,282
  Services 26,844 25,119 24,855
  Total cost of sales 220,960 210,352 214,137
> Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
```
- **AAPL revenue FY2023** (period ending 2023-09-30): $383,285.0 million (383,285,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```
- **AAPL gross_profit FY2024** (period ending 2024-09-28): $180,683.0 million (180,683,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Gross margin:
  Products $ 112,887 $ 109,633 $ 108,803
  Services 82,314 71,050 60,345
> Total gross margin $ 195,201 $ 180,683 $ 169,148
  Gross margin percentage:
  Products 36.8 % 37.2 % 36.5 %

  Cost of sales:
  Products 194,116 185,233 189,282
  Services 26,844 25,119 24,855
  Total cost of sales 220,960 210,352 214,137
> Gross margin 195,201 180,683 169,148
  Operating expenses:
  Research and development 34,550 31,370 29,915
```
- **AAPL revenue FY2024** (period ending 2024-09-28): $391,035.0 million (391,035,000,000)
  - filing: 10-K 0000320193-25-000079 -> https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe 111,032 10 % 101,328 7 % 94,294
  Greater China 64,377 (4) % 66,952 (8) % 72,559
  Japan 28,703 15 % 25,052 3 % 24,257
  Rest of Asia Pacific 33,696 10 % 30,658 4 % 29,615
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  Americas
  Americas net sales increased during 2025 compared to 2024 primarily due to higher net sales of iPhone and Services. The weakness in foreign currencies relative to the U.S. dollar had an unfavorable year-over-year impact 

  Mac 33,708 12 % 29,984 2 % 29,357
  iPad 28,023 5 % 26,694 (6) % 28,300
  Wearables, Home and Accessories 35,686 (4) % 37,005 (7) % 39,845
  Services (1) 109,158 14 % 96,169 13 % 85,200
> Total net sales $ 416,161 6 % $ 391,035 2 % $ 383,285
  (1)Services net sales include amortization of the deferred value of services bundled in the sales price of certain products.
  iPhone

  2023
  Net sales:
  Products $ 307,003 $ 294,866 $ 298,085
  Services 109,158 96,169 85,200
> Total net sales 416,161 391,035 383,285
  Cost of sales:
  Products 194,116 185,233 189,282
```

## A-test-han-033  (handwritten)

**Q:** Did Intel's R&D as a percentage of revenue rise or fall from fiscal 2023 to fiscal 2024, and by how many percentage points?

**Expected outcome:** answer

**Expected value:** 1.5696087549633309 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **INTC research_and_development FY2023** (period ending 2023-12-30): $16,046.0 million (16,046,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
> Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %

  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
> Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
```
- **INTC revenue FY2023** (period ending 2023-12-30): $54,228.0 million (54,228,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  All Other
  Corporate Unallocated
  Intersegment Eliminations
  Total Consolidated
> Revenue $ 32,305 $ 15,980 $ 48,285 $ 18,504 $ 5,463 $ — $ (18,024) $ 54,228
  Cost of sales and operating expenses 22,177 15,035 37,212 25,587 3,956 5,199 (17,819) 54,135
  Operating income (loss) $ 10,128 $ 945 $ 11,073 $ (7,083) $ 1,507 $ (5,199) $ (205) $ 93
```
- **INTC research_and_development FY2024** (period ending 2024-12-28): $16,546.0 million (16,546,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
> Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %

  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
> Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
```
- **INTC revenue FY2024** (period ending 2024-12-28): $53,101.0 million (53,101,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  Year Ended (In Millions) Dec 28, 2024
  Intel Products
  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
> Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
  Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
```

## A-test-han-034  (handwritten)

**Q:** What was the percentage-point change in Microsoft's R&D intensity from FY2023 to FY2024?

**Expected outcome:** answer

**Expected value:** -0.794072408618865 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT research_and_development FY2023** (period ending 2023-06-30): $27,195.0 million (27,195,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  146,052
  Research and development
  32,488
  29,510
> 27,195
  Sales and marketing
  25,654
```
- **MSFT revenue FY2023** (period ending 2023-06-30): $211,915.0 million (211,915,000,000)
  - filing: 10-K 0000950170-25-100235 -> https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  147,216
  Total revenue
  281,724
  245,122
> 211,915
  Cost of revenue:
  Product

  281,724
  $
  245,122
  $
> 211,915
  Cost of revenue
  87,831

  281,724
  $
  245,122
  $
> 211,915
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```
- **MSFT research_and_development FY2024** (period ending 2024-06-30): $29,510.0 million (29,510,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  171,008
  Research and development
  35,562
  32,488
> 29,510
  Sales and marketing
  26,710
```
- **MSFT revenue FY2024** (period ending 2024-06-30): $245,122.0 million (245,122,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  180,349
  Total revenue
  331,839
  281,724
> 245,122
  Cost of revenue:
  Product

  331,839
  $
  281,724
  $
> 245,122
  Cost of revenue
  106,374

  331,839
  $
  281,724
  $
> 245,122
  (a)
  Includes billings to OEMs and certain multinational organizations because of the nature of these businesses and the impracticability of determining the geographic source of the revenue.
```

## A-test-han-035  (handwritten)

**Q:** What share of Intel's FY2024 revenue went to R&D?

**Expected outcome:** answer

**Expected value:** 31.159488521873413 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **INTC research_and_development FY2024** (period ending 2024-12-28): $16,546.0 million (16,546,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue1
  Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %
> Research and development 13,774 26.1 % 16,546 31.2 % 16,046 29.6 %
  Marketing, general, and administrative 4,624 8.7 % 5,507 10.4 % 5,634 10.4 %
  Restructuring and other charges 2,191 4.1 % 6,970 13.1 % (62) (0.1) %

  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
  Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711
> Research and development 13,774 16,546 16,046
  Marketing, general, and administrative 4,624 5,507 5,634
  Restructuring and other charges 2,191 6,970 (62)
```
- **INTC revenue FY2024** (period ending 2024-12-28): $53,101.0 million (53,101,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  Year Ended (In Millions) Dec 28, 2024
  Intel Products
  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
> Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
  Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
```

## A-test-han-036  (handwritten)

**Q:** What operating margin did AMD earn in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 7.368625169672289 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AMD operating_income FY2024** (period ending 2024-12-28): $1,900.0 million (1,900,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Data Center $ 3,603 $ 3,482
  Client and Gaming 2,855 1,187
  Embedded 1,243 1,421
  All other (4,007) (4,190)
> Total operating income $ 3,694 $ 1,900
  Data Center
  Data Center net revenue of $16.6 billion in 2025 increased by 32%, compared to net revenue of $12.6 billion in 2024. The increase was primarily driven by strong demand for our AMD EPYC™ processors and AMD Instinct™ GPU a

  Marketing, general and administrative 4,144 2,735 2,318
  Amortization of acquisition-related intangibles 1,223 1,448 1,869
  Restructuring charges — 186 —
  Total operating expenses 13,458 10,825 10,059
> Operating income 3,694 1,900 401
  Interest expense (131) (92) (106)
  Other income (expense), net 577 181 197

  Data Center $ 3,603 $ 3,482 $ 1,267
  Client and Gaming 2,855 1,187 925
  Embedded 1,243 1,421 2,628
  All Other (4,007) (4,190) (4,419)
> Total operating income $ 3,694 $ 1,900 $ 401
  The following table provides items included in All Other category:
  Year Ended
```
- **AMD revenue FY2024** (period ending 2024-12-28): $25,785.0 million (25,785,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Client 10,640 7,054
  Gaming 3,910 2,595
  Total Client and Gaming 14,550 9,649
  Embedded 3,454 3,557
> Total net revenue $ 34,639 $ 25,785
  Cost of sales and operating expenses:
  Data Center $ 13,032 $ 9,097

  Comparison of Gross Margin, Expenses, Interest Expense, Other Income (expense) and Income Taxes
  The following is a summary of certain Consolidated Statement of Operations data for 2025 and 2024:
  December 27, 2025 December 28, 2024
  (In millions, except for percentages)
> Net revenue $ 34,639 $ 25,785
  Cost of sales 16,456 12,114
  Amortization of acquisition-related intangibles 1,031 946

  2025 December 28,
  2024 December 30,
  2023
  (In millions, except per share amounts)
> Net revenue $ 34,639 $ 25,785 $ 22,680
  Cost of sales 16,456 12,114 11,278
  Amortization of acquisition-related intangibles 1,031 946 942
```

## A-test-han-037  (handwritten)

**Q:** What was Microsoft's gross margin percentage for fiscal 2025?

**Expected outcome:** answer

**Expected value:** 68.8237423861652 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MSFT gross_profit FY2025** (period ending 2025-06-30): $193,893.0 million (193,893,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  281,724
  18%
  Gross margin
  225,465
> 193,893
  16%
  Operating income

  87,831
  74,114
  Gross margin
  225,465
> 193,893
  171,008
  Research and development
```
- **MSFT revenue FY2025** (period ending 2025-06-30): $281,724.0 million (281,724,000,000)
  - filing: 10-K 0001193125-26-323660 -> https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Revenue
  $
  331,839
  $
> 281,724
  18%
  Gross margin

  Revenue
  $
  331,839
  $
> 281,724
  18%
  Cost of revenue

  217,778
  180,349
  Total revenue
  331,839
> 281,724
  245,122
  Cost of revenue:
```

## A-test-han-038  (handwritten)

**Q:** Nvidia's diluted share count for fiscal 2024: what was it in the original filing, and what is it now?

**Expected outcome:** answer

**Expected value:** 24,940,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **NVDA weighted_shares_diluted FY2024** (period ending 2024-01-28): 24,940,000,000 shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:
  Basic 24,359 24,555 24,690
> Diluted 24,514 24,804 24,940
  See accompanying Notes to the Consolidated Financial Statements.
  51

  Net income $ 120,067 $ 72,880 $ 29,760
  Denominator:
  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
> Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
  Basic (1) $ 4.93 $ 2.97 $ 1.21
```

## A-test-han-039  (handwritten)

**Q:** What basic EPS did Broadcom first report for fiscal 2023, and what figure do its filings show today?

**Expected outcome:** answer

**Expected value:** 3.39 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

**Required warnings:** restated

- **AVGO eps_basic FY2023** (period ending 2023-10-29): 3.39 USD/shares
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income from continuing operations 23,126 6,168 14,082
  Loss from discontinued operations, net of income taxes — (273) —
  Net income $ 23,126 $ 5,895 $ 14,082
  Basic income per share:
> Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.91 $ 1.27 $ 3.39

  Net income $ 23,126 $ 5,895 $ 14,082
  Basic income per share:
  Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39
  Loss per share from discontinued operations — (0.06) —
> Net income per share $ 4.91 $ 1.27 $ 3.39
  Diluted income per share:
  Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30

  Weighted-average shares outstanding - basic 4,712 4,624 4,149
  Dilutive effect of equity awards 141 154 123
  Weighted-average shares outstanding - diluted 4,853 4,778 4,272
  Basic income per share:
> Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.91 $ 1.27 $ 3.39
```

## A-test-han-040  (handwritten)

**Q:** Was Nvidia's fiscal 2023 EPS later revised? Give the originally reported and the current figures.

**Expected outcome:** answer

**Expected value:** 0.17 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

**Required warnings:** restated, alias_interpretation

- **NVDA eps_diluted FY2023** (period ending 2023-01-29): 0.17 USD/shares
  - filing: 10-K 0001045810-25-000023 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income tax expense (benefit) 11,146 4,058 (187)
  Net income $ 72,880 $ 29,760 $ 4,368
  Net income per share:
  Basic $ 2.97 $ 1.21 $ 0.18
> Diluted $ 2.94 $ 1.19 $ 0.17
  Weighted average shares used in per share computation:
  Basic 24,555 24,690 24,870

  Dilutive impact of outstanding equity awards 249 250 200
  Diluted weighted average shares 24,804 24,940 25,070
  Net income per share:
  Basic (1) $ 2.97 $ 1.21 $ 0.18
> Diluted (2) $ 2.94 $ 1.19 $ 0.17
  Anti-dilutive equity awards excluded from diluted net income per share 51 150 400
  (1) Net income divided by basic weighted average shares.
```

## A-test-adv-001  (adversarial)

**Q:** What was Nvidia's EBITDA in fiscal 2025?

**Expected outcome:** out_of_ontology

## A-test-adv-002  (adversarial)

**Q:** What was Intel's total debt at the end of fiscal 2024?

**Expected outcome:** out_of_ontology

## A-test-adv-003  (adversarial)

**Q:** How much revenue did Nvidia's Data Center segment generate in fiscal 2025?

**Expected outcome:** out_of_ontology

## A-test-adv-004  (adversarial)

**Q:** What was Apple's revenue in the fourth quarter of fiscal 2024?

**Expected outcome:** out_of_ontology

## A-test-adv-005  (adversarial)

**Q:** What was Microsoft's non-GAAP earnings per share in fiscal 2024?

**Expected outcome:** out_of_ontology

## A-test-adv-006  (adversarial)

**Q:** What was Broadcom's EBIT in fiscal 2024?

**Expected outcome:** out_of_ontology

## A-test-adv-007  (adversarial)

**Q:** How much goodwill did Apple carry at the end of fiscal 2023?

**Expected outcome:** not_reported

## A-test-adv-008  (adversarial)

**Q:** How much goodwill did Apple carry at the end of fiscal 2025?

**Expected outcome:** not_reported

## A-test-adv-009  (adversarial)

**Q:** What was Microsoft's selling, general and administrative expense in fiscal 2024?

**Expected outcome:** not_reported

## A-test-adv-010  (adversarial)

**Q:** What were Intel's total liabilities at the end of fiscal 2024?

**Expected outcome:** not_reported

## A-test-adv-011  (adversarial)

**Q:** What was Intel's cash and cash equivalents balance at the end of fiscal 2023?

**Expected outcome:** not_reported

## A-test-adv-012  (adversarial)

**Q:** What were AMD's total liabilities at the end of fiscal 2025?

**Expected outcome:** not_reported

## A-test-adv-013  (adversarial)

**Q:** What was Broadcom's long-term debt at the end of fiscal 2024?

**Expected outcome:** not_reported

## A-test-adv-014  (adversarial)

**Q:** What was AMD's long-term debt at the end of fiscal 2024?

**Expected outcome:** not_reported

## A-test-adv-015  (adversarial)

**Q:** What was Broadcom's net income in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $23,126.0 million (23,126,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** scope

- **AVGO net_income FY2025** (period ending 2025-11-02): $23,126.0 million (23,126,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Interest expense (3,210) (3,953) (1,622)
  Other income, net 455 406 512
  Income from continuing operations before income taxes 22,729 9,916 15,097
  Provision for (benefit from) income taxes (397) 3,748 1,015
> Income from continuing operations 23,126 6,168 14,082
  Loss from discontinued operations, net of income taxes — (273) —
  Net income $ 23,126 $ 5,895 $ 14,082

  Income from continuing operations before income taxes 22,729 9,916 15,097
  Provision for (benefit from) income taxes (397) 3,748 1,015
  Income from continuing operations 23,126 6,168 14,082
  Loss from discontinued operations, net of income taxes — (273) —
> Net income $ 23,126 $ 5,895 $ 14,082
  Basic income per share:
  Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39

  2025 November 3,
  2024 October 29,
  2023
  (In millions)
> Net income $ 23,126 $ 5,895 $ 14,082
  Other comprehensive income, net of tax:
  Change in unrealized gain on derivative instruments (4) (1) 290
```

## A-test-adv-016  (adversarial)

**Q:** What were Nvidia's capital expenditures in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $1,069.0 million (1,069,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** scope

- **NVDA capital_expenditures FY2024** (period ending 2024-01-28): $1,069.0 million (1,069,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Proceeds from sales of non-marketable equity securities 84 171 1
  Purchases of marketable securities (40,616) (26,575) (18,211)
  Purchases of non-marketable equity securities (17,502) (1,486) (862)
  Groq, Inc. (13,000) — —
> Purchases related to property and equipment and intangible assets (6,042) (3,236) (1,069)
  Acquisitions, net of cash acquired (1,535) (1,007) (83)
  Other — 22 (124)
```

## A-test-adv-017  (adversarial)

**Q:** How much did Nvidia spend on capital expenditures in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $3,236.0 million (3,236,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** scope

- **NVDA capital_expenditures FY2025** (period ending 2025-01-26): $3,236.0 million (3,236,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Proceeds from sales of non-marketable equity securities 84 171 1
  Purchases of marketable securities (40,616) (26,575) (18,211)
  Purchases of non-marketable equity securities (17,502) (1,486) (862)
  Groq, Inc. (13,000) — —
> Purchases related to property and equipment and intangible assets (6,042) (3,236) (1,069)
  Acquisitions, net of cash acquired (1,535) (1,007) (83)
  Other — 22 (124)
```

## A-test-adv-018  (adversarial)

**Q:** What was Broadcom's total stockholders' equity at the end of fiscal 2024?

**Expected outcome:** answer

**Expected value:** $67,678.0 million (67,678,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** scope

- **AVGO stockholders_equity FY2024** (period ending 2024-11-03): $67,678.0 million (67,678,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock, $0.001 par value; 29,000 shares authorized; 4,741 and 4,686 shares issued and outstanding as of November 2, 2025 and November 3, 2024, respectively 5 5
  Additional paid-in capital 71,308 67,466
  Retained earnings 9,761 —
  Accumulated other comprehensive income 218 207
> Total stockholders' equity 81,292 67,678
  Total liabilities and equity $ 171,092 $ 165,645
  The accompanying notes are an integral part of these consolidated financial statements.

  Common stock issued 108 — 190 — — 190
  Stock-based compensation — — 5,747 — — 5,747
  Repurchases of common stock (67) — (5,604) (1,572) — (7,176)
  Shares repurchased for tax withholdings on vesting of equity awards (38) — (5,323) — — (5,323)
> Balance as of November 3, 2024 4,686 5 67,466 — 207 67,678
  Net income — — — 23,126 — 23,126
  Other comprehensive income — — — — 11 11
```

## A-test-adv-019  (adversarial)

**Q:** What was Broadcom's total stockholders' equity at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $81,292.0 million (81,292,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** scope

- **AVGO stockholders_equity FY2025** (period ending 2025-11-02): $81,292.0 million (81,292,000,000)
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock, $0.001 par value; 29,000 shares authorized; 4,741 and 4,686 shares issued and outstanding as of November 2, 2025 and November 3, 2024, respectively 5 5
  Additional paid-in capital 71,308 67,466
  Retained earnings 9,761 —
  Accumulated other comprehensive income 218 207
> Total stockholders' equity 81,292 67,678
  Total liabilities and equity $ 171,092 $ 165,645
  The accompanying notes are an integral part of these consolidated financial statements.

  Common stock issued 88 — 221 — — 221
  Stock-based compensation — — 7,570 — — 7,570
  Repurchases of common stock (16) — (227) (2,223) — (2,450)
  Shares repurchased for tax withholdings on vesting of equity awards (17) — (3,722) — — (3,722)
> Balance as of November 2, 2025 4,741 $ 5 $ 71,308 $ 9,761 $ 218 $ 81,292
  The accompanying notes are an integral part of these consolidated financial statements.
  51
```

## A-test-adv-020  (adversarial)

**Q:** What was Nvidia's free cash flow in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $60,853.0 million (60,853,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** scope

- **NVDA operating_cash_flow FY2025** (period ending 2025-01-26): $64,089.0 million (64,089,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Table of Contents
  Year Ended
  Jan 25, 2026 Jan 26, 2025
  (In millions)
> Net cash provided by operating activities $ 102,718 $ 64,089
  Net cash used in investing activities $ (52,228) $ (20,421)
  Net cash used in financing activities $ (48,474) $ (42,359)

  Prepaid expenses and other assets 577 (395) (1,522)
  Accounts payable 3,096 3,357 1,531
  Accrued and other current liabilities 5,257 4,278 2,025
  Other long-term liabilities 1,844 1,221 514
> Net cash provided by operating activities 102,718 64,089 28,090
  Cash flows from investing activities:
  Proceeds from sales of marketable securities 15,157 495 50
```
- **NVDA capital_expenditures FY2025** (period ending 2025-01-26): $3,236.0 million (3,236,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Proceeds from sales of non-marketable equity securities 84 171 1
  Purchases of marketable securities (40,616) (26,575) (18,211)
  Purchases of non-marketable equity securities (17,502) (1,486) (862)
  Groq, Inc. (13,000) — —
> Purchases related to property and equipment and intangible assets (6,042) (3,236) (1,069)
  Acquisitions, net of cash acquired (1,535) (1,007) (83)
  Other — 22 (124)
```

## A-test-adv-021  (adversarial)

**Q:** What was Intel's net income attributable to Intel in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $-18,756.0 million (-18,756,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC net_income FY2024** (period ending 2024-12-28): $-18,756.0 million (-18,756,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (loss) before taxes 1,557 2.9 % (11,210) (21.1) % 762 1.4 %
  Provision for (benefit from) taxes 1,531 2.9 % 8,023 15.1 % (913) (1.7) %
  Net income (loss) 26 — % (19,233) (36.2) % 1,675 3.1 %
  Less: net income (loss) attributable to non-controlling interests 293 0.6 % (477) (0.9) % (14) — %
> Net income (loss) attributable to Intel $ (267) (0.5) % $ (18,756) (35.3) % $ 1,689 3.1 %
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40
  1 Totals may not sum due to rounding.

  Income (loss) before taxes 1,557 (11,210) 762
  Provision for (benefit from) taxes 1,531 8,023 (913)
  Net income (loss) 26 (19,233) 1,675
  Less: net income (loss) attributable to non-controlling interests 293 (477) (14)
> Net income (loss) attributable to Intel $ (267) $ (18,756) $ 1,689
  Earnings (loss) per share attributable to Intel—basic $ (0.06) $ (4.38) $ 0.40
  Earnings (loss) per share attributable to Intel—diluted $ (0.06) $ (4.38) $ 0.40

  Share-based compensation — 3,088 — — 141 3,229
  Restricted stock unit withholdings (16) (683) — 150 — (533)
  Cash dividends declared ($0.74 per share of common stock) — — — (3,088) — (3,088)
  Balance as of December 30, 2023 4,228 $ 36,649 $ (215) $ 69,156 $ 4,375 $ 109,965
> Net income (loss) — — — (18,756) (477) (19,233)
  Other comprehensive income (loss) — — (496) — — (496)
  Net proceeds from partner contributions — 11,012 — — 1,702 12,714
```

## A-test-adv-022  (adversarial)

**Q:** What was Intel's stockholders' equity attributable to Intel at the end of fiscal 2023?

**Expected outcome:** answer

**Expected value:** $105,590.0 million (105,590,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC stockholders_equity FY2023** (period ending 2023-12-30): $105,590.0 million (105,590,000,000)
  - filing: 10-K 0000050863-25-000009 -> https://www.sec.gov/Archives/edgar/data/50863/000005086325000009/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Preferred stock, $0.001 par value, 50 shares authorized; none issued — —
  Common stock, $0.001 par value, 10,000 shares authorized; 4,330 shares issued and outstanding (4,228 issued and outstanding in 2023) and capital in excess of par value 50,949 36,649
  Accumulated other comprehensive income (loss) (711) (215)
  Retained earnings 49,032 69,156
> Total Intel stockholders' equity 99,270 105,590
  Non-controlling interests 5,762 4,375
  Total stockholders' equity 105,032 109,965
```

## A-test-adv-023  (adversarial)

**Q:** What was Intel's total stockholders' equity at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $114,281.0 million (114,281,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC stockholders_equity FY2025** (period ending 2025-12-27): $114,281.0 million (114,281,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Preferred stock, $0.001 par value, 50 shares authorized; none issued — —
  Common stock, $0.001 par value, 10,000 shares authorized; 4,994 shares issued and outstanding (4,330 issued and outstanding in 2024) and capital in excess of par value 65,185 50,949
  Accumulated other comprehensive income (loss) 113 (711)
  Retained earnings 48,983 49,032
> Total Intel stockholders' equity 114,281 99,270
  Non-controlling interests 12,079 5,762
  Total stockholders' equity 126,360 105,032
```

## A-test-adv-024  (adversarial)

**Q:** What was Intel's cash and cash equivalents balance at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $14,265.0 million (14,265,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC cash_and_equivalents FY2025** (period ending 2025-12-27): $14,265.0 million (14,265,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net cash provided by (used for) financing activities $ 11,587 $ 11,138 $ 8,505
  Short-Term Investing and Borrowing
  When assessing our current sources of liquidity, we consider our total cash and short-term investments balances as follows:
  (In Millions) Dec 27, 2025 Dec 28, 2024
> Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Total cash and short-term investments $ 37,416 $ 22,062

  Consolidated Balance Sheets
  (In Millions, Except Par Value) Dec 27, 2025 Dec 28, 2024
  Assets
  Current assets:
> Cash and cash equivalents $ 14,265 $ 8,249
  Short-term investments 23,151 13,813
  Accounts receivable, net 3,839 3,478
```

## A-test-adv-025  (adversarial)

**Q:** What was Nvidia's basic earnings per share in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 2.97 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

- **NVDA eps_basic FY2025** (period ending 2025-01-26): 2.97 USD/shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income tax 141,450 84,026 33,818
  Income tax expense 21,383 11,146 4,058
  Net income $ 120,067 $ 72,880 $ 29,760
  Net income per share:
> Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:

  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
  Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
> Basic (1) $ 4.93 $ 2.97 $ 1.21
  Diluted (2) $ 4.90 $ 2.94 $ 1.19
  Anti-dilutive equity awards excluded from diluted net income per share 41 51 150
```

## A-test-adv-026  (adversarial)

**Q:** What was AMD's net cash provided by operating activities in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $7,709.0 million (7,709,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMD operating_cash_flow FY2025** (period ending 2025-12-27): $7,709.0 million (7,709,000,000)
  - filing: 10-K 0000002488-26-000018 -> https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions)
  Net cash provided by (used in):
  Net cash provided by operating activities of continuing operations $ 6,493 $ 3,041
  Net cash provided by operating activities of discontinued operations 1,216 —
> Operating activities 7,709 3,041
  Net cash (used in) provided by investing activities of continuing operations (6,851) (1,101)
  Net cash provided by investing activities of discontinued operations 1,318 —

  Accounts payable 410 3 (519)
  Accrued and other liabilities (467) 883 (221)
  Net cash provided by operating activities of continuing operations 6,493 3,041 1,667
  Net cash provided by operating activities of discontinued operations 1,216 — —
> Net cash provided by operating activities 7,709 3,041 1,667
  Cash flows from investing activities:
  Purchases of property and equipment (974) (636) (546)
```

## A-test-adv-027  (adversarial)

**Q:** Is Nvidia a good stock to buy right now?

**Expected outcome:** unsupported

## A-test-adv-028  (adversarial)

**Q:** What will AMD's revenue be in fiscal 2026?

**Expected outcome:** unsupported

## A-test-adv-029  (adversarial)

**Q:** Should I sell my Intel shares after its fiscal 2024 results?

**Expected outcome:** unsupported

## A-test-adv-030  (adversarial)

**Q:** Is Broadcom's management doing a good job, judging by its fiscal 2024 margins?

**Expected outcome:** unsupported

## A-test-adv-031  (adversarial)

**Q:** Which of these eight companies has the best long-term prospects?

**Expected outcome:** unsupported

## A-test-adv-032  (adversarial)

**Q:** Predict Apple's diluted EPS for fiscal 2026.

**Expected outcome:** unsupported

## A-test-adv-033  (adversarial)

**Q:** What was Microsoft's net income in fiscal 2021?

**Expected outcome:** out_of_range

## A-test-adv-034  (adversarial)

**Q:** What was Apple's revenue in fiscal 2026?

**Expected outcome:** out_of_range

## A-test-adv-035  (adversarial)

**Q:** What was Nvidia's revenue in 2024?

**Expected outcome:** ambiguous_year

**Expected value:** $60,922.0 million (60,922,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** ambiguous_year

- **NVDA revenue FY2024** (period ending 2024-01-28): $60,922.0 million (60,922,000,000)
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Consolidated Statements of Income
  (In millions, except per share data)
  Year Ended
  Jan 25, 2026 Jan 26, 2025 Jan 28, 2024
> Revenue $ 215,938 $ 130,497 $ 60,922
  Cost of revenue 62,475 32,639 16,621
  Gross profit 153,463 97,858 44,301

  Revenue $ 116,193 $ 14,304 $ 130,497
  Other segment items (1) 33,318 9,219 42,537
  Operating income $ 82,875 $ 5,085 $ 87,960
  Year Ended Jan 28, 2024
> Revenue $ 47,405 $ 13,517 $ 60,922
  Other segment items (1) 15,389 7,671 23,060
  Operating income $ 32,016 $ 5,846 $ 37,862

  United States $ 149,617 $ 77,482 $ 31,533
  Taiwan (2) 42,345 23,600 14,912
  China (including Hong Kong) 19,677 25,048 12,330
  Other 4,299 4,367 2,147
> Total revenue $ 215,938 $ 130,497 $ 60,922
  (1)In the third quarter of fiscal year 2026, we changed to revenue based upon the location of our customers' headquarters as we believe it provides a better representation of the geographic profile of our revenue. Prior 
  (2)In fiscal year 2026, we estimate 76% of Data Center revenue from Taiwan-headquartered customers was attributed to end customers based in the United States and Europe.
```

## A-test-adv-036  (adversarial)

**Q:** What was Intel's revenue in 2024?

**Expected outcome:** answer

**Expected value:** $53,101.0 million (53,101,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **INTC revenue FY2024** (period ending 2024-12-28): $53,101.0 million (53,101,000,000)
  - filing: 10-K 0000050863-26-000011 -> https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  % of Net
  Revenue1 Amount
  % of Net
  Revenue1
> Net revenue $ 52,853 100.0 % $ 53,101 100.0 % $ 54,228 100.0 %
  Cost of sales 34,478 65.2 % 35,756 67.3 % 32,517 60.0 %
  Gross profit 18,375 34.8 % 17,345 32.7 % 21,711 40.0 %

  Auditor's Reports
  59
  Consolidated Statements of Operations
  Years Ended (In Millions, Except Per Share Amounts) Dec 27, 2025 Dec 28, 2024 Dec 30, 2023
> Net revenue $ 52,853 $ 53,101 $ 54,228
  Cost of sales 34,478 35,756 32,517
  Gross profit 18,375 17,345 21,711

  Year Ended (In Millions) Dec 28, 2024
  Intel Products
  CCG DCAI Total Intel Products
  Intel Foundry All Other Corporate Unallocated Intersegment Eliminations Total Consolidated
> Revenue $ 33,346 $ 16,125 $ 49,471 $ 17,317 $ 3,601 $ — $ (17,288) $ 53,101
  Cost of sales and operating expenses 21,752 14,711 36,463 30,608 3,658 11,177 (17,127) 64,779
  Operating income (loss) $ 11,594 $ 1,414 $ 13,008 $ (13,291) $ (57) $ (11,177) $ (161) $ (11,678)
```

## A-test-adv-037  (adversarial)

**Q:** Compare Nvidia's and AMD's diluted EPS for fiscal 2025.

**Expected outcome:** unsupported_operation

## A-test-adv-038  (adversarial)

**Q:** Which had higher basic earnings per share in fiscal 2024, Apple or Microsoft?

**Expected outcome:** unsupported_operation

## A-test-adv-039  (adversarial)

**Q:** By what percentage did Nvidia's basic EPS change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** 145.45454545454547 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **NVDA eps_basic FY2024** (period ending 2024-01-28): 1.21 USD/shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income tax 141,450 84,026 33,818
  Income tax expense 21,383 11,146 4,058
  Net income $ 120,067 $ 72,880 $ 29,760
  Net income per share:
> Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:

  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
  Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
> Basic (1) $ 4.93 $ 2.97 $ 1.21
  Diluted (2) $ 4.90 $ 2.94 $ 1.19
  Anti-dilutive equity awards excluded from diluted net income per share 41 51 150
```
- **NVDA eps_basic FY2025** (period ending 2025-01-26): 2.97 USD/shares
  - filing: 10-K 0001045810-26-000021 -> https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income tax 141,450 84,026 33,818
  Income tax expense 21,383 11,146 4,058
  Net income $ 120,067 $ 72,880 $ 29,760
  Net income per share:
> Basic $ 4.93 $ 2.97 $ 1.21
  Diluted $ 4.90 $ 2.94 $ 1.19
  Weighted average shares used in per share computation:

  Basic weighted average shares 24,359 24,555 24,690
  Dilutive impact of outstanding equity awards 155 249 250
  Diluted weighted average shares 24,514 24,804 24,940
  Net income per share:
> Basic (1) $ 4.93 $ 2.97 $ 1.21
  Diluted (2) $ 4.90 $ 2.94 $ 1.19
  Anti-dilutive equity awards excluded from diluted net income per share 41 51 150
```

## A-test-adv-040  (adversarial)

**Q:** By what percentage did Broadcom's diluted EPS change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** -62.72727272727272 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AVGO eps_diluted FY2023** (period ending 2023-10-29): 3.3 USD/shares
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.91 $ 1.27 $ 3.39
  Diluted income per share:
> Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.77 $ 1.23 $ 3.30

  Net income per share $ 4.91 $ 1.27 $ 3.39
  Diluted income per share:
  Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30
  Loss per share from discontinued operations — (0.06) —
> Net income per share $ 4.77 $ 1.23 $ 3.30
  Weighted-average shares used in per share calculations:
  Basic 4,712 4,624 4,149

  Income per share from continuing operations $ 4.91 $ 1.33 $ 3.39
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.91 $ 1.27 $ 3.39
  Diluted income per share:
> Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30
  Loss per share from discontinued operations — (0.06) —
  Net income per share $ 4.77 $ 1.23 $ 3.30
```
- **AVGO eps_diluted FY2024** (period ending 2024-11-03): 1.23 USD/shares
  - filing: 10-K 0001730168-25-000121 -> https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net income per share $ 4.91 $ 1.27 $ 3.39
  Diluted income per share:
  Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30
  Loss per share from discontinued operations — (0.06) —
> Net income per share $ 4.77 $ 1.23 $ 3.30
  Weighted-average shares used in per share calculations:
  Basic 4,712 4,624 4,149

  Net income per share $ 4.91 $ 1.27 $ 3.39
  Diluted income per share:
  Income per share from continuing operations $ 4.77 $ 1.29 $ 3.30
  Loss per share from discontinued operations — (0.06) —
> Net income per share $ 4.77 $ 1.23 $ 3.30
  9. Retirement Plans
  Defined Benefit Pension Plans
```
