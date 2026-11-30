# Human verification worksheet: data/eval/v0.4/qa_heldout_2611.json

For each item, open the filing link, find the statement line, and record in verdicts.csv whether the expected answer is right. For refusals (not_reported, out_of_range, ...), check that the refusal is the right response. Judge from the filing, not from this worksheet's excerpts alone.

## H-2611-001  (generated)

**Q:** What was Meta Platforms's total stockholders' equity at the end of fiscal 2019?

**Expected outcome:** answer

**Expected value:** $101,054.0 million (101,054,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **META stockholders_equity FY2019** (period ending 2019-12-31): $101,054.0 million (101,054,000,000)
  - filing: 10-K 0001326801-23-000013 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680123000013/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  CONSOLIDATED STATEMENTS OF STOCKHOLDERS' EQUITY
  (In millions)
  Class A and Class B Common Stock Additional Paid-In Capital Accumulated Other Comprehensive Income (Loss) Retained Earnings Total Stockholders' Equity
  Shares Par Value
> Balances at December 31, 2019 2,852 $ — $ 45,851 $ (489) $ 55,692 $ 101,054
  Issuance of common stock 38 — — — — —
  Shares withheld related to net share settlement (14) — (2,369) — (1,195) (3,564)
```

## H-2611-002  (generated)

**Q:** What was Intuitive Surgical's weighted-average basic shares outstanding in fiscal 2019?

**Expected outcome:** answer

**Expected value:** 346,200,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **ISRG weighted_shares_basic FY2019** (period ending 2019-12-31): 346,200,000 shares
  - filing: 10-K 0001035267-22-000014 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526722000014/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net income per share attributable to Intuitive Surgical, Inc.:
  Basic $ 4.79 $ 3.02 $ 3.98
  Diluted $ 4.66 $ 2.94 $ 3.85
  Shares used in computing net income per share attributable to Intuitive Surgical, Inc.:
> Basic 356.1 351.1 346.2
  Diluted 365.8 361.0 358.4
  Total comprehensive income attributable to Intuitive Surgical, Inc. $ 1,655.5 $ 1,073.1 $ 1,405.0

  2021 2020 2019
  Numerator:
  Net income attributable to Intuitive Surgical, Inc. $ 1,704.6 $ 1,060.6 $ 1,379.3
  Denominator:
> Weighted-average shares outstanding used in basic calculation 356.1 351.1 346.2
  Add: dilutive effect of potential common shares 9.7 9.9 12.2
  Weighted-average shares outstanding used in diluted calculation 365.8 361.0 358.4
```

## H-2611-003  (generated)

**Q:** What was 3M's stock-based compensation expense in fiscal 2023?

**Expected outcome:** answer

**Expected value:** $274.0 million (274,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MMM share_based_compensation FY2023** (period ending 2023-12-31): $274.0 million (274,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Adjustments to reconcile net income including noncontrolling interest to net cash provided by operating activities
  Depreciation and amortization 1,308 1,363 1,987
  Company pension and postretirement contributions (145) (154) (152)
  Company pension and postretirement expense 272 1,035 145
> Stock-based compensation expense 225 289 274
  Loss (gain) on business divestitures 162 — (36)
  Deferred income taxes 418 321 (3,855)
```

## H-2611-004  (generated)

**Q:** What was Lowe's's net income attributable to the company in fiscal 2022?

**Expected outcome:** answer

**Expected value:** $8,442.0 million (8,442,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW net_income FY2022** (period ending 2022-01-28): $8,442.0 million (8,442,000,000)
  - filing: 10-K 0000060667-24-000033 -> https://www.sec.gov/Archives/edgar/data/60667/000006066724000033/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  The following table highlights our annual financial results:
  (in millions, except per share data) 2023
  20221 2021
  Net sales $ 86,377 $ 97,059 $ 96,250
> Net earnings 7,726 6,437 8,442
  Diluted earnings per share $ 13.20 $ 10.17 $ 12.04
  Adjusted diluted earnings per share2 13.09 13.81

  Table of Contents
  (In millions, except percentage data) 2023 2022 2021
  Calculation of Return on Invested Capital
  Numerator
> Net earnings $ 7,726 $ 6,437 $ 8,442
  Plus:
  Interest expense – net 1,382 1,123 885

  Operating income 11,557 13.38 10,159 10.47 12,093 12.56
  Interest – net 1,382 1.60 1,123 1.16 885 0.92
  Pre-tax earnings 10,175 11.78 9,036 9.31 11,208 11.64
  Income tax provision 2,449 2.83 2,599 2.68 2,766 2.87
> Net earnings $ 7,726 8.95 % $ 6,437 6.63 % $ 8,442 8.77 %
  Basic earnings per common share $ 13.23 $ 10.20 $ 12.07
  Diluted earnings per common share $ 13.20 $ 10.17 $ 12.04
```

## H-2611-005  (generated)

**Q:** What was Johnson & Johnson's basic earnings per share in fiscal 2020?

**Expected outcome:** answer

**Expected value:** 5.72 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

- **JNJ eps_basic FY2020** (period ending 2019-12-29): 5.72 USD/shares
  - filing: 10-K 0000200406-22-000022 -> https://www.sec.gov/Archives/edgar/data/200406/000020040622000022/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings before provision for taxes on income 22,776 16,497 17,328
  Provision for taxes on income (Note 8) 1,898 1,783 2,209
  Net earnings $ 20,878 14,714 15,119
  Net earnings per share (Notes 1 and 15)
> Basic $ 7.93 5.59 5.72
  Diluted $ 7.81 5.51 5.63
  Average shares outstanding (Notes 1 and 15)

  Net currency transaction gains and losses included in Other (income) expense were losses of $236 million, $209 million and $267 million in fiscal years 2021, 2020 and 2019, respectively.
  15.Earnings Per Share
  The following is a reconciliation of basic net earnings per share to diluted net earnings per share for the fiscal years ended January 2, 2022, January 3, 2021 and December 29, 2019:
  (In Millions Except Per Share Amounts) 2021 2020 2019
> Basic net earnings per share $ 7.93 5.59 5.72
  Average shares outstanding — basic 2,632.1 2,632.8 2,645.1
  Potential shares exercisable under stock option plans 138.0 118.3 136.3
```

## H-2611-006  (generated)

**Q:** What was American Tower's total liabilities at the end of fiscal 2021?

**Expected outcome:** answer

**Expected value:** $60,818.3 million (60,818,300,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMT total_liabilities FY2021** (period ending 2021-12-31): $60,818.3 million (60,818,300,000)
  - filing: 10-K 0001053507-23-000023 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350723000023/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  OPERATING LEASE LIABILITY 7,591.9 8,041.8
  ASSET RETIREMENT OBLIGATIONS 2,047.4 2,003.0
  DEFERRED TAX LIABILITY 1,492.0 1,830.9
  OTHER NON-CURRENT LIABILITIES 1,186.8 1,189.8
> Total liabilities 54,786.0 60,818.3
  COMMITMENTS AND CONTINGENCIES
  EQUITY (shares in thousands):
```

## H-2611-007  (generated)

**Q:** What was UnitedHealth Group's net cash from operating activities in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $24,204.0 million (24,204,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH operating_cash_flow FY2024** (period ending 2024-12-31): $24,204.0 million (24,204,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Summary of our Major Sources and Uses of Cash and Cash Equivalents
  For the Years Ended December 31, Change
  (in millions) 2025 2024 2023 2025 vs. 2024
  Sources of cash:
> Cash provided by operating activities $ 19,697 $ 24,204 $ 29,068 $ (4,507)
  Issuances of long-term debt and short-term borrowings, net of repayments 726 14,660 4,280 (13,934)
  Proceeds from common share issuances 827 1,846 1,353 (1,019)

  Other assets (4,606) (4,140) (2,444)
  Medical costs payable 5,824 2,503 3,482
  Accounts payable and other liabilities 1,665 2,463 3,516
  Unearned revenues 163 (197) 203
> Cash flows from operating activities 19,697 24,204 29,068
  Investing activities
  Purchases of investments (17,373) (27,308) (18,314)
```

## H-2611-008  (generated)

**Q:** What was FedEx's total stockholders' equity at the end of fiscal 2021?

**Expected outcome:** answer

**Expected value:** $24,168.0 million (24,168,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **FDX stockholders_equity FY2021** (period ending 2021-05-31): $24,168.0 million (24,168,000,000)
  - filing: 10-K 0000950170-24-083577 -> https://www.sec.gov/Archives/edgar/data/1048911/000095017024083577/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $
  (8,430
  )
  $
> 24,168
  Net income
  —
```

## H-2611-009  (generated)

**Q:** What was ExxonMobil's weighted-average basic shares outstanding in fiscal 2020?

**Expected outcome:** answer

**Expected value:** 4,271,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **XOM weighted_shares_basic FY2020** (period ending 2020-12-31): 4,271,000,000 shares
  - filing: 10-K 0000034088-23-000020 -> https://www.sec.gov/Archives/edgar/data/34088/000003408823000020/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Debt to capital (percent) 16.9 21.4 29.2
  Net debt to capital (percent) (1) 5.4 18.9 27.8
  ExxonMobil share of equity at year-end 195,049 168,577 157,150
  ExxonMobil share of equity per common share (dollars) 47.78 39.77 37.12
> Weighted average number of common shares outstanding (millions) 4,205 4,275 4,271
  Number of regular employees at year-end (thousands) (2) 62.3 63.0 72.0
  (1) Debt net of cash.

  NOTES TO CONSOLIDATED FINANCIAL STATEMENTS
  12. Earnings Per Share
  Earnings per common share 2022 2021 2020
  Net income (loss) attributable to ExxonMobil (millions of dollars) 55,740 23,040 (22,440)
> Weighted-average number of common shares outstanding (millions of shares) 4,205 4,275 4,271
  Earnings (loss) per common share (dollars) (1) 13.26 5.39 (5.25)
  Dividends paid per common share (dollars) 3.55 3.49 3.48
```

## H-2611-010  (generated)

**Q:** What was Intuitive Surgical's diluted earnings per share in fiscal 2020?

**Expected outcome:** answer

**Expected value:** 2.94 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

- **ISRG eps_diluted FY2020** (period ending 2020-12-31): 2.94 USD/shares
  - filing: 10-K 0001035267-23-000019 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526723000019/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Less: net income attributable to noncontrolling interest in joint venture 22.1 23.5 6.2
  Net income attributable to Intuitive Surgical, Inc. $ 1,322.3 $ 1,704.6 $ 1,060.6
  Net income per share attributable to Intuitive Surgical, Inc.:
  Basic $ 3.72 $ 4.79 $ 3.02
> Diluted $ 3.65 $ 4.66 $ 2.94
  Shares used in computing net income per share attributable to Intuitive Surgical, Inc.:
  Basic 355.7 356.1 351.1

  Add: dilutive effect of potential common shares 6.3 9.7 9.9
  Weighted-average shares outstanding used in diluted calculation 362.0 365.8 361.0
  Net income per share attributable to Intuitive Surgical, Inc.:
  Basic $ 3.72 $ 4.79 $ 3.02
> Diluted $ 3.65 $ 4.66 $ 2.94
  Share-based compensation awards of approximately 3.4 million, 0.8 million, and 1.9 million shares for the years ended December 31, 2022, 2021, and 2020, respectively, were outstanding but were not included in the computa
  NOTE 13. EMPLOYEE BENEFIT PLANS
```

## H-2611-011  (generated)

**Q:** What was Intuitive Surgical's revenue in fiscal 2020?

**Expected outcome:** answer

**Expected value:** $4,358.4 million (4,358,400,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **ISRG revenue FY2020** (period ending 2020-12-31): $4,358.4 million (4,358,400,000)
  - filing: 10-K 0001035267-23-000019 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526723000019/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2022 % of total Revenue 2021 % of total Revenue 2020 % of total Revenue
  Revenue:
  Product $ 5,198.0 84 % $ 4,793.9 84 % $ 3,634.6 83 %
  Service 1,024.2 16 % 916.2 16 % 723.8 17 %
> Total revenue 6,222.2 100 % 5,710.1 100 % 4,358.4 100 %
  Cost of revenue:
  Product 1,700.3 28 % 1,464.1 26 % 1,230.3 28 %

  Instruments and accessories $ 3,517.9 $ 3,100.5 $ 2,455.7
  Systems 1,680.1 1,693.4 1,178.9
  Total product revenue 5,198.0 4,793.9 3,634.6
  Services 1,024.2 916.2 723.8
> Total revenue $ 6,222.2 $ 5,710.1 $ 4,358.4
  U.S. $ 4,157.6 $ 3,853.2 $ 2,962.7
  OUS 2,064.6 1,856.9 1,395.7

  Services 1,024.2 916.2 723.8
  Total revenue $ 6,222.2 $ 5,710.1 $ 4,358.4
  U.S. $ 4,157.6 $ 3,853.2 $ 2,962.7
  OUS 2,064.6 1,856.9 1,395.7
> Total revenue $ 6,222.2 $ 5,710.1 $ 4,358.4
  % of Revenue — U.S. 67% 67% 68%
  % of Revenue — OUS 33% 33% 32%
```

## H-2611-012  (generated)

**Q:** What was Lowe's's total assets at the end of fiscal 2021?

**Expected outcome:** answer

**Expected value:** $46,735.0 million (46,735,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW total_assets FY2021** (period ending 2021-01-29): $46,735.0 million (46,735,000,000)
  - filing: 10-K 0000060667-22-000038 -> https://www.sec.gov/Archives/edgar/data/60667/000006066722000038/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating lease right-of-use assets 4,108 3,832
  Long-term investments 199 200
  Deferred income taxes – net 164 340
  Other assets 1,038 882
> Total assets $ 44,640 $ 46,735
  Liabilities and shareholders' (deficit)/equity
  Current liabilities:

  Capital in excess of par value — 90
  (Accumulated deficit)/retained earnings (5,115) 1,117
  Accumulated other comprehensive loss (36) (136)
  Total shareholders' (deficit)/equity (4,816) 1,437
> Total liabilities and shareholders' (deficit)/equity $ 44,640 $ 46,735
  See accompanying notes to consolidated financial statements.
  39
```

## H-2611-013  (generated)

**Q:** What was AT&T's revenue in fiscal 2024?

**Expected outcome:** answer

**Expected value:** $122,336.0 million (122,336,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **T revenue FY2024** (period ending 2024-12-31): $122,336.0 million (122,336,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating Revenues
  Communications $ 120,896 $ 117,652 $ 118,038 2.8 % (0.3) %
  Latin America 4,379 4,232 3,932 3.5 7.6
  Corporate 373 452 458 (17.5) (1.3)
> AT&T Operating Revenues $ 125,648 $ 122,336 $ 122,428 2.7 % (0.1) %
  Operating Income (Loss)
  Communications $ 27,927 $ 27,095 $ 27,801 3.1 % (2.5) %

  2023
  Operating revenues
  Service $ 101,158 $ 100,135 $ 99,649 1.0 % 0.5 %
  Equipment 24,490 22,201 22,779 10.3 (2.5)
> Total Operating Revenues 125,648 122,336 122,428 2.7 (0.1)
  Operating expenses
  Operations and support 79,762 77,632 78,997 2.7 (1.7)

  2025 2024 2023
  Operating Revenues
  Service $ 101,158 $ 100,135 $ 99,649
  Equipment 24,490 22,201 22,779
> Total operating revenues 125,648 122,336 122,428
  Operating Expenses
  Cost of revenues
```

## H-2611-014  (generated)

**Q:** What was AT&T's goodwill at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $63,425.0 million (63,425,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **T goodwill FY2025** (period ending 2025-12-31): $63,425.0 million (63,425,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We obtained an understanding, evaluated the design and tested the operating effectiveness of certain controls over management's review of the determination of the discount rates used in the defined benefit pension and po
  To test the determination of the discount rates used in the calculation of the defined benefit pension and postretirement benefit obligations, we performed audit procedures that focused on evaluating, with the assistance
  Evaluation of goodwill for impairment
  Description of the Matter
> At December 31, 2025, the Company's goodwill balance was $63,425 million. As discussed in Note 1 to the consolidated financial statements, reporting unit goodwill is tested at least annually for impairment. Estimating fa
  Auditing management's annual goodwill impairment test for the Consumer Wireline reporting unit was complex because the estimation of fair value involves subjective management assumptions, such as the projected long-term 
  How We Addressed the

  Inventories 2,420 2,270
  Prepaid and other current assets 19,235 15,962
  Total current assets 48,732 31,168
  Property, Plant and Equipment – Net 131,559 128,871
> Goodwill – Net 63,425 63,432
  Licenses – Net 128,148 127,035
  Other Intangible Assets – Net 5,254 5,255

  Dec. 31
  Communications
  Goodwill $ 91,840 $ (7) $ 91,833 $ 91,840 $ — $ 91,840
  Accumulated Impairments (28,408) — (28,408) (23,986) (4,422) (28,408)
> Total $ 63,432 $ (7) $ 63,425 $ 67,854 $ (4,422) $ 63,432
  We review amortizing intangible assets for impairment whenever events or circumstances indicate that the carrying amount may not be recoverable over the remaining life of the asset or asset group.
  In 2025, we performed a qualitative impairment assessment, which indicated it was more likely than not that the fair value of our FCC wireless licenses exceeded the book value and did not result in an impairment. In 2024
```

## H-2611-015  (generated)

**Q:** What was Palo Alto Networks's research and development expense in fiscal 2025?

**Expected outcome:** answer

**Expected value:** $1,984.0 million (1,984,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **PANW research_and_development FY2025** (period ending 2025-07-31): $1,984.0 million (1,984,000,000)
  - filing: 10-K 0001327567-26-000023 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756726000023/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Subscription and support 2,835 24.7 % 2,038 22.1 % 1,711 21.4 %
  Total cost of revenue(1) 3,403 29.6 % 2,451 26.6 % 2,059 25.7 %
  Total gross profit 8,077 70.4 % 6,770 73.4 % 5,968 74.3 %
  Operating expenses:
> Research and development 2,552 22.2 % 1,984 21.5 % 1,810 22.5 %
  Sales and marketing 3,931 34.3 % 3,100 33.6 % 2,794 34.8 %
  General and administrative 899 7.8 % 443 4.8 % 680 8.5 %

  Year Ended July 31, Year Ended July 31,
  2026 2025 Change 2025 2024 Change
  Amount Amount Amount % Amount Amount Amount %
  (dollars in millions)
> Research and development $ 2,552 $ 1,984 $ 568 29 % $ 1,984 $ 1,810 $ 174 10 %
  Research and development expense increased for fiscal 2026 compared to fiscal 2025 primarily due to increased personnel costs, which increased by $429 million for fiscal 2026 compared to fiscal 2025, largely due to headc
  SALES AND MARKETING

  Subscription and support 2,835 2,038 1,711
  Total cost of revenue 3,403 2,451 2,059
  Total gross profit 8,077 6,770 5,968
  Operating expenses:
> Research and development 2,552 1,984 1,810
  Sales and marketing 3,931 3,100 2,794
  General and administrative 899 443 680
```

## H-2611-016  (generated)

**Q:** What was Mondelēz International's stock-based compensation expense in fiscal 2023?

**Expected outcome:** answer

**Expected value:** $146.0 million (146,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MDLZ share_based_compensation FY2023** (period ending 2023-12-31): $146.0 million (146,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  CASH PROVIDED BY/(USED IN) OPERATING ACTIVITIES
  Net earnings $ 2,466 $ 4,623 $ 4,968
  Adjustments to reconcile net earnings to operating cash flows:
  Depreciation and amortization 1,358 1,302 1,215
> Stock-based compensation expense 114 147 146
  Deferred income tax provision/(benefit) 16 257 (37)
  Asset impairments and accelerated depreciation 85 267 128

  For the Years Ended December 31,
  2025 2024 2023
  (in millions)
  Depreciation expense (2):
> Latin America $ 146 $ 151 $ 152
  AMEA 171 162 155
  Europe 315 275 241
```

## H-2611-017  (generated)

**Q:** What was Johnson & Johnson's research and development expense in fiscal 2022?

**Expected outcome:** answer

**Expected value:** 0 USD  (tolerance {"kind": "relative", "rel": 0.005})

- **JNJ research_and_development FY2022** (period ending 2022-01-02): 0 USD
  - filing: 10-K 0000200406-24-000013 -> https://www.sec.gov/Archives/edgar/data/200406/000020040624000013/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  PREZISTA/ PREZCOBIX/REZOLSTA/SYMTUZA 1,854 1,943 (4.6) (4.9) 0.3
  Other Infectious Diseases 297 318 (6.7) (3.6) (3.1)
  Total Neuroscience 7,140 6,893 3.6 5.4 (1.8)
  CONCERTA/methylphenidate 783 644 21.6 24.9 (3.3)
> INVEGA SUSTENNA/XEPLION/INVEGA TRINZA/TREVICTA 4,115 4,140 (0.6) 0.0 (0.6)
  SPRAVATO 689 374 84.1 84.0 0.1
  Other Neuroscience(2) 1,553 1,734 (10.4) (5.9) (4.5)

  Total Pulmonary Hypertension 3,815 3,417 11.6 12.9 (1.3)
  OPSUMIT 1,973 1,783 10.6 11.6 (1.0)
  UPTRAVI 1,582 1,322 19.7 20.4 (0.7)
  Other Pulmonary Hypertension 260 313 (16.7) (12.0) (4.7)
> Total Cardiovascular / Metabolism / Other 3,671 3,887 (5.5) (5.5) 0.0
  XARELTO 2,365 2,473 (4.4) (4.4) —
  Other(3) 1,306 1,414 (7.6) (7.4) (0.2)

  Other assets — — 49 33 92 12 3,295 2,506 3,436 2,551
  Investments at fair value $7,776 8,872 15,729 13,954 135 68 9,967 8,602 33,607 31,496
  (1) The activity for the Level 3 assets is not significant for all years presented.
  The Company's Other Benefit Plans are unfunded except for U.S. commingled funds (Level 2) of $86 million and $78 million at December 31, 2023 and December 31, 2022, respectively.
> The fair value of Johnson & Johnson Common Stock directly held in plan assets was $14 million (0.0% of total plan assets) at December 31, 2023 and $21 million (0.1% of total plan assets) at December 31, 2022.
  11. Savings plan
  The Company has voluntary 401(k) savings plans designed to enhance the existing retirement programs covering eligible employees. The Company matches a percentage of each employee's contributions consistent with the provi
```

## H-2611-018  (generated)

**Q:** What was Eli Lilly's net cash from operating activities in fiscal 2022?

**Expected outcome:** answer

**Expected value:** $7,585.7 million (7,585,700,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LLY operating_cash_flow FY2022** (period ending 2022-12-31): $7,585.7 million (7,585,700,000)
  - filing: 10-K 0000059478-25-000067 -> https://www.sec.gov/Archives/edgar/data/59478/000005947825000067/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Receivables—(increase) decrease (2,155.2) (2,451.0) (299.6)
  Inventories—(increase) decrease (2,507.4) (1,425.0) (599.7)
  Prepaid expenses and other assets—(increase) decrease (3,331.2) (3,453.4) (793.5)
  Accounts payable and other liabilities—increase (decrease) 2,608.8 4,274.4 1,692.0
> Net Cash Provided by Operating Activities 8,817.9 4,240.1 7,585.7
  Cash Flows from Investing Activities
  Purchases of property and equipment (5,057.8) (3,447.6) (1,854.3)
```

## H-2611-019  (generated)

**Q:** What was Intuitive Surgical's goodwill at the end of fiscal 2024?

**Expected outcome:** answer

**Expected value:** $347.5 million (347,500,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **ISRG goodwill FY2024** (period ending 2024-12-31): $347.5 million (347,500,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Property, plant, and equipment, net 5,342.4 4,646.6
  Long-term investments 3,099.2 4,819.1
  Deferred tax assets 1,018.6 1,045.1
  Intangible and other assets, net 848.7 773.9
> Goodwill 370.3 347.5
  Total assets $ 20,458.7 $ 18,743.2
  LIABILITIES AND STOCKHOLDERS' EQUITY

  Amount
  Balance as of December 31, 2023 $ 348.7
  Acquisition activity —
  Translation and other (1.2)
> Balance as of December 31, 2024 347.5
  Acquisition activity 22.3
  Translation and other 0.5
```

## H-2611-020  (generated)

**Q:** What was Lowe's's long-term debt at the end of fiscal 2025?

**Expected outcome:** answer

**Expected value:** $35,319.0 million (35,319,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW long_term_debt FY2025** (period ending 2025-01-31): $35,319.0 million (35,319,000,000)
  - filing: 10-K 0000060667-25-000049 -> https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/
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
  Fiscal 2027 2,368
  Fiscal 2028 2,255
  Fiscal 2029 1,811
  Thereafter 24,035
> Total $ 35,319
  54
  Table of Contents
```

## H-2611-021  (generated)

**Q:** What was UnitedHealth Group's inventory at the end of fiscal 2021?

**Expected outcome:** answer

**Expected value:** $2,900.0 million (2,900,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH inventory FY2021** (period ending 2021-12-31): $2,900.0 million (2,900,000,000)
  - filing: 10-K 0000731766-23-000008 -> https://www.sec.gov/Archives/edgar/data/731766/000073176623000008/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing

## H-2611-022  (generated)

**Q:** What was Mondelēz International's basic earnings per share in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 1.89 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

- **MDLZ eps_basic FY2025** (period ending 2025-12-31): 1.89 USD/shares
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Discussion and Analysis of Historical Results
  Summary of Results
  Net Revenues – Net revenues were approximately $38.5 billion in 2025 and $36.4 billion in 2024, an increase of 5.8% in 2025. Net revenues increased in 2025, driven by higher net pricing, incremental net revenue from our 
  Organic Net Revenue – Organic Net Revenue, a non-GAAP financial measure, increased 4.3% to $37.9 billion in 2025 due to higher net pricing, partially offset by unfavorable volume/mix. Organic Net Revenue is reported on a
> Diluted EPS – Diluted EPS attributable to Mondelēz International decreased 44.7% to $1.89 in 2025. Diluted EPS decreased in 2025 driven by an unfavorable year-over-year change in mark-to-market impacts from commodity and
  Adjusted EPS – Adjusted EPS, a non-GAAP financial measure, decreased 12.8% to $2.92 in 2025. On a constant currency basis, Adjusted EPS decreased 14.6% to $2.86 in 2025. Refer to Non-GAAP Financial Measures for the defin
  41

  Operating income 3,548 6,345 (2,797) (44.1) %
  Net earnings attributable to
  Mondelēz International 2,451 4,611 (2,160) (46.8) %
  Diluted earnings per share attributable to
> Mondelēz International 1.89 3.42 (1.53) (44.7) %
  Net Revenues – Net revenues increased $2,096 million (5.8%) to $38,537 million in 2025, and Organic Net Revenue increased $1,571 million (4.3%) to $37,946 million (1). Emerging markets net revenues increased 8.5% and eme
  Emerging

  Operating income margin decreased from 17.4% in 2024 to 9.2% in 2025. The decrease in operating income margin was driven primarily by an unfavorable year-over-year change in mark-to-market impacts from commodity and fore
  Income Taxes - Our 2025 effective tax rate was 25.9%, as compared to 23.5% in 2024. The increase was due to the net unfavorable impacts of our jurisdictional mix of pretax income, foreign provisions under U.S. tax laws a
  44
  Table of Contents
> Net Earnings and Earnings per Share Attributable to Mondelēz International – Net earnings attributable to Mondelēz International of $2,451 million decreased by $2,160 million (46.8%) in 2025. Diluted EPS attributable to 
  For the Years Ended December 31,
  2025 2024 $ Change % Change
```

## H-2611-023  (generated)

**Q:** What was Intuitive Surgical's total stockholders' equity at the end of fiscal 2019?

**Expected outcome:** answer

**Expected value:** $8,263.8 million (8,263,800,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **ISRG stockholders_equity FY2019** (period ending 2019-12-31): $8,263.8 million (8,263,800,000)
  - filing: 10-K 0001035267-21-000028 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526721000028/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock, 300.0 shares authorized, $0.001 par value, 117.7 shares and 116.0 shares issued and outstanding as of December 31, 2020, and 2019, respectively 0.1 0.1
  Additional paid-in capital 6,445.2 5,756.8
  Retained earnings 3,261.3 2,494.5
  Accumulated other comprehensive income 24.9 12.4
> Total Intuitive Surgical, Inc. stockholders' equity 9,731.5 8,263.8
  Noncontrolling interest in joint venture 27.6 20.9
  Total stockholders' equity 9,759.1 8,284.7

  Net income attributable to Intuitive Surgical, Inc. 1,379.3 1,379.3 1,379.3
  Other comprehensive income (loss) 25.7 25.7 (0.3) 25.4
  Capital contribution from noncontrolling interest — 10.0 10.0
  Net loss attributable to noncontrolling interest in joint venture — 2.5 2.5
> Balances at December 31, 2019 116.0 $ 0.1 $ 5,756.8 $ 2,494.5 $ 12.4 $ 8,263.8 $ 20.9 $ 8,284.7
  Adoption of new accounting standard
  (2) (0.1) (0.1) (0.1)
```

## H-2611-024  (generated)

**Q:** What was FedEx's total stockholders' equity at the end of fiscal 2022?

**Expected outcome:** answer

**Expected value:** $24,939.0 million (24,939,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **FDX stockholders_equity FY2022** (period ending 2022-05-31): $24,939.0 million (24,939,000,000)
  - filing: 10-K 0001048911-25-000011 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891125000011/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other
  Comprehensive
  Loss Treasury
  Stock Total
> Balance at May 31, 2022 $ 32 $ 3,712 $ 32,782 $ (1,103) $ (10,484) $ 24,939
  Net income — — 3,972 — — 3,972
  Other comprehensive loss, net of tax of $27 — — — (224) — (224)
```

## H-2611-025  (generated)

**Q:** What was Danaher's total stockholders' equity at the end of fiscal 2022?

**Expected outcome:** answer

**Expected value:** $50,082.0 million (50,082,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **DHR stockholders_equity FY2022** (period ending 2022-12-31): $50,082.0 million (50,082,000,000)
  - filing: 10-K 0000313616-24-000052 -> https://www.sec.gov/Archives/edgar/data/313616/000031361624000052/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock - $0.01 par value, 2.0 billion shares authorized; 880.5 million issued and 739.2 million outstanding as of December 31, 2023; 869.3 million issued and 728.3 million outstanding as of December 31, 2022 9 9
  Additional paid-in capital 14,151 12,072
  Retained earnings 41,074 39,205
  Accumulated other comprehensive income (loss) (1,748) (2,872)
> Total Danaher stockholders' equity 53,486 50,082
  Noncontrolling interests 4 8
  Total stockholders' equity 53,490 50,090
```

## H-2611-026  (generated)

**Q:** What was Palo Alto Networks's weighted-average basic shares outstanding in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 638,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **PANW weighted_shares_basic FY2024** (period ending 2024-07-31): 638,000,000 shares
  - filing: 10-K 0001327567-26-000023 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756726000023/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Provision for (benefit from) income taxes 229 462 (1,590)
  Net income $ 307 $ 1,134 $ 2,578
  Net income per share, basic $ 0.41 $ 1.71 $ 4.04
  Net income per share, diluted $ 0.40 $ 1.60 $ 3.64
> Weighted-average shares used to compute net income per share, basic 749 663 638
  Weighted-average shares used to compute net income per share, diluted 764 709 708
  See notes to consolidated financial statements.

  The following table presents the computation of basic and diluted net income per share of common stock (in millions, except per share data):
  Year Ended July 31,
  2026 2025 2024
  Net income $ 307 $ 1,134 $ 2,578
> Weighted-average shares used to compute net income per share, basic 749 663 638
  Weighted-average effect of potentially dilutive securities:
  Convertible senior notes — 7 21
```

## H-2611-027  (generated)

**Q:** What was Lowe's's capital expenditures in fiscal 2019?

**Expected outcome:** answer

**Expected value:** $1,174.0 million (1,174,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW capital_expenditures FY2019** (period ending 2019-02-01): $1,174.0 million (1,174,000,000)
  - filing: 10-K 0000060667-21-000026 -> https://www.sec.gov/Archives/edgar/data/60667/000006066721000026/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net cash provided by operating activities 11,049 4,296 6,193
  Cash flows from investing activities:
  Purchases of investments (3,094) (743) (1,373)
  Proceeds from sale/maturity of investments 2,926 695 1,393
> Capital expenditures (1,791) (1,484) (1,174)
  Proceeds from sale of property and other long-term assets 90 163 76
  Other – net (25) — (2)
```

## H-2611-028  (generated)

**Q:** What was Mondelēz International's diluted earnings per share in fiscal 2023?

**Expected outcome:** answer

**Expected value:** 3.62 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

- **MDLZ eps_diluted FY2023** (period ending 2023-12-31): 3.62 USD/shares
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  less: Noncontrolling interest earnings (15) (12) (9)
  Net earnings attributable to Mondelēz International $ 2,451 $ 4,611 $ 4,959
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 1.89 $ 3.44 $ 3.64
> Diluted earnings per share attributable to Mondelēz International $ 1.89 $ 3.42 $ 3.62
  See accompanying notes to the consolidated financial statements.
  60

  Weighted-average shares for diluted EPS 1,298 1,347 1,370
  Basic earnings per share attributable to
  Mondelēz International $ 1.89 $ 3.44 $ 3.64
  Diluted earnings per share attributable to
> Mondelēz International $ 1.89 $ 3.42 $ 3.62
  We exclude antidilutive Mondelēz International share-based payment awards from our calculation of weighted-average shares for diluted EPS, which were 4.1 million for the year ended December 31, 2025, 3.4 million for the 
  Note 18. Segment Reporting
```

## H-2611-029  (generated)

**Q:** What was 3M's research and development expense in fiscal 2020?

**Expected outcome:** answer

**Expected value:** $1,100.0 million (1,100,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MMM research_and_development FY2020** (period ending 2020-12-31): $1,100.0 million (1,100,000,000)
  - filing: 10-K 0000066740-23-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674023000014/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Future Maturities of Long-term Debt
  Maturities of long-term debt in the table below reflect the impact of put provisions associated with certain debt instruments and are net of the unamortized debt issue costs such that total maturities equal the carrying 
  2023 2024 2025 2026 2027
  After 2027 Total
> $ 1,938 $ 1,100 $ 1,865 $ 1,438 $ 845 $ 8,753 $ 15,939
  As a result of put provisions associated with certain debt instruments, long-term debt payments due in 2023 include floating rate notes totaling $149 million (classified as current portion of long-term debt).
  Credit Facilities
```

## H-2611-030  (generated)

**Q:** What was UnitedHealth Group's weighted-average basic shares outstanding in fiscal 2019?

**Expected outcome:** answer

**Expected value:** 951,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH weighted_shares_basic FY2019** (period ending 2019-12-31): 951,000,000 shares
  - filing: 10-K 0000731766-22-000008 -> https://www.sec.gov/Archives/edgar/data/731766/000073176622000008/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net earnings attributable to UnitedHealth Group common shareholders $ 17,285 $ 15,403 $ 13,839
  Earnings per share attributable to UnitedHealth Group common shareholders:
  Basic $ 18.33 $ 16.23 $ 14.55
  Diluted $ 18.08 $ 16.03 $ 14.33
> Basic weighted-average number of common shares outstanding 943 949 951
  Dilutive effect of common share equivalents 13 12 15
  Diluted weighted-average number of common shares outstanding 956 961 966
```

## H-2611-031  (generated)

**Q:** What was Lowe's's stock-based compensation expense in fiscal 2023?

**Expected outcome:** answer

**Expected value:** $223.0 million (223,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW share_based_compensation FY2023** (period ending 2023-02-03): $223.0 million (223,000,000)
  - filing: 10-K 0000060667-25-000049 -> https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Noncash lease expense 520 499 530
  Deferred income taxes 9 6 (239)
  Asset impairment and loss on property - net 5 83 2,118
  (Gain)/loss on sale of business (177) (79) 421
> Share-based payment expense 221 210 223
  Changes in operating assets and liabilities:
  Merchandise inventory – net (514) 1,637 (2,594)

  Transactions related to restricted stock units for the fiscal year ended January 31, 2025, are summarized as follows:
  (in thousands, except per share data) Shares Weighted-Average Grant-Date Fair Value Per Share
  Nonvested as of February 2, 2024 476 $ 188.84
  Granted 257 236.96
> Vested (223) 188.25
  Canceled or forfeited (58) 211.92
  Nonvested as of January 31, 2025 452 $ 213.52
```

## H-2611-032  (generated)

**Q:** What was American Tower's weighted-average basic shares outstanding in fiscal 2021?

**Expected outcome:** answer

**Expected value:** 451,498,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **AMT weighted_shares_basic FY2021** (period ending 2021-12-31): 451,498,000 shares
  - filing: 10-K 0001053507-24-000011 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350724000011/
  - Metric: Weighted-average basic shares outstanding (income statement, for the fiscal year)
  - Also called: basic shares, weighted average shares, basic weighted average shares
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Not the same as: WeightedAverageNumberOfDilutedSharesOutstanding (diluted)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  NET INCOME PER COMMON SHARE AMOUNTS:
  Basic net income attributable to American Tower Corporation common stockholders $ 3.18 $ 3.83 $ 5.69
  Diluted net income attributable to American Tower Corporation common stockholders $ 3.18 $ 3.82 $ 5.66
  WEIGHTED AVERAGE COMMON SHARES OUTSTANDING (in thousands):
> BASIC 466,063 461,519 451,498
  DILUTED 467,162 462,750 453,294
  See accompanying notes to consolidated financial statements.

  17. EARNINGS PER COMMON SHARE
  The following table sets forth basic and diluted net income per common share computational data for the years ended December 31, (shares in thousands, except per share data):
  2023 2022 2021
  Net income attributable to American Tower Corporation common stockholders $ 1,483.3 $ 1,765.8 $ 2,567.7
> Basic weighted average common shares outstanding 466,063 461,519 451,498
  Dilutive securities 1,099 1,231 1,796
  Diluted weighted average common shares outstanding 467,162 462,750 453,294

  Additions during period:
  Acquisitions (1) 105.2 288.1 5,017.6
  Discretionary capital projects (2) 860.2 398.0 391.2
  Discretionary ground lease purchases (3) 126.0 502.0 242.7
> Redevelopment capital expenditures (4) 451.5 335.9 203.6
  Capital improvements (5) 192.7 155.4 92.5
  Start-up capital expenditures (6) 136.7 227.0 184.6
```

## H-2611-033  (generated)

**Q:** What was Lowe's's weighted-average diluted shares outstanding in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 584,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW weighted_shares_diluted FY2024** (period ending 2024-02-02): 584,000,000 shares
  - filing: 10-K 0000060667-26-000029 -> https://www.sec.gov/Archives/edgar/data/60667/000006066726000029/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Less: Net earnings allocable to participating securities (18) (17) (20)
  Net earnings allocable to common shares, diluted $ 6,636 $ 6,940 $ 7,706
  Weighted-average common shares outstanding 559 567 582
  Dilutive effect of non-participating share-based awards 1 1 2
> Weighted-average common shares, as adjusted 560 568 584
  Diluted earnings per common share $ 11.85 $ 12.23 $ 13.20
  Anti-dilutive securities excluded from diluted weighted-average common shares 0.2 0.1 0.5
```

## H-2611-034  (generated)

**Q:** What was Lowe's's cash and cash equivalents at the end of fiscal 2022?

**Expected outcome:** answer

**Expected value:** $1,133.0 million (1,133,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW cash_and_equivalents FY2022** (period ending 2022-01-28): $1,133.0 million (1,133,000,000)
  - filing: 10-K 0000060667-23-000034 -> https://www.sec.gov/Archives/edgar/data/60667/000006066723000034/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except par value)
  February 3, 2023 January 28, 2022
  Assets
  Current assets:
> Cash and cash equivalents $ 1,348 $ 1,133
  Short-term investments 384 271
  Merchandise inventory – net 18,532 17,605

  Other – net (5) (6) (38)
  Net cash used in financing activities (7,049) (12,016) (5,191)
  Effect of exchange rate changes on cash (16) (8) 10
  Net increase/(decrease) in cash and cash equivalents 215 (3,557) 3,974
> Cash and cash equivalents, beginning of year 1,133 4,690 716
  Cash and cash equivalents, end of year $ 1,348 $ 1,133 $ 4,690 See accompanying notes to consolidated financial statements.
  41

  Net cash used in financing activities (7,049) (12,016) (5,191)
  Effect of exchange rate changes on cash (16) (8) 10
  Net increase/(decrease) in cash and cash equivalents 215 (3,557) 3,974
  Cash and cash equivalents, beginning of year 1,133 4,690 716
> Cash and cash equivalents, end of year $ 1,348 $ 1,133 $ 4,690 See accompanying notes to consolidated financial statements.
  41
  Table of Contents
```

## H-2611-035  (generated)

**Q:** What was Meta Platforms's operating income in fiscal 2023?

**Expected outcome:** answer

**Expected value:** $46,751.0 million (46,751,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **META operating_income FY2023** (period ending 2023-12-31): $46,751.0 million (46,751,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
  Total costs and expenses 117,690 95,121 88,151
> Income from operations 83,276 69,380 46,751
  Interest and other income, net 2,656 1,283 677
  Income before provision for income taxes 85,932 70,663 47,428

  2025 2024 2023 2025 vs 2024 % change 2024 vs 2023 % change
  (in millions, except percentages)
  Family of Apps $ 102,469 $ 87,109 $ 62,871 18 % 39 %
  Reality Labs (19,193) (17,729) (16,120) (8) % (10) %
> Total income from operations $ 83,276 $ 69,380 $ 46,751 20 % 48 %
  Family of Apps
  FoA income from operations in 2025 increased $15.36 billion, or 18%, compared to 2024. The increase in FoA income from operations was driven by higher advertising revenue which was partially offset by an increase in cost

  Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
  Total costs and expenses 117,690 95,121 88,151
> Income from operations 83,276 69,380 46,751
  Interest and other income, net 2,656 1,283 677
  Income before provision for income taxes 85,932 70,663 47,428
```

## H-2611-036  (generated)

**Q:** What was Johnson & Johnson's diluted earnings per share in fiscal 2021?

**Expected outcome:** answer

**Expected value:** 5.51 USD/shares  (tolerance {"kind": "absolute", "abs": 0.01})

- **JNJ eps_diluted FY2021** (period ending 2021-01-03): 5.51 USD/shares
  - filing: 10-K 0000200406-23-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040623000016/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Provision for taxes on income (Note 8) 3,784 1,898 1,783
  Net earnings $ 17,941 20,878 14,714
  Net earnings per share (Notes 1 and 15)
  Basic $ 6.83 7.93 5.59
> Diluted $ 6.73 7.81 5.51
  Average shares outstanding (Notes 1 and 15)
  Basic 2,625.2 2,632.1 2,632.8

  Average shares outstanding — basic 2,625.2 2,632.1 2,632.8
  Potential shares exercisable under stock option plans 140.1 138.0 118.3
  Less: shares repurchased under treasury stock method (101.4) (96.1) (80.4)
  Adjusted average shares outstanding — diluted 2,663.9 2,674.0 2,670.7
> Diluted net earnings per share $ 6.73 7.81 5.51
  The diluted net earnings per share calculation for the fiscal years 2022 and 2021 included all shares related to stock options, as the exercise price of these options was less than the average market value of the Company
  The diluted net earnings per share calculation for fiscal year 2020 excluded 18 million shares related to stock options, as the exercise price of these options was greater than the average market value of the Company's s
```

## H-2611-037  (generated)

**Q:** What was Johnson & Johnson's stock-based compensation expense in fiscal 2022?

**Expected outcome:** answer

**Expected value:** $1,135.0 million (1,135,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **JNJ share_based_compensation FY2022** (period ending 2022-01-02): $1,135.0 million (1,135,000,000)
  - filing: 10-K 0000200406-24-000013 -> https://www.sec.gov/Archives/edgar/data/200406/000020040624000013/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash flows from operating activities
  Net earnings $35,153 17,941 20,878
  Adjustments to reconcile net earnings to cash flows from operating activities:
  Depreciation and amortization of property and intangibles 7,486 6,970 7,390
> Stock based compensation 1,162 1,138 1,135
  Asset write-downs 1,295 1,216 989
  Charge for purchase of in-process research and development assets 483 — —
```

## H-2611-038  (generated)

**Q:** What was Mondelēz International's weighted-average diluted shares outstanding in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 1,298,000,000 shares  (tolerance {"kind": "relative", "rel": 0.005})

- **MDLZ weighted_shares_diluted FY2025** (period ending 2025-12-31): 1,298,000,000 shares
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Weighted-average diluted shares outstanding (income statement, for the fiscal year)
  - Also called: diluted shares, diluted share count, diluted weighted average shares
  - Not the same as: WeightedAverageNumberOfSharesOutstandingBasic (basic)
  - Not the same as: CommonStockSharesOutstanding (shares at a date)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  less: Noncontrolling interest earnings (15) (12) (9)
  Net earnings attributable to Mondelēz International $ 2,451 $ 4,611 $ 4,959
  Weighted-average shares for basic EPS 1,294 1,341 1,363
  plus: Dilutive effect of outstanding stock awards 4 6 7
> Weighted-average shares for diluted EPS 1,298 1,347 1,370
  Basic earnings per share attributable to
  Mondelēz International $ 1.89 $ 3.44 $ 3.64
```

## H-2611-039  (generated)

**Q:** What was Lowe's's inventory at the end of fiscal 2021?

**Expected outcome:** answer

**Expected value:** $16,193.0 million (16,193,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW inventory FY2021** (period ending 2021-01-29): $16,193.0 million (16,193,000,000)
  - filing: 10-K 0000060667-22-000038 -> https://www.sec.gov/Archives/edgar/data/60667/000006066722000038/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Assets
  Current assets:
  Cash and cash equivalents $ 1,133 $ 4,690
  Short-term investments 271 506
> Merchandise inventory – net 17,605 16,193
  Other current assets 1,051 937
  Total current assets 20,060 22,326
```

## H-2611-040  (generated)

**Q:** What was Johnson & Johnson's inventory at the end of fiscal 2020?

**Expected outcome:** answer

**Expected value:** $9,020.0 million (9,020,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **JNJ inventory FY2020** (period ending 2019-12-29): $9,020.0 million (9,020,000,000)
  - filing: 10-K 0000200406-21-000008 -> https://www.sec.gov/Archives/edgar/data/200406/000020040621000008/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Current assets
  Cash and cash equivalents (Notes 1 and 2) $ 13,985 17,305
  Marketable securities (Notes 1 and 2) 11,200 1,982
  Accounts receivable trade, less allowances for doubtful accounts $293 (2019, $226) 13,576 14,481
> Inventories (Notes 1 and 3) 9,344 9,020
  Prepaid expenses and other receivables 3,132 2,392
  Assets held for sale (Note 18) — 94

  (Dollars in Millions) 2020 2019
  Raw materials and supplies $ 1,410 1,117
  Goods in process 2,040 1,832
  Finished goods 5,894 6,071
> Total inventories (1) $ 9,344 9,020
  (1) See Note 18 to the Consolidated Financial Statements for details on assets held for sale and the related divestitures for the fiscal year ended December 29, 2019. There were no assets held for sale at January 3, 2021
  4.Property, Plant and Equipment
```

## H-2611-041  (generated)

**Q:** Which was larger in fiscal 2020, Meta Platforms's or ExxonMobil's total liabilities, and by how much?

**Expected outcome:** answer

- **META total_liabilities FY2020** (period ending 2020-12-31): $31,026.0 million (31,026,000,000)
  - filing: 10-K 0001326801-22-000018 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680122000018/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Deferred revenue and deposits 561 382
  Total current liabilities 21,135 14,981
  Operating lease liabilities, non-current 12,746 9,631
  Other liabilities 7,227 6,414
> Total liabilities 41,108 31,026
  Commitments and contingencies
  Stockholders' equity:
```
- **XOM total_liabilities FY2020** (period ending 2020-12-31): $168,620.0 million (168,620,000,000)
  - filing: 10-K 0000034088-22-000011 -> https://www.sec.gov/Archives/edgar/data/34088/000003408822000011/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Postretirement benefits reserves 17 18,430 22,415
  Deferred income tax liabilities 19 20,165 18,165
  Long-term obligations to equity companies 2,857 3,253
  Other long-term obligations 21,717 21,242
> Total liabilities 163,240 168,620
  Commitments and contingencies 16
  Equity
```

## H-2611-042  (generated)

**Q:** Which was larger in fiscal 2021, Johnson & Johnson's or Mondelēz International's net income attributable to the company, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **JNJ net_income FY2021** (period ending 2021-01-03): $14,714.0 million (14,714,000,000)
  - filing: 10-K 0000200406-23-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040623000016/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (Dollars in Millions) Amount % of Sales* Amount % of Sales*
  Consumer Health $ 493 3.3 % $ 459 3.1 %
  Pharmaceutical 11,622 22.1 11,878 23.0
  MedTech 2,488 9.1 2,377 8.8
> Total research and development expense $ 14,603 15.4 % $ 14,714 15.7 %
  Percent increase/(decrease) over the prior year (0.8) % 21.0 %
  *As a percent to segment sales

  Sales to customers $ 94,943 93,775 82,584
  Cost of products sold 31,089 29,855 28,427
  Gross profit 63,854 63,920 54,157
  Selling, marketing and administrative expenses 24,765 24,659 22,084
> Research and development expense 14,603 14,714 12,159
  In-process research and development (Note 5) 783 900 181
  Interest income (490) (53) (111)

  Other (income) expense, net 1,871 489 2,899
  Restructuring (Note 20) 321 252 247
  Earnings before provision for taxes on income 21,725 22,776 16,497
  Provision for taxes on income (Note 8) 3,784 1,898 1,783
> Net earnings $ 17,941 20,878 14,714
  Net earnings per share (Notes 1 and 15)
  Basic $ 6.83 7.93 5.59
```
- **MDLZ net_income FY2021** (period ending 2021-12-31): $4,300.0 million (4,300,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
  Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %
  Net earnings attributable to
> Mondelēz International 2,717 4,300 (1,583) (36.8) %
  Diluted earnings per share attributable to
  Mondelēz International 1.96 3.04 (1.08) (35.5) %

  Gain/(loss) on equity method investment transactions 465 (22) 742
  Equity method investment net earnings 160 385 393
  Net earnings 4,968 2,726 4,314
  less: Noncontrolling interest earnings (9) (9) (14)
> Net earnings attributable to Mondelēz International $ 4,959 $ 2,717 $ 4,300
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 3.64 $ 1.97 $ 3.06

  Interest Total
  Equity
  Balances at January 1, 2021 $ — $ 32,070 $ 28,402 $ (10,690) $ (22,204) $ 76 $ 27,654
  Comprehensive earnings/(losses):
> Net earnings — — 4,300 — — 14 4,314
  Other comprehensive earnings/
  (losses), net of income taxes — — — 66 — (16) 50
```

## H-2611-043  (generated)

**Q:** Which was larger in fiscal 2020, ConocoPhillips's or Palo Alto Networks's cash and cash equivalents, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **COP cash_and_equivalents FY2020** (period ending 2020-12-31): $2,991.0 million (2,991,000,000)
  - filing: 10-K 0001562762-22-000031 -> https://www.sec.gov/Archives/edgar/data/1163165/000156276222000031/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  4,802
  11,104
  Cash and cash equivalents
  5,028
> 2,991
  5,088
  Short-term investments

  Assets
  Cash and cash equivalents
  $
  5,028
> 2,991
  Short-term investments
  446
```
- **PANW cash_and_equivalents FY2020** (period ending 2020-07-31): $2,958.0 million (2,958,000,000)
  - filing: 10-K 0001327567-22-000028 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756722000028/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing

## H-2611-044  (generated)

**Q:** Which was larger in fiscal 2023, ConocoPhillips's or Meta Platforms's net income attributable to the company, and by how much?

**Expected outcome:** answer

- **COP net_income FY2023** (period ending 2023-12-31): $10,957.0 million (10,957,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe, Middle East and North Africa 1,224 1,189 1,189
  Asia Pacific 1,167 1,724 1,961
  Segments Total 9,126 10,126 11,791
  Corporate and Other (1,138) (881) (834)
> Net income (loss) $ 7,988 9,245 10,957
  For further discussion of segment results, see the following pages.
  ConocoPhillips 2025 10-K

  Other expenses 20 181 2
  Total costs and expenses 48,892 43,281 42,286
  Income (loss) before income taxes 12,656 13,672 16,288
  Income tax provision (benefit) 4,668 4,427 5,331
> Net income (loss) $ 7,988 9,245 10,957
  Net income (loss) per share of common stock (dollars)
  Basic $ 6.36 7.82 9.08

  Consolidated Statement of Comprehensive Income
  ConocoPhillips
  Years Ended December 31 Millions of Dollars
  2025 2024 2023
> Net income (loss) $ 7,988 9,245 10,957
  Other comprehensive income (loss), net of tax:
  Defined benefit plans 55 3 55
```
- **META net_income FY2023** (period ending 2023-12-31): $39,098.0 million (39,098,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income from operations 83,276 69,380 46,751
  Interest and other income, net 2,656 1,283 677
  Income before provision for income taxes 85,932 70,663 47,428
  Provision for income taxes 25,474 8,303 8,330
> Net income $ 60,458 $ 62,360 $ 39,098
  The following table sets forth our consolidated statements of income data (as a percentage of revenue)(1):
  Year Ended December 31,

  Income from operations 83,276 69,380 46,751
  Interest and other income, net 2,656 1,283 677
  Income before provision for income taxes 85,932 70,663 47,428
  Provision for income taxes 25,474 8,303 8,330
> Net income $ 60,458 $ 62,360 $ 39,098
  Earnings per share:
  Basic $ 23.98 $ 24.61 $ 15.19

  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (In millions)
  Year Ended December 31,
  2025 2024 2023
> Net income $ 60,458 $ 62,360 $ 39,098
  Other comprehensive income (loss):
  Change in foreign currency translation adjustment, net of tax 2,693 (1,413) 618
```

## H-2611-045  (generated)

**Q:** Which was larger in fiscal 2020, Danaher's or Palo Alto Networks's goodwill, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **DHR goodwill FY2020** (period ending 2020-12-31): $35,420.0 million (35,420,000,000)
  - filing: 10-K 0000313616-23-000087 -> https://www.sec.gov/Archives/edgar/data/313616/000031361623000087/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  As a result of the Company's change to its reportable segments in the fourth quarter of 2022 (refer to Note 6 for additional information), the Company also changed its reporting units for goodwill aggregation and impairm
  88
  The following is a rollforward of the Company's goodwill by segment ($ in millions):
  Biotechnology Life Sciences Diagnostics Environmental & Applied Solutions Total
> Balance, January 1, 2021 $ — $ 25,812 $ 7,082 $ 2,526 $ 35,420
  Attributable to 2021 acquisitions — 7,077 110 48 7,235
  Attributable to 2021 divestitures — — — (12) (12)
```
- **PANW goodwill FY2020** (period ending 2020-07-31): $1,812.9 million (1,812,900,000)
  - filing: 10-K 0001327567-21-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756721000029/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Property and equipment, net 318.4 348.1
  Operating lease right-of-use assets 262.9 258.7
  Long-term investments 888.3 554.4
  Long-term deferred contract costs 494.6 422.3
> Goodwill 2,710.1 1,812.9
  Intangible assets, net 498.6 358.2
  Other assets 421.4 181.6

  8. Goodwill and Intangible Assets
  Goodwill
  The following table presents details of our goodwill during the year ended July 31, 2021 (in millions):
  Amount
> Balance as of July 31, 2020 $ 1,812.9
  Goodwill acquired 899.1
  Measurement period adjustment (1.9)
```

## H-2611-046  (generated)

**Q:** Which was larger in fiscal 2022, Intuitive Surgical's or Lowe's's total assets, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **ISRG total_assets FY2022** (period ending 2022-12-31): $12,974.0 million (12,974,000,000)
  - filing: 10-K 0001035267-24-000021 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526724000021/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing
- **LOW total_assets FY2022** (period ending 2022-01-28): $44,640.0 million (44,640,000,000)
  - filing: 10-K 0000060667-23-000034 -> https://www.sec.gov/Archives/edgar/data/60667/000006066723000034/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating lease right-of-use assets 3,518 4,108
  Long-term investments 121 199
  Deferred income taxes – net 250 164
  Other assets 810 1,038
> Total assets $ 43,708 $ 44,640
  Liabilities and shareholders' deficit
  Current liabilities:

  Common stock – $0.50 par value: Authorized – 5.6 billion shares; Issued and outstanding – 601 million and 670 million, respectively 301 335
  Accumulated deficit (14,862) (5,115)
  Accumulated other comprehensive income/(loss) 307 (36)
  Total shareholders' deficit (14,254) (4,816)
> Total liabilities and shareholders' deficit $ 43,708 $ 44,640
  See accompanying notes to consolidated financial statements.
  39
```

## H-2611-047  (generated)

**Q:** Which was larger in fiscal 2020, Johnson & Johnson's or Meta Platforms's net income attributable to the company, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **JNJ net_income FY2020** (period ending 2019-12-29): $15,119.0 million (15,119,000,000)
  - filing: 10-K 0000200406-22-000022 -> https://www.sec.gov/Archives/edgar/data/200406/000020040622000022/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other (income) expense, net 489 2,899 2,525
  Restructuring (Note 20) 252 247 266
  Earnings before provision for taxes on income 22,776 16,497 17,328
  Provision for taxes on income (Note 8) 1,898 1,783 2,209
> Net earnings $ 20,878 14,714 15,119
  Net earnings per share (Notes 1 and 15)
  Basic $ 7.93 5.59 5.72

  JOHNSON & JOHNSON AND SUBSIDIARIES
  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (Dollars in Millions) (Note 1)
  2021 2020 2019
> Net earnings $ 20,878 14,714 15,119
  Other comprehensive income (loss), net of tax
  Foreign currency translation (1,079) (233) 164

  Issued Amount Treasury
  Stock
  Amount
  Balance, December 30, 2018 $ 59,752 106,216 (15,222) 3,120 (34,362)
> Net earnings 15,119 15,119
  Cash dividends paid ($3.75 per share) (9,917) (9,917)
  Employee compensation and stock option plans 1,933 (758) 2,691
```
- **META net_income FY2020** (period ending 2020-12-31): $29,146.0 million (29,146,000,000)
  - filing: 10-K 0001326801-23-000013 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680123000013/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income from operations 28,944 46,753 32,671
  Interest and other income (expense), net (125) 531 509
  Income before provision for income taxes 28,819 47,284 33,180
  Provision for income taxes 5,619 7,914 4,034
> Net income $ 23,200 $ 39,370 $ 29,146
  The following table sets forth our consolidated statements of income data (as a percentage of revenue)(1):
  Year Ended December 31,

  Income from operations 28,944 46,753 32,671
  Interest and other income (expense), net (125) 531 509
  Income before provision for income taxes 28,819 47,284 33,180
  Provision for income taxes 5,619 7,914 4,034
> Net income $ 23,200 $ 39,370 $ 29,146
  Earnings per share attributable to Class A and Class B common stockholders:
  Basic $ 8.63 $ 13.99 $ 10.22

  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (In millions)
  Year Ended December 31,
  2022 2021 2020
> Net income $ 23,200 $ 39,370 $ 29,146
  Other comprehensive income (loss):
  Change in foreign currency translation adjustment, net of tax (1,184) (1,116) 1,056
```

## H-2611-048  (generated)

**Q:** Which was larger in fiscal 2023, Danaher's or Meta Platforms's net cash from operating activities, and by how much?

**Expected outcome:** answer

- **DHR operating_cash_flow FY2023** (period ending 2023-12-31): $7,164.0 million (7,164,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Change in prepaid expenses and other assets (55) 274 419
  Change in accrued expenses and other liabilities 41 (486) (43)
  Total operating cash provided by continuing operations 6,416 6,688 6,490
  Total operating cash provided by discontinued operations — — 674
> Net cash provided by operating activities 6,416 6,688 7,164
  Cash flows from investing activities:
  Cash paid for acquisitions — (558) (5,610)
```
- **META operating_cash_flow FY2023** (period ending 2023-12-31): $71,113.0 million (71,113,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Our principal sources of liquidity are our cash, cash equivalents, marketable securities, and cash generated from operations. Cash, cash equivalents, and marketable securities are comprised of cash on deposit with banks,
  The following table presents our cash flows (in millions):
  Year Ended December 31,
  2025 2024 2023
> Net cash provided by operating activities $ 115,800 $ 91,328 $ 71,113
  Net cash used in investing activities $ (102,003) $ (47,150) $ (24,495)
  Net cash used in financing activities $ (20,370) $ (40,781) $ (19,500)

  Management compensates for the inherent limitations associated with using the FCF measure through disclosure of such limitations, presentation of our financial statements in accordance with GAAP, and reconciliation of FC
  The following is a reconciliation of FCF to the most comparable GAAP measure, net cash provided by operating activities (in millions):
  Year Ended December 31,
  2025 2024 2023
> Net cash provided by operating activities $ 115,800 $ 91,328 $ 71,113
  Purchases of property and equipment (69,691) (37,256) (27,045)
  Principal payments on finance leases (2,524) (1,969) (1,058)

  Other assets (481) (270) (80)
  Accounts payable (14) 373 51
  Accrued expenses and other current liabilities 1,077 323 5,081
  Other liabilities 437 2,805 624
> Net cash provided by operating activities 115,800 91,328 71,113
  Cash flows from investing activities
  Purchases of property and equipment (69,691) (37,256) (27,045)
```

## H-2611-049  (generated)

**Q:** Which was larger in fiscal 2023, Lowe's's or Palo Alto Networks's goodwill, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **LOW goodwill FY2023** (period ending 2023-02-03): $311.0 million (311,000,000)
  - filing: 10-K 0000060667-23-000034 -> https://www.sec.gov/Archives/edgar/data/60667/000006066723000034/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  A reporting unit is an operating segment or a business unit one level below that operating segment, for which discrete financial information is prepared and regularly reviewed by segment management. During fiscal 2022, g
  The changes in the carrying amount of goodwill for 2022, 2021, and 2020 were as follows:
  Years Ended
  (In millions) February 3, 2023 January 28, 2022 January 29, 2021
> Goodwill, balance at beginning of year $ 311 $ 311 $ 303
  Acquisitions — — 8
  Goodwill, balance at end of year $ 311 $ 311 $ 311

  Years Ended
  (In millions) February 3, 2023 January 28, 2022 January 29, 2021
  Goodwill, balance at beginning of year $ 311 $ 311 $ 303
  Acquisitions — — 8
> Goodwill, balance at end of year $ 311 $ 311 $ 311
  Gross carrying amounts and cumulative goodwill impairment losses are as follows:
  February 3, 2023 January 28, 2022

  Goodwill, balance at end of year $ 311 $ 311 $ 311
  Gross carrying amounts and cumulative goodwill impairment losses are as follows:
  February 3, 2023 January 28, 2022
  (In millions) Gross Carrying Amount Cumulative Impairment Gross Carrying Amount Cumulative Impairment
> Goodwill1 $ 311 $ — $ 1,310 $ (999)
  1 The reduction in the gross carrying amount and cumulative impairment of goodwill is as a result of the sale of the Canadian retail business in fiscal 2022.
  Other Intangible Assets - Intangible assets with indefinite lives are evaluated for impairment on the first day of the fourth quarter or whenever events or changes in circumstances indicate that it is more likely than no
```
- **PANW goodwill FY2023** (period ending 2023-07-31): $2,926.8 million (2,926,800,000)
  - filing: 10-K 0001327567-24-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756724000029/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating lease right-of-use assets 385.9 263.3
  Long-term investments 4,173.2 3,047.9
  Long-term financing receivables, net 1,182.1 653.3
  Long-term deferred contract costs 562.0 547.1
> Goodwill 3,350.1 2,926.8
  Intangible assets, net 374.9 315.4
  Deferred tax assets 2,399.0 23.1

  8. Goodwill and Intangible Assets
  Goodwill
  The following table presents details of our goodwill during the year ended July 31, 2024 (in millions):
  Amount
> Balance as of July 31, 2023 $ 2,926.8
  Goodwill acquired 423.3
  Balance as of July 31, 2024 $ 3,350.1
```

## H-2611-050  (generated)

**Q:** Which was larger in fiscal 2025, Eli Lilly's or UnitedHealth Group's revenue, and by how much?

**Expected outcome:** answer

- **LLY revenue FY2025** (period ending 2025-12-31): $65,179.0 million (65,179,000,000)
  - filing: 10-K 0000059478-26-000013 -> https://www.sec.gov/Archives/edgar/data/59478/000005947826000013/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Financial Results
  The following table summarizes certain financial information:
  Year Ended December 31, Percent Change
  2025 2024
> Revenue $ 65,179 $ 45,043 45
  Net income 20,640 10,590 95
  Earnings per share - diluted 22.95 11.71 96

  Year Ended December 31,
  2025 2024 Percent Change
  U.S. $ 43,481 $ 30,375 43
  Outside U.S. 21,698 14,668 48
> Revenue $ 65,179 $ 45,043 45
  The following are components of the change in revenue compared with the prior year:
  2025 vs. 2024

  Mounjaro $ 13,651 $ 9,315 $ 22,965 $ 11,540 99
  Zepbound(1) 13,484 58 13,542 4,926 175
  Verzenio 3,464 2,259 5,723 5,307 8
  Other products 12,882 10,066 22,949 23,270 (1)
> Revenue $ 43,481 $ 21,698 $ 65,179 $ 45,043 45
  (1) Tirzepatide is marketed for obesity under the brand name Zepbound in Canada, Japan, and the U.S.
  Revenue of Mounjaro increased 53 percent in the U.S., driven by strong demand, partially offset by lower realized prices. Revenue outside of the U.S. was $9.3 billion in 2025 compared to $2.6 billion in 2024, primarily d
```
- **UNH revenue FY2025** (period ending 2025-12-31): $447,567.0 million (447,567,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```

## H-2611-051  (generated)

**Q:** Which was larger in fiscal 2021, ConocoPhillips's or Meta Platforms's total assets, and by how much?

**Expected outcome:** answer

- **COP total_assets FY2021** (period ending 2021-12-31): $90,661.0 million (90,661,000,000)
  - filing: 10-K 0001163165-24-000010 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316524000010/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Europe, Middle East and North Africa 8,396 8,263 9,125
  Asia Pacific 8,903 9,511 9,840
  Other International — — 1
  Corporate and Other 9,759 11,008 7,745
> Consolidated total assets $ 95,924 93,829 90,661
  Capital Expenditures and Investments
  Alaska $ 1,705 1,091 982
```
- **META total_assets FY2021** (period ending 2021-12-31): $165,987.0 million (165,987,000,000)
  - filing: 10-K 0001326801-23-000013 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680123000013/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating lease right-of-use assets 12,673 12,155
  Intangible assets, net 897 634
  Goodwill 20,306 19,197
  Other assets 6,583 2,751
> Total assets $ 185,727 $ 165,987
  Liabilities and stockholders' equity
  Current liabilities:

  Additional paid-in capital 64,444 55,811
  Accumulated other comprehensive loss (3,530) (693)
  Retained earnings 64,799 69,761
  Total stockholders' equity 125,713 124,879
> Total liabilities and stockholders' equity $ 185,727 $ 165,987
  See Accompanying Notes to Consolidated Financial Statements.
  85
```

## H-2611-052  (generated)

**Q:** Which was larger in fiscal 2020, Danaher's or Eli Lilly's inventory, and by how much?

**Expected outcome:** answer

- **DHR inventory FY2020** (period ending 2020-12-31): $2,292.0 million (2,292,000,000)
  - filing: 10-K 0000313616-22-000061 -> https://www.sec.gov/Archives/edgar/data/313616/000031361622000061/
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
  Cash and equivalents $ 2,586 $ 6,035
  Trade accounts receivable, less allowance for doubtful accounts of $124 as of December 31, 2021 and $132 as of December 31, 2020 4,631 4,045
> Inventories 2,767 2,292
  Prepaid expenses and other current assets 1,664 1,430
  Total current assets 11,648 13,802

  2021 2020
  Finished goods $ 1,343 $ 1,232
  Work in process 473 369
  Raw materials 951 691
> Total $ 2,767 $ 2,292
  Prepaid Expenses and Other Current Assets—Prepaid expenses and other current assets primarily result from advance payments to vendors for good and services and are capitalized until the related goods are received or serv
  Property, Plant and Equipment—Property, plant and equipment are carried at cost. The provision for depreciation has been computed principally by the straight-line method based on the estimated useful lives of the depreci
```
- **LLY inventory FY2020** (period ending 2020-12-31): $3,980.3 million (3,980,300,000)
  - filing: 10-K 0000059478-22-000068 -> https://www.sec.gov/Archives/edgar/data/59478/000005947822000068/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash and cash equivalents (Note 7) $ 3,818.5 $ 3,657.1
  Short-term investments (Note 7) 90.1 24.2
  Accounts receivable, net of allowances of $22.5 (2021) and $25.9 (2020) 6,672.8 5,875.3
  Other receivables 1,454.4 1,053.7
> Inventories (Note 6) 3,886.0 3,980.3
  Prepaid expenses and other 2,530.6 2,871.5
  Total current assets 18,452.4 17,462.1

  Work in process 2,372.7 2,535.4
  Raw materials and supplies 717.2 651.2
  Total (approximates replacement cost) 3,851.8 3,945.5
  Increase to LIFO cost 34.2 34.8
> Inventories $ 3,886.0 $ 3,980.3
  Inventories valued under the LIFO method comprised $1.36 billion and $1.21 billion of total inventories at December 31, 2021 and 2020, respectively.
  We recognized a net inventory impairment charge related to our COVID-19 antibodies of $339.7 million during the year ended December 31, 2021 in cost of sales in our consolidated statements of operations. As part of our r
```

## H-2611-053  (generated)

**Q:** Which was larger in fiscal 2024, Meta Platforms's or ExxonMobil's research and development expense, and by how much?

**Expected outcome:** answer

- **META research_and_development FY2024** (period ending 2024-12-31): $43,873.0 million (43,873,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408

  Research and development
  Year Ended December 31,
  2025 2024 2023 2025 vs 2024 % change 2024 vs 2023 % change
  (in millions, except percentages)
> Research and development $ 57,372 $ 43,873 $ 38,483 31 % 14 %
  Percentage of revenue 29 % 27 % 29 %
  Research and development expenses in 2025 increased $13.50 billion, or 31%, compared to 2024. The increase was mostly due to higher employee compensation and infrastructure costs related to research and development, incl

  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
```
- **XOM research_and_development FY2024** (period ending 2024-12-31): $1,000.0 million (1,000,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Average
  Rate (1) Dec 31, 2025 Dec 31, 2024
  Exxon Mobil Corporation (2)(3)
  3.043% notes due 2026 — 2,500
> 2.275% notes due 2026 — 1,000
  3.294% notes due 2027 1,000 1,000
  2.440% notes due 2029 1,250 1,250

  Rate (1) Dec 31, 2025 Dec 31, 2024
  Exxon Mobil Corporation (2)(3)
  3.043% notes due 2026 — 2,500
  2.275% notes due 2026 — 1,000
> 3.294% notes due 2027 1,000 1,000
  2.440% notes due 2029 1,250 1,250
  3.482% notes due 2030 2,032 1,992

  3.482% notes due 2030 2,032 1,992
  2.610% notes due 2030 2,016 2,000
  2.995% notes due 2039 750 750
  4.227% notes due 2040 2,043 2,076
> 3.567% notes due 2045 986 1,000
  4.114% notes due 2046 2,497 2,500
  3.095% notes due 2049 1,500 1,500
```

## H-2611-054  (generated)

**Q:** Which was larger in fiscal 2022, American Tower's or Palo Alto Networks's stock-based compensation expense, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **AMT share_based_compensation FY2022** (period ending 2022-12-31): $169.3 million (169,300,000)
  - filing: 10-K 0001053507-25-000025 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350725000025/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Distributions to noncontrolling interest holders — — — — — — — (146.8) (146.8)
  Common stock distributions declared — — — — — — (3,020.2) — (3,020.2)
  Net income (loss) — — — — — — 1,483.3 (116.2) 1,367.1
  BALANCE, DECEMBER 31, 2023 477,300 $ 4.8 (11,004) $ (1,301.2) $ 14,872.9 $ (5,739.5) $ (3,638.8) $ 6,667.2 $ 10,865.4
> Stock-based compensation related activity 998 0.0 — — 169.3 — — — 169.3
  Issuance of common stock—stock purchase plan 90 0.0 — — 15.1 — — — 15.1
  Foreign currency translation adjustment, net of tax — — — — — (1,287.4) — (234.1) (1,521.5)

  CASH FLOWS FROM OPERATING ACTIVITIES
  Net income $ 2,280.2 $ 1,367.1 $ 1,696.7
  Adjustments to reconcile net income to cash provided by operating activities:
  Depreciation, amortization and accretion 2,124.8 3,086.5 3,355.1
> Stock-based compensation expense 203.6 195.7 169.3
  (Gain) loss on investments, unrealized foreign currency (gain) loss and other non-cash expense (380.1) 279.0 (401.2)
  Impairments, net loss on sale of long-lived assets, non-cash restructuring and merger related expenses 96.6 739.9 684.3
```
- **PANW share_based_compensation FY2022** (period ending 2022-07-31): $1,011.1 million (1,011,100,000)
  - filing: 10-K 0001327567-24-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756724000029/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2024 2023 2022
  Cash flows from operating activities
  Net income (loss) $ 2,577.6 $ 439.7 $ (267.0)
  Adjustments to reconcile net income (loss) to net cash provided by operating activities:
> Share-based compensation for equity-based awards 1,075.4 1,074.5 1,011.1
  Deferred income taxes (2,033.7) 12.5 (3.1)
  Depreciation and amortization 283.3 282.2 282.6
```

## H-2611-055  (generated)

**Q:** Which was larger in fiscal 2024, Lowe's's or UnitedHealth Group's revenue, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **LOW revenue FY2024** (period ending 2024-02-02): $86,377.0 million (86,377,000,000)
  - filing: 10-K 0000060667-26-000029 -> https://www.sec.gov/Archives/edgar/data/60667/000006066726000029/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  •Critical Accounting Policies and Estimates
  EXECUTIVE OVERVIEW
  The following table highlights our annual financial results:
  (in millions, except per share data) 2025 2024 2023
> Net sales $ 86,286 $ 83,674 $ 86,377
  Net earnings 6,654 6,957 7,726
  Diluted earnings per share $ 11.85 $ 12.23 $ 13.20

  (In millions, except per share and percentage data)
  Fiscal Years Ended
  January 30, 2026 January 31, 2025 February 2, 2024
  Current Earnings Amount % Sales Amount % Sales Amount % Sales
> Net sales $ 86,286 100.00 % $ 83,674 100.00 % $ 86,377 100.00 %
  Cost of sales 57,401 66.52 55,797 66.68 57,533 66.61
  Gross margin 28,885 33.48 27,877 33.32 28,844 33.39

  January 30, 2026 January 31, 2025 February 2, 2024
  Products $ 82,352 $ 80,538 $ 83,002
  Services 2,542 1,934 2,097
  Other 1,392 1,202 1,278
> Net sales $ 86,286 $ 83,674 $ 86,377
  The balances and classification within the consolidated balance sheets for anticipated sales returns and the associated right of return assets are as follows:
  (In millions) Classification January 30, 2026 January 31, 2025
```
- **UNH revenue FY2024** (period ending 2024-12-31): $400,278.0 million (400,278,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```

## H-2611-056  (generated)

**Q:** Which was larger in fiscal 2024, American Tower's or Intuitive Surgical's selling, general and administrative expense, and by how much?

**Expected outcome:** answer

- **AMT selling_general_administrative FY2024** (period ending 2024-12-31): $933.4 million (933,400,000)
  - filing: 10-K 0001053507-26-000035 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350726000035/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Data Centers 88.5 78.8 12
  Total property 503.4 483.7 4
  Services 27.4 21.0 30
  Other 409.9 428.7 (4)
> Total selling, general, administrative and development expense $ 940.7 $ 933.4 1 %_______________
  (1) Excludes the operating results of ATC TIPL, which are reported as discontinued operations. See Note 21 for further discussion.
  Year Ended December 31, 2025

  Costs of operations (exclusive of items shown separately below):
  Property 2,574.1 2,481.8 2,501.4
  Services 174.0 92.6 60.1
  Depreciation, amortization and accretion 2,041.6 2,028.8 2,928.5
> Selling, general, administrative and development expense 940.7 933.4 946.0
  Other operating expense 68.4 74.1 370.7
  Goodwill impairment — — 80.0
```
- **ISRG selling_general_administrative FY2024** (period ending 2024-12-31): $2,140.0 million (2,140,000,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing

## H-2611-057  (generated)

**Q:** Which was larger in fiscal 2020, Danaher's or UnitedHealth Group's operating income, and by how much?

**Expected outcome:** answer

- **DHR operating_income FY2020** (period ending 2020-12-31): $4,231.0 million (4,231,000,000)
  - filing: 10-K 0000313616-23-000087 -> https://www.sec.gov/Archives/edgar/data/313616/000031361623000087/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating costs:
  Selling, general and administrative expenses (8,516) (8,198) (6,896)
  Research and development expenses (1,745) (1,742) (1,348)
  Other operating expenses — (547) —
> Operating profit 8,688 7,465 4,231
  Nonoperating income (expense):
  Other income (expense), net (226) 456 494

  Life Sciences 1,414 1,293 972
  Diagnostics 3,436 2,313 1,538
  Environmental & Applied Solutions 1,135 1,054 979
  Other (305) (269) (340)
> Total $ 8,688 $ 7,465 $ 4,231
  Depreciation and amortization of intangible assets:
  Biotechnology $ 1,002 $ 1,059 $ 761
```
- **UNH operating_income FY2020** (period ending 2020-12-31): $22,405.0 million (22,405,000,000)
  - filing: 10-K 0000731766-23-000008 -> https://www.sec.gov/Archives/edgar/data/731766/000073176623000008/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating costs 47,782 42,579 41,704 5,203 12
  Cost of products sold 33,703 31,034 30,745 2,669 9
  Depreciation and amortization 3,400 3,103 2,891 297 10
  Total operating costs 295,727 263,627 234,736 32,100 12
> Earnings from operations 28,435 23,970 22,405 4,465 19
  Interest expense (2,092) (1,660) (1,663) (432) 26
  Earnings before income taxes 26,343 22,310 20,742 4,033 18

  Optum Health 6,032 4,462 3,434 1,570 35
  Optum Insight 3,588 3,398 2,725 190 6
  Optum Rx 4,436 4,135 3,887 301 7
  Optum 14,056 11,995 10,046 2,061 17
> Consolidated earnings from operations $ 28,435 $ 23,970 $ 22,405 $ 4,465 19 %
  Operating margin
  UnitedHealthcare 5.8 % 5.4 % 6.2 % 0.4 %

  Operating costs 47,782 42,579 41,704
  Cost of products sold 33,703 31,034 30,745
  Depreciation and amortization 3,400 3,103 2,891
  Total operating costs 295,727 263,627 234,736
> Earnings from operations 28,435 23,970 22,405
  Interest expense (2,092) (1,660) (1,663)
  Earnings before income taxes 26,343 22,310 20,742
```

## H-2611-058  (generated)

**Q:** Which was larger in fiscal 2019, FedEx's or AT&T's total assets, and by how much?

**Expected outcome:** answer

**Required warnings:** period_mismatch

- **FDX total_assets FY2019** (period ending 2019-05-31): $54,403.0 million (54,403,000,000)
  - filing: 10-K 0001564590-21-037031 -> https://www.sec.gov/Archives/edgar/data/1048911/000156459021037031/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  4,736
  6,061
  (7,202
  )
> 54,403
  (1)
  Includes TNT Express integration expenses of $210 million. These expenses are included in "Corporate, other and eliminations" and the FedEx Express segment. Also includes business realignment costs of $116 million includ
```
- **T total_assets FY2019** (period ending 2019-12-31): $551,669.0 million (551,669,000,000)
  - filing: 10-K 0000732717-21-000012 -> https://www.sec.gov/Archives/edgar/data/732717/000073271721000012/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  with dilution (000,000) 7,183 7,348 6,806 6,183 6,189
  End of period common shares outstanding (000,000) 7,126 7,255 7,282 6,139 6,139
  Dividends declared per common share $ 2.08 $ 2.05 $ 2.01 $ 1.97 $ 1.93
  Cash and cash equivalents $ 9,740 $ 12,130 $ 5,204 $ 50,498 $ 5,788
> Total assets $ 525,761 $ 551,669 $ 531,864 $ 444,097 $ 403,821
  Long-term debt $ 153,775 $ 151,309 $ 166,250 $ 125,972 $ 113,681
  Total debt $ 157,245 $ 163,147 $ 176,505 $ 164,346 $ 123,513

  Other Intangible Assets – Net 15,386 20,798
  Investments in and Advances to Equity Affiliates 1,780 3,695
  Operating Lease Right-Of-Use Assets 24,714 24,039
  Other Assets 23,617 22,754
> Total Assets $ 525,761 $ 551,669
  Liabilities and Stockholders' Equity
  Current Liabilities

  and 366,193,458 at December 31, 2019, at cost) (17,910) (13,085)
  Accumulated other comprehensive income 4,330 5,470
  Noncontrolling interest 17,567 17,713
  Total stockholders' equity 179,240 201,934
> Total Liabilities and Stockholders' Equity $ 525,761 $ 551,669
  The accompanying notes are an integral part of the consolidated financial statements.
  68
```

## H-2611-059  (generated)

**Q:** Which was larger in fiscal 2024, American Tower's or Mondelēz International's goodwill, and by how much?

**Expected outcome:** answer

- **AMT goodwill FY2024** (period ending 2024-12-31): $11,768.1 million (11,768,100,000)
  - filing: 10-K 0001053507-26-000035 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350726000035/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Accounts receivable, net 650.3 540.0
  Prepaid and other current assets 486.3 530.6
  Total current assets 2,741.8 3,178.8
  PROPERTY AND EQUIPMENT, net 20,356.3 19,056.8
> GOODWILL 12,255.5 11,768.1
  OTHER INTANGIBLE ASSETS, net 14,530.7 14,474.3
  DEFERRED TAX ASSET 151.4 122.7

  Property Services Total
  U.S. & Canada Africa & APAC (1) Europe Latin America Data Centers
  Balance as of December 31, 2023 $ 4,638.6 $ 504.9 $ 3,051.9 $ 966.1 $ 2,920.0 $ 2.0 $ 12,083.5
  Effect of foreign currency translation (3.9) 11.6 (189.6) (133.5) — — (315.4)
> Balance as of December 31, 2024 $ 4,634.7 $ 516.5 $ 2,862.3 $ 832.6 $ 2,920.0 $ 2.0 $ 11,768.1
  Other (2) — (6.1) — — — — (6.1)
  Impairments (3) — (6.5) — — — — (6.5)
```
- **MDLZ goodwill FY2024** (period ending 2024-12-31): $23,017.0 million (23,017,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other current assets 1,549 3,253
  Total current assets 12,951 13,242
  Property, plant and equipment, net 10,667 9,481
  Operating lease right-of-use assets 731 767
> Goodwill 24,336 23,017
  Intangible assets, net 19,628 18,848
  Prepaid pension assets 1,220 987

  (in millions)
  Balance at December 31, 2023 $ 1,607 $ 3,065 $ 8,350 $ 10,874 $ 23,896
  Currency (291) (147) (508) (55) (1,001)
  Acquisition (1) — 122 — — 122
> Balance at December 31, 2024 $ 1,316 $ 3,040 $ 7,842 $ 10,819 $ 23,017
  Currency 184 85 1,042 30 1,341
  Other — 3 — (25) (22)
```

## H-2611-060  (generated)

**Q:** Which was larger in fiscal 2025, Danaher's or Intuitive Surgical's stock-based compensation expense, and by how much?

**Expected outcome:** answer

- **DHR share_based_compensation FY2025** (period ending 2025-12-31): $298.0 million (298,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Noncash items:
  Depreciation 750 721 675
  Amortization of intangible assets 1,697 1,631 1,491
  Amortization of acquisition-related inventory fair value step-up — 25 8
> Stock-based compensation expense 298 288 306
  Investment losses, pretax gain on sale of product line and other 228 57 182
  Impairment charges 562 265 77

  Variable operating lease expense 66 60 67
  Total operating lease expense $ 316 $ 299 $ 274
  Consolidated Statements of Cash Flows
  Cash paid for amounts included in the measurement of operating lease liabilities $ 250 $ 245 $ 214
> ROU assets obtained in exchange for operating lease obligations 298 320 182
  Consolidated Balance Sheets December 31, 2025 December 31, 2024
  Lease Assets and Liabilities Classification

  Pretax compensation expense 124 129 133
  Income tax benefit (25) (26) (27)
  Stock option expense, net of income taxes 99 103 106
  Total stock-based compensation:
> Pretax compensation expense 298 288 306
  Income tax benefit (60) (59) (65)
  Total stock-based compensation expense, net of income taxes $ 238 $ 229 $ 241
```
- **ISRG share_based_compensation FY2025** (period ending 2025-12-31): $788.2 million (788,200,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Amortization of intangible and other assets 62.4 54.4 53.2
  Gain on sale of business (1.0) (1.1) —
  (Gain) loss on investments and (accretion) amortization of investment discounts and premiums, net (57.2) (43.3) 7.3
  Deferred income taxes 19.1 (135.3) (280.8)
> Share-based compensation expense 788.2 676.8 592.8
  Changes in operating assets and liabilities, net of effects of acquisitions:
  Accounts receivable (301.7) (95.9) (186.3)
```

## H-2611-061  (generated)

**Q:** What was the dollar change in UnitedHealth Group's income tax expense between FY2021 and FY2022?

**Expected outcome:** answer

**Expected value:** $1,126.0 million (1,126,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH income_tax_expense FY2021** (period ending 2021-12-31): $4,578.0 million (4,578,000,000)
  - filing: 10-K 0000731766-24-000081 -> https://www.sec.gov/Archives/edgar/data/731766/000073176624000081/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total operating costs 339,264 295,727 263,627 43,537 15
  Earnings from operations 32,358 28,435 23,970 3,923 14
  Interest expense (3,246) (2,092) (1,660) (1,154) 55
  Earnings before income taxes 29,112 26,343 22,310 2,769 11
> Provision for income taxes (5,968) (5,704) (4,578) (264) 5
  Net earnings 23,144 20,639 17,732 2,505 12
  Earnings attributable to noncontrolling interests (763) (519) (447) (244) 47

  Total operating costs 339,264 295,727 263,627
  Earnings from operations 32,358 28,435 23,970
  Interest expense (3,246) (2,092) (1,660)
  Earnings before income taxes 29,112 26,343 22,310
> Provision for income taxes (5,968) (5,704) (4,578)
  Net earnings 23,144 20,639 17,732
  Earnings attributable to noncontrolling interests (763) (519) (447)

  State and local 716 855 481
  Foreign 1,079 680 516
  Total current provision 6,213 6,377 4,448
  Deferred (benefit) provision (245) (673) 130
> Total provision for income taxes $ 5,968 $ 5,704 $ 4,578
  The reconciliation of the tax provision at the U.S. federal statutory rate to the provision for income taxes and the effective tax rate for the years ended December 31 is as follows:
  (in millions, except percentages) 2023 2022 2021
```
- **UNH income_tax_expense FY2022** (period ending 2022-12-31): $5,704.0 million (5,704,000,000)
  - filing: 10-K 0000731766-25-000063 -> https://www.sec.gov/Archives/edgar/data/731766/000073176625000063/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings from operations 32,287 32,358 28,435 (71) —
  Interest expense (3,906) (3,246) (2,092) (660) 20
  Loss on sale of subsidiary and subsidiaries held for sale (8,310) — — (8,310) nm
  Earnings before income taxes 20,071 29,112 26,343 (9,041) (31)
> Provision for income taxes (4,829) (5,968) (5,704) 1,139 (19)
  Net earnings 15,242 23,144 20,639 (7,902) (34)
  Earnings attributable to noncontrolling interests (837) (763) (519) (74) 10

  Earnings from operations 32,287 32,358 28,435
  Interest expense (3,906) (3,246) (2,092)
  Loss on sale of subsidiary and subsidiaries held for sale (8,310) — —
  Earnings before income taxes 20,071 29,112 26,343
> Provision for income taxes (4,829) (5,968) (5,704)
  Net earnings 15,242 23,144 20,639
  Earnings attributable to noncontrolling interests (837) (763) (519)

  State and local 416 716 855
  Foreign 1,256 1,079 680
  Total current provision 5,125 6,213 6,377
  Deferred benefit (296) (245) (673)
> Total provision for income taxes $ 4,829 $ 5,968 $ 5,704
  58
  Table of Contents
```

## H-2611-062  (generated)

**Q:** What was the dollar change in UnitedHealth Group's selling, general and administrative expense between FY2024 and FY2025?

**Expected outcome:** answer

**Expected value:** $6,579.0 million (6,579,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH selling_general_administrative FY2024** (period ending 2024-12-31): $53,013.0 million (53,013,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
  Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19
> Operating costs 59,592 53,013 54,628 6,579 12
  Cost of products sold 50,655 46,694 38,770 3,961 8
  Depreciation and amortization 4,361 4,099 3,972 262 6

  Investment and other income 3,920 5,202 4,089
  Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
> Operating costs 59,592 53,013 54,628
  Cost of products sold 50,655 46,694 38,770
  Depreciation and amortization 4,361 4,099 3,972
```
- **UNH selling_general_administrative FY2025** (period ending 2025-12-31): $59,592.0 million (59,592,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
  Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19
> Operating costs 59,592 53,013 54,628 6,579 12
  Cost of products sold 50,655 46,694 38,770 3,961 8
  Depreciation and amortization 4,361 4,099 3,972 262 6

  Investment and other income 3,920 5,202 4,089
  Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
> Operating costs 59,592 53,013 54,628
  Cost of products sold 50,655 46,694 38,770
  Depreciation and amortization 4,361 4,099 3,972
```

## H-2611-063  (generated)

**Q:** What was the dollar change in American Tower's operating income between FY2024 and FY2025?

**Expected outcome:** answer

**Expected value:** $329.3 million (329,300,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMT operating_income FY2024** (period ending 2024-12-31): $4,516.5 million (4,516,500,000)
  - filing: 10-K 0001053507-26-000035 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350726000035/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general, administrative and development expense 940.7 933.4 946.0
  Other operating expense 68.4 74.1 370.7
  Goodwill impairment — — 80.0
  Total operating expenses 5,798.8 5,610.7 6,886.7
> OPERATING INCOME 4,845.8 4,516.5 3,125.5
  OTHER INCOME (EXPENSE):
  Interest income 134.0 135.2 118.6
```
- **AMT operating_income FY2025** (period ending 2025-12-31): $4,845.8 million (4,845,800,000)
  - filing: 10-K 0001053507-26-000035 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350726000035/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general, administrative and development expense 940.7 933.4 946.0
  Other operating expense 68.4 74.1 370.7
  Goodwill impairment — — 80.0
  Total operating expenses 5,798.8 5,610.7 6,886.7
> OPERATING INCOME 4,845.8 4,516.5 3,125.5
  OTHER INCOME (EXPENSE):
  Interest income 134.0 135.2 118.6
```

## H-2611-064  (generated)

**Q:** What was the dollar change in Mondelēz International's cost of revenue between FY2021 and FY2022?

**Expected outcome:** answer

**Expected value:** $2,718.0 million (2,718,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **MDLZ cost_of_revenue FY2021** (period ending 2021-12-31): $17,466.0 million (17,466,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended December 31
  (in millions of U.S. dollars, except per share data)
  2023 2022 2021
  Net revenues $ 36,016 $ 31,496 $ 28,720
> Cost of sales (22,252) (20,184) (17,466)
  Gross profit 13,764 11,312 11,254
  Selling, general and administrative expenses (8,002) (7,384) (6,263)
```
- **MDLZ cost_of_revenue FY2022** (period ending 2022-12-31): $20,184.0 million (20,184,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended December 31
  (in millions of U.S. dollars, except per share data)
  2024 2023 2022
  Net revenues $ 36,441 $ 36,016 $ 31,496
> Cost of sales (22,184) (22,252) (20,184)
  Gross profit 14,257 13,764 11,312
  Selling, general and administrative expenses (7,439) (8,002) (7,384)
```

## H-2611-065  (generated)

**Q:** What was the dollar change in FedEx's total assets between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $-136.0 million (-136,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **FDX total_assets FY2023** (period ending 2023-05-31): $87,143.0 million (87,143,000,000)
  - filing: 10-K 0001048911-25-000011 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891125000011/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total
  Segment assets(1)
  2025 $ 74,154 $ 12,899 $ 574 $ 87,627
  2024 73,259 11,615 2,133 87,007
> 2023 85,128 10,416 (8,401) 87,143
  (1)Segment assets include intercompany receivables. In the fourth quarter of 2024, legacy FedEx Ground settled an intercompany balance of $19.5 billion with FedEx in preparation for the one FedEx consolidation.
  The following table provides a reconciliation of reportable segment capital expenditures to consolidated totals for the years ended May 31 (in millions):
```
- **FDX total_assets FY2024** (period ending 2024-05-31): $87,007.0 million (87,007,000,000)
  - filing: 10-K 0001048911-26-000105 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891126000105/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total
  Segment assets
  2026(1) $ 84,047 $ 6,873 $ 8,017 $ 98,937
  2025 74,154 12,899 574 87,627
> 2024 73,259 11,615 2,133 87,007
  (1) In connection with the Spin-Off, FedEx Freight settled an intercompany balance of $7.9 billion with Federal Express, impacting segment assets for both segments. In addition, segment assets for "Corporate, other, and 
  -107-
```

## H-2611-066  (generated)

**Q:** What was the dollar change in Johnson & Johnson's goodwill between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $511.0 million (511,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **JNJ goodwill FY2023** (period ending 2023-01-01): $36,047.0 million (36,047,000,000)
  - filing: 10-K 0000200406-25-000038 -> https://www.sec.gov/Archives/edgar/data/200406/000020040625000038/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (2)The majority is comprised of customer relationships
  Goodwill as of December 29, 2024 and December 31, 2023, as allocated by segment of business, was as follows:
  (Dollars in Millions) Innovative
  Medicine MedTech Total
> Goodwill at January 1, 2023 $10,184 25,863 36,047
  Goodwill, related to acquisitions — — —
  Goodwill, related to divestitures — — —
```
- **JNJ goodwill FY2024** (period ending 2023-12-31): $36,558.0 million (36,558,000,000)
  - filing: 10-K 0000200406-26-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (3)In October 2025, the Company announced its intention to separate its Orthopaedics business, to be named DePuy Synthes. In connection with this strategic decision, the Company determined the DePuy Synthes trademarks wi
  Goodwill as of December 28, 2025 and December 29, 2024, as allocated by segment of business, was as follows:
  (Dollars in Millions) Innovative
  Medicine MedTech Total
> Goodwill at December 31, 2023 $10,407 26,151 36,558
  Goodwill, related to acquisitions 640 7,569 8,209
  Goodwill, related to divestitures — (56) (56)
```

## H-2611-067  (generated)

**Q:** What was the dollar change in Palo Alto Networks's stock-based compensation expense between FY2019 and FY2020?

**Expected outcome:** answer

**Expected value:** $90.7 million (90,700,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **PANW share_based_compensation FY2019** (period ending 2019-07-31): $567.7 million (567,700,000)
  - filing: 10-K 0001327567-21-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756721000029/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2021 2020 2019
  Cash flows from operating activities
  Net loss $ (498.9) $ (267.0) $ (81.9)
  Adjustments to reconcile net loss to net cash provided by operating activities:
> Share-based compensation for equity-based awards 894.5 658.4 567.7
  Depreciation and amortization 260.4 206.1 153.8
  (Gain) loss related to facility exit — (3.1) 7.0
```
- **PANW share_based_compensation FY2020** (period ending 2020-07-31): $658.4 million (658,400,000)
  - filing: 10-K 0001327567-22-000028 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756722000028/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2022 2021 2020
  Cash flows from operating activities
  Net loss $ (267.0) $ (498.9) $ (267.0)
  Adjustments to reconcile net loss to net cash provided by operating activities:
> Share-based compensation for equity-based awards 1,011.1 894.5 658.4
  Depreciation and amortization 282.6 260.4 206.1
  Gain related to facility exit — — (3.1)
```

## H-2611-068  (generated)

**Q:** What was the dollar change in Intuitive Surgical's inventory between FY2020 and FY2021?

**Expected outcome:** answer

**Expected value:** $-14.4 million (-14,400,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **ISRG inventory FY2020** (period ending 2020-12-31): $601.5 million (601,500,000)
  - filing: 10-K 0001035267-22-000014 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526722000014/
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
  Cash and cash equivalents $ 1,290.9 $ 1,622.6
  Short-term investments 2,913.1 3,488.8
  Accounts receivable, net of allowances of $20.2 and $17.7 as of December 31, 2021, and 2020, respectively 782.7 645.5
> Inventory 587.1 601.5
  Prepaids and other current assets 271.1 267.5
  Total current assets 5,844.9 6,625.9

  Inventory:
  Raw materials $ 214.6 $ 184.1
  Work-in-process 96.4 75.6
  Finished goods 276.1 341.8
> Total inventory $ 587.1 $ 601.5
  December 31,
  2021 2020
```
- **ISRG inventory FY2021** (period ending 2021-12-31): $587.1 million (587,100,000)
  - filing: 10-K 0001035267-23-000019 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526723000019/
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
  Cash and cash equivalents $ 1,581.2 $ 1,290.9
  Short-term investments 2,536.7 2,913.1
  Accounts receivable, net of allowances of $22.4 and $20.2 as of December 31, 2022, and 2021, respectively 942.1 782.7
> Inventory 893.2 587.1
  Prepaids and other current assets 299.8 271.1
  Total current assets 6,253.0 5,844.9

  Inventory
  Raw materials $ 382.9 $ 214.6
  Work-in-process 159.9 96.4
  Finished goods 350.4 276.1
> Total inventory $ 893.2 $ 587.1
  December 31,
  2022 2021
```

## H-2611-069  (generated)

**Q:** What was the dollar change in ExxonMobil's net income attributable to the company between FY2019 and FY2020?

**Expected outcome:** answer

**Expected value:** $-36,780.0 million (-36,780,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **XOM net_income FY2019** (period ending 2019-12-31): $14,340.0 million (14,340,000,000)
  - filing: 10-K 0000034088-22-000011 -> https://www.sec.gov/Archives/edgar/data/34088/000003408822000011/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Upstream 15,775 (20,030) 14,442
  Downstream 2,105 (1,077) 2,323
  Chemical 7,796 1,963 592
  Corporate and Financing (2,636) (3,296) (3,017)
> Net income (loss) attributable to ExxonMobil 23,040 (22,440) 14,340
  Earnings (loss) per common share (dollars) 5.39 (5.25) 3.36
  Earnings (loss) per common share – assuming dilution (dollars) 5.39 (5.25) 3.36

  Return on Average Capital Employed
  Return on average capital employed (ROCE) is a performance measure ratio. From the perspective of the business segments, ROCE is annual business segment earnings divided by average business segment capital employed (aver
  Return on Average Capital Employed 2021 2020 2019
  (millions of dollars)
> Net income (loss) attributable to ExxonMobil 23,040 (22,440) 14,340
  Financing costs (after-tax)
  Gross third-party debt (1,196) (1,272) (1,075)

  Identified Items (64) (361) 308
  Earnings (loss) excluding Identified Items (2,572) (2,935) (3,325)
  Corporate Total 2021 2020 2019
  (millions of dollars)
> Net income (loss) attributable to ExxonMobil (U.S. GAAP) 23,040 (22,440) 14,340
  Impairments (752) (20,060) —
  Gain/(loss) on sale of assets 1,081 — 3,655
```
- **XOM net_income FY2020** (period ending 2020-12-31): $-22,440.0 million (-22,440,000,000)
  - filing: 10-K 0000034088-23-000020 -> https://www.sec.gov/Archives/edgar/data/34088/000003408823000020/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  35
  FINANCIAL INFORMATION
  (millions of dollars, except where stated otherwise) 2022 2021 2020
  Sales and other operating revenue 398,675 276,692 178,574
> Net income (loss) attributable to ExxonMobil 55,740 23,040 (22,440)
  Earnings (loss) per common share (dollars) 13.26 5.39 (5.25)
  Earnings (loss) per common share – assuming dilution (dollars) 13.26 5.39 (5.25)

  Return on Average Capital Employed (Non-GAAP)
  Return on average capital employed (ROCE) is a performance measure ratio. From the perspective of the business segments, ROCE is annual business segment earnings divided by average business segment capital employed (aver
  Return on Average Capital Employed
  (millions of dollars) 2022 2021 2020
> Net income (loss) attributable to ExxonMobil 55,740 23,040 (22,440)
  Financing costs (after-tax)
  Gross third-party debt (1,213) (1,196) (1,272)

  Identified Items 302 (64) (361)
  Earnings (loss) excluding Identified Items (Non-GAAP) (1,965) (2,572) (2,935)
  Corporate Total
  (millions of dollars) 2022 2021 2020
> Net income (loss) attributable to ExxonMobil (U.S. GAAP) 55,740 23,040 (22,440)
  Impairments (4,202) (752) (20,060)
  Gain/(loss) on sale of assets 886 1,081 —
```

## H-2611-070  (generated)

**Q:** What was the dollar change in FedEx's revenue between FY2020 and FY2021?

**Expected outcome:** answer

**Expected value:** $14,742.0 million (14,742,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **FDX revenue FY2020** (period ending 2020-05-31): $69,217.0 million (69,217,000,000)
  - filing: 10-K 0000950170-22-012762 -> https://www.sec.gov/Archives/edgar/data/1048911/000095017022012762/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  93,512
  $
  83,959
  $
> 69,217
  OPERATING EXPENSES:
  Salaries and employee benefits

  22,733
  7,102
  22
  3,847
> 69,217
  Depreciation and amortization
  2022

  93,512
  $
  83,959
  $
> 69,217
  GEOGRAPHICAL INFORMATION(4)
  Revenue:
```
- **FDX revenue FY2021** (period ending 2021-05-31): $83,959.0 million (83,959,000,000)
  - filing: 10-K 0000950170-23-033201 -> https://www.sec.gov/Archives/edgar/data/1048911/000095017023033201/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  90,155
  $
  93,512
  $
> 83,959
  OPERATING EXPENSES:
  Salaries and employee benefits

  30,496
  7,833
  32
  3,520
> 83,959
  Depreciation and amortization
  2023

  90,155
  $
  93,512
  $
> 83,959
  GEOGRAPHICAL INFORMATION(4)
  Revenue:
```

## H-2611-071  (generated)

**Q:** What was the dollar change in Lowe's's income tax expense between FY2020 and FY2021?

**Expected outcome:** answer

**Expected value:** $562.0 million (562,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW income_tax_expense FY2020** (period ending 2020-01-31): $1,342.0 million (1,342,000,000)
  - filing: 10-K 0000060667-22-000038 -> https://www.sec.gov/Archives/edgar/data/60667/000006066722000038/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Plus:
  Interest expense – net 885 848 691
  Operating lease interest 160 171 195
  Loss on extinguishment of debt — 1,060 —
> Provision for income taxes 2,766 1,904 1,342
  Lease adjusted net operating profit 12,253 9,818 6,509
  Less:

  Operating income 12,093 12.56 9,647 10.77 6,314 8.75
  Interest – net 885 0.92 848 0.95 691 0.96
  Loss on extinguishment of debt — — 1,060 1.18 — —
  Pre-tax earnings 11,208 11.64 7,739 8.64 5,623 7.79
> Income tax provision 2,766 2.87 1,904 2.13 1,342 1.86
  Net earnings $ 8,442 8.77 % $ 5,835 6.51 % $ 4,281 5.93 %
  Basic earnings per common share $ 12.07 $ 7.77 $ 5.49

  Deferred:
  Federal 129 (73) 121
  State 11 (26) 18
  Total deferred 1 140 (99) 139
> Total income tax provision $ 2,766 $ 1,904 $ 1,342
  1 Amounts applicable to foreign income taxes were insignificant for all periods presented.
  The tax effects of cumulative temporary differences that gave rise to the deferred tax assets and liabilities were as follows:
```
- **LOW income_tax_expense FY2021** (period ending 2021-01-29): $1,904.0 million (1,904,000,000)
  - filing: 10-K 0000060667-23-000034 -> https://www.sec.gov/Archives/edgar/data/60667/000006066723000034/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Plus:
  Interest expense – net 1,123 885 848
  Operating lease interest 163 160 171
  Loss on extinguishment of debt — — 1,060
> Provision for income taxes 2,599 2,766 1,904
  Lease adjusted net operating profit 10,322 12,253 9,818
  Less:

  Operating income 10,159 10.47 12,093 12.56 9,647 10.77
  Interest – net 1,123 1.16 885 0.92 848 0.95
  Loss on extinguishment of debt — — — — 1,060 1.18
  Pre-tax earnings 9,036 9.31 11,208 11.64 7,739 8.64
> Income tax provision 2,599 2.68 2,766 2.87 1,904 2.13
  Net earnings $ 6,437 6.63 % $ 8,442 8.77 % $ 5,835 6.51 %
  Basic earnings per common share $ 10.20 $ 12.07 $ 7.77

  Deferred:
  Federal (179) 129 (73)
  State (9) 11 (26)
  Total deferred 1 (188) 140 (99)
> Total income tax provision $ 2,599 $ 2,766 $ 1,904
  1 Amounts applicable to foreign income taxes were insignificant for all periods presented.
  65
```

## H-2611-072  (generated)

**Q:** What was the dollar change in American Tower's stock-based compensation expense between FY2021 and FY2022?

**Expected outcome:** answer

**Expected value:** $49.8 million (49,800,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **AMT share_based_compensation FY2021** (period ending 2021-12-31): $119.5 million (119,500,000)
  - filing: 10-K 0001053507-24-000011 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350724000011/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  CASH FLOWS FROM OPERATING ACTIVITIES
  Net income $ 1,367.1 $ 1,696.7 $ 2,567.6
  Adjustments to reconcile net income to cash provided by operating activities:
  Depreciation, amortization and accretion 3,086.5 3,355.1 2,332.6
> Stock-based compensation expense 195.7 169.3 119.5
  Loss on investments, unrealized foreign currency (gain) loss and other non-cash expense 279.0 (401.2) (535.2)
  Impairments, net loss on sale of long-lived assets, non-cash restructuring and merger related expenses 739.9 684.3 196.4

  Summary of Stock-Based Compensation Plans—The Company maintains equity incentive plans that provide for the grant of stock-based awards to its directors, officers and employees. The Company's 2007 Equity Incentive Plan, 
  November 30 and from December 1 through May 31 of each year.
  During the years ended December 31, 2023, 2022 and 2021, the Company recorded the following stock-based compensation expenses in selling, general, administrative and development expense:
  2023 2022 2021
> Stock-based compensation expense (1) $ 195.7 $ 169.3 $ 119.5
  _______________
  (1)For the year ended December 31, 2023, excludes $7.6 million of stock-based compensation expenses related to severance recorded in Other operating expense in the accompanying consolidated statements of operations.

  Segment operating expenses 853.5 724.3 346.1 194.0 458.3 9.1 2,585.3 96.7 2,682.0
  Segment gross margin 4,066.7 474.8 659.4 302.2 1,007.1 14.1 6,524.3 150.6 6,674.9
  Segment selling, general, administrative and development expense (1) 176.9 73.1 72.3 42.1 104.1 5.9 474.4 16.2 490.6
  Segment operating profit $ 3,889.8 $ 401.7 $ 587.1 $ 260.1 $ 903.0 $ 8.2 $ 6,049.9 $ 134.4 $ 6,184.3
> Stock-based compensation expense $ 119.5 119.5
  Other selling, general, administrative and development expense 201.5 201.5
  Depreciation, amortization and accretion 2,332.6 2,332.6
```
- **AMT share_based_compensation FY2022** (period ending 2022-12-31): $169.3 million (169,300,000)
  - filing: 10-K 0001053507-25-000025 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350725000025/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Distributions to noncontrolling interest holders — — — — — — — (146.8) (146.8)
  Common stock distributions declared — — — — — — (3,020.2) — (3,020.2)
  Net income (loss) — — — — — — 1,483.3 (116.2) 1,367.1
  BALANCE, DECEMBER 31, 2023 477,300 $ 4.8 (11,004) $ (1,301.2) $ 14,872.9 $ (5,739.5) $ (3,638.8) $ 6,667.2 $ 10,865.4
> Stock-based compensation related activity 998 0.0 — — 169.3 — — — 169.3
  Issuance of common stock—stock purchase plan 90 0.0 — — 15.1 — — — 15.1
  Foreign currency translation adjustment, net of tax — — — — — (1,287.4) — (234.1) (1,521.5)

  CASH FLOWS FROM OPERATING ACTIVITIES
  Net income $ 2,280.2 $ 1,367.1 $ 1,696.7
  Adjustments to reconcile net income to cash provided by operating activities:
  Depreciation, amortization and accretion 2,124.8 3,086.5 3,355.1
> Stock-based compensation expense 203.6 195.7 169.3
  (Gain) loss on investments, unrealized foreign currency (gain) loss and other non-cash expense (380.1) 279.0 (401.2)
  Impairments, net loss on sale of long-lived assets, non-cash restructuring and merger related expenses 96.6 739.9 684.3
```

## H-2611-073  (generated)

**Q:** What was the dollar change in AT&T's income tax expense between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $220.0 million (220,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **T income_tax_expense FY2023** (period ending 2023-12-31): $4,225.0 million (4,225,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Equity in net income of affiliates 1,895 1,989 1,675
  Other income (expense) – net 7,754 2,419 1,416
  Total other income (expense) 2,845 (2,351) (3,613)
  Income Before Income Taxes 27,007 16,698 19,848
> Income tax expense 3,621 4,445 4,225
  Net Income 23,386 12,253 15,623
  Less: Net Income Attributable to Noncontrolling Interest (1,433) (1,305) (1,223)

  Foreign:
  Current 44 68 66
  Deferred 21 (28) 38
  65 40 104
> Total $ 3,621 $ 4,445 $ 4,225
  71
  AT&T Inc.

  Changes in unrecognized tax benefits2 578 2.1 388 2.3 467 2.4
  Other adjustments
  Tax basis adjustments (592) (2.2) — — — —
  Other (94) (0.3) (153) (0.9) (230) (1.2)
> Effective income tax rate $ 3,621 13.4 % $ 4,445 26.6 % $ 4,225 21.3 %
  1The states that contribute to the majority (greater than 50%) of the tax effect in this category include California for 2025; Florida, Illinois, Michigan, New York and Texas for 2024; and California and Illinois for 202
  2Effective January 1, 2025, we adopted ASU 2023-09, which requires the effective tax rate reconciliation to include a distinct category for changes in UTBs. This category must include the tax effects of changes in judgme
```
- **T income_tax_expense FY2024** (period ending 2024-12-31): $4,445.0 million (4,445,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Equity in net income of affiliates 1,895 1,989 1,675
  Other income (expense) – net 7,754 2,419 1,416
  Total other income (expense) 2,845 (2,351) (3,613)
  Income Before Income Taxes 27,007 16,698 19,848
> Income tax expense 3,621 4,445 4,225
  Net Income 23,386 12,253 15,623
  Less: Net Income Attributable to Noncontrolling Interest (1,433) (1,305) (1,223)

  Foreign:
  Current 44 68 66
  Deferred 21 (28) 38
  65 40 104
> Total $ 3,621 $ 4,445 $ 4,225
  71
  AT&T Inc.

  Changes in unrecognized tax benefits2 578 2.1 388 2.3 467 2.4
  Other adjustments
  Tax basis adjustments (592) (2.2) — — — —
  Other (94) (0.3) (153) (0.9) (230) (1.2)
> Effective income tax rate $ 3,621 13.4 % $ 4,445 26.6 % $ 4,225 21.3 %
  1The states that contribute to the majority (greater than 50%) of the tax effect in this category include California for 2025; Florida, Illinois, Michigan, New York and Texas for 2024; and California and Illinois for 202
  2Effective January 1, 2025, we adopted ASU 2023-09, which requires the effective tax rate reconciliation to include a distinct category for changes in UTBs. This category must include the tax effects of changes in judgme
```

## H-2611-074  (generated)

**Q:** What was the dollar change in UnitedHealth Group's cost of revenue between FY2020 and FY2021?

**Expected outcome:** answer

**Expected value:** $289.0 million (289,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH cost_of_revenue FY2020** (period ending 2020-12-31): $30,745.0 million (30,745,000,000)
  - filing: 10-K 0000731766-23-000008 -> https://www.sec.gov/Archives/edgar/data/731766/000073176623000008/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total revenues 324,162 287,597 257,141 36,565 13
  Operating costs:
  Medical costs 210,842 186,911 159,396 23,931 13
  Operating costs 47,782 42,579 41,704 5,203 12
> Cost of products sold 33,703 31,034 30,745 2,669 9
  Depreciation and amortization 3,400 3,103 2,891 297 10
  Total operating costs 295,727 263,627 234,736 32,100 12

  Total revenues 324,162 287,597 257,141
  Operating costs:
  Medical costs 210,842 186,911 159,396
  Operating costs 47,782 42,579 41,704
> Cost of products sold 33,703 31,034 30,745
  Depreciation and amortization 3,400 3,103 2,891
  Total operating costs 295,727 263,627 234,736
```
- **UNH cost_of_revenue FY2021** (period ending 2021-12-31): $31,034.0 million (31,034,000,000)
  - filing: 10-K 0000731766-24-000081 -> https://www.sec.gov/Archives/edgar/data/731766/000073176624000081/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total revenues 371,622 324,162 287,597 47,460 15
  Operating costs:
  Medical costs 241,894 210,842 186,911 31,052 15
  Operating costs 54,628 47,782 42,579 6,846 14
> Cost of products sold 38,770 33,703 31,034 5,067 15
  Depreciation and amortization 3,972 3,400 3,103 572 17
  Total operating costs 339,264 295,727 263,627 43,537 15

  Total revenues 371,622 324,162 287,597
  Operating costs:
  Medical costs 241,894 210,842 186,911
  Operating costs 54,628 47,782 42,579
> Cost of products sold 38,770 33,703 31,034
  Depreciation and amortization 3,972 3,400 3,103
  Total operating costs 339,264 295,727 263,627
```

## H-2611-075  (generated)

**Q:** What was the dollar change in ExxonMobil's income tax expense between FY2024 and FY2025?

**Expected outcome:** answer

**Expected value:** $-2,306.0 million (-2,306,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **XOM income_tax_expense FY2024** (period ending 2024-12-31): $13,810.0 million (13,810,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Litigation and Other Contingencies
  As discussed in Note 7, a variety of claims have been made against ExxonMobil and certain of its consolidated subsidiaries in a number of pending lawsuits. Based on a consideration of all relevant facts and circumstances
  TAXES
  (millions of dollars) 2025 2024 2023
> Income taxes 11,504 13,810 15,429
  Effective income tax rate 31% 33% 33%
  Total other taxes and duties 28,930 29,894 32,191

  15 25,167 26,288 29,011
  Total costs and other deductions 290,970 300,712 291,799
  Income (loss) before income taxes 41,268 48,873 52,783
  Income tax expense (benefit)
> 15 11,504 13,810 15,429
  Net income (loss) including noncontrolling interests 29,764 35,063 37,354
  Net income (loss) attributable to noncontrolling interests 920 1,383 1,344

  Deferred - net 372 596 968 (318) (512) (830) 463 481 944
  U.S. tax on non-U.S. operations 175 — 175 241 — 241 315 — 315
  Total federal and non-U.S. 690 10,867 11,557 1,984 11,428 13,412 2,765 12,592 15,357
  State (53) — (53) 398 — 398 72 — 72
> Total income tax expense (benefit) 637 10,867 11,504 2,382 11,428 13,810 2,837 12,592 15,429
  All other taxes and duties
  Other taxes and duties 3,521 21,646 25,167 3,849 22,439 26,288 3,871 25,140 29,011
```
- **XOM income_tax_expense FY2025** (period ending 2025-12-31): $11,504.0 million (11,504,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Litigation and Other Contingencies
  As discussed in Note 7, a variety of claims have been made against ExxonMobil and certain of its consolidated subsidiaries in a number of pending lawsuits. Based on a consideration of all relevant facts and circumstances
  TAXES
  (millions of dollars) 2025 2024 2023
> Income taxes 11,504 13,810 15,429
  Effective income tax rate 31% 33% 33%
  Total other taxes and duties 28,930 29,894 32,191

  15 25,167 26,288 29,011
  Total costs and other deductions 290,970 300,712 291,799
  Income (loss) before income taxes 41,268 48,873 52,783
  Income tax expense (benefit)
> 15 11,504 13,810 15,429
  Net income (loss) including noncontrolling interests 29,764 35,063 37,354
  Net income (loss) attributable to noncontrolling interests 920 1,383 1,344

  Deferred - net 372 596 968 (318) (512) (830) 463 481 944
  U.S. tax on non-U.S. operations 175 — 175 241 — 241 315 — 315
  Total federal and non-U.S. 690 10,867 11,557 1,984 11,428 13,412 2,765 12,592 15,357
  State (53) — (53) 398 — 398 72 — 72
> Total income tax expense (benefit) 637 10,867 11,504 2,382 11,428 13,810 2,837 12,592 15,429
  All other taxes and duties
  Other taxes and duties 3,521 21,646 25,167 3,849 22,439 26,288 3,871 25,140 29,011
```

## H-2611-076  (generated)

**Q:** What was the dollar change in Meta Platforms's total liabilities between FY2019 and FY2020?

**Expected outcome:** answer

**Expected value:** $-1,296.0 million (-1,296,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **META total_liabilities FY2019** (period ending 2019-12-31): $32,322.0 million (32,322,000,000)
  - filing: 10-K 0001326801-21-000014 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680121000014/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Working capital $ 60,689 $ 51,172 $ 43,463 $ 44,803 $ 31,526
  Property and equipment, net $ 45,633 $ 35,323 $ 24,683 $ 13,721 $ 8,591
  Total assets $ 159,316 $ 133,376 $ 97,334 $ 84,524 $ 64,961
  Operating lease liabilities(1) $ 10,654 $ 10,324 $ — $ — $ —
> Total liabilities $ 31,026 $ 32,322 $ 13,207 $ 10,177 $ 5,767
  Additional paid-in capital $ 50,018 $ 45,851 $ 42,906 $ 40,584 $ 38,227
  Total stockholders' equity $ 128,290 $ 101,054 $ 84,127 $ 74,347 $ 59,194

  Deferred revenue and deposits 382 269
  Total current liabilities 14,981 15,053
  Operating lease liabilities, non-current 9,631 9,524
  Other liabilities 6,414 7,745
> Total liabilities 31,026 32,322
  Commitments and contingencies
  Stockholders' equity:
```
- **META total_liabilities FY2020** (period ending 2020-12-31): $31,026.0 million (31,026,000,000)
  - filing: 10-K 0001326801-22-000018 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680122000018/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Deferred revenue and deposits 561 382
  Total current liabilities 21,135 14,981
  Operating lease liabilities, non-current 12,746 9,631
  Other liabilities 7,227 6,414
> Total liabilities 41,108 31,026
  Commitments and contingencies
  Stockholders' equity:
```

## H-2611-077  (generated)

**Q:** What was the dollar change in UnitedHealth Group's capital expenditures between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $113.0 million (113,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **UNH capital_expenditures FY2023** (period ending 2023-12-31): $3,386.0 million (3,386,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Uses of cash:
  Cash paid for acquisitions and other transactions, net of cash assumed (4,509) (13,408) (10,136) 8,899
  Common share repurchases (5,545) (9,000) (8,000) 3,455
  Cash dividends paid (7,916) (7,533) (6,761) (383)
> Purchases of property, equipment and capitalized software (3,622) (3,499) (3,386) (123)
  Purchases of investments, net of sales and maturities — — (1,777) —
  Purchases of redeemable noncontrolling interests (165) (280) (730) 115

  Purchases of investments (17,373) (27,308) (18,314)
  Sales of investments 9,288 18,514 7,307
  Maturities of investments 8,446 9,319 9,230
  Cash paid for acquisitions and other transactions, net of cash assumed (4,509) (13,408) (10,136)
> Purchases of property, equipment and capitalized software (3,622) (3,499) (3,386)
  Loans to care providers - cyberattack — (9,033) —
  Repayments of care provider loans - cyberattack 1,680 4,514 —

  Earnings from operations $ 16,415 $ 6,560 $ 4,268 $ 5,115 $ — $ 15,943 $ — $ 32,358
  Interest expense — — — — — — (3,246) (3,246)
  Earnings before income taxes $ 16,415 $ 6,560 $ 4,268 $ 5,115 $ — $ 15,943 $ (3,246) $ 29,112
  Total assets $ 110,943 $ 89,432 $ 34,173 $ 51,266 $ — $ 174,871 $ (12,094) $ 273,720
> Purchases of property, equipment and capitalized software 866 1,199 974 347 — 2,520 — 3,386
  Depreciation and amortization 989 1,058 1,229 696 — 2,983 — 3,972
  (a) Total operating costs include medical costs, operating costs, cost of products sold and depreciation and amortization, as applicable for each reportable segment.
```
- **UNH capital_expenditures FY2024** (period ending 2024-12-31): $3,499.0 million (3,499,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Uses of cash:
  Cash paid for acquisitions and other transactions, net of cash assumed (4,509) (13,408) (10,136) 8,899
  Common share repurchases (5,545) (9,000) (8,000) 3,455
  Cash dividends paid (7,916) (7,533) (6,761) (383)
> Purchases of property, equipment and capitalized software (3,622) (3,499) (3,386) (123)
  Purchases of investments, net of sales and maturities — — (1,777) —
  Purchases of redeemable noncontrolling interests (165) (280) (730) 115

  Purchases of investments (17,373) (27,308) (18,314)
  Sales of investments 9,288 18,514 7,307
  Maturities of investments 8,446 9,319 9,230
  Cash paid for acquisitions and other transactions, net of cash assumed (4,509) (13,408) (10,136)
> Purchases of property, equipment and capitalized software (3,622) (3,499) (3,386)
  Loans to care providers - cyberattack — (9,033) —
  Repayments of care provider loans - cyberattack 1,680 4,514 —

  Interest expense — — — — — — (3,906) (3,906)
  Loss on sale of subsidiary and subsidiaries held for sale (8,310) — — — — — — (8,310)
  Earnings before income taxes $ 7,274 $ 7,770 $ 3,097 $ 5,836 $ — $ 16,703 $ (3,906) $ 20,071
  Total assets $ 119,009 $ 96,472 $ 34,452 $ 59,086 $ — $ 190,010 $ (10,741) $ 298,278
> Purchases of property, equipment and capitalized software 781 1,008 1,291 419 — 2,718 — 3,499
  Depreciation and amortization 889 1,123 1,294 793 — 3,210 — 4,099
  2023
```

## H-2611-078  (generated)

**Q:** What was the dollar change in Lowe's's cash and cash equivalents between FY2022 and FY2023?

**Expected outcome:** answer

**Expected value:** $215.0 million (215,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LOW cash_and_equivalents FY2022** (period ending 2022-01-28): $1,133.0 million (1,133,000,000)
  - filing: 10-K 0000060667-23-000034 -> https://www.sec.gov/Archives/edgar/data/60667/000006066723000034/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except par value)
  February 3, 2023 January 28, 2022
  Assets
  Current assets:
> Cash and cash equivalents $ 1,348 $ 1,133
  Short-term investments 384 271
  Merchandise inventory – net 18,532 17,605

  Other – net (5) (6) (38)
  Net cash used in financing activities (7,049) (12,016) (5,191)
  Effect of exchange rate changes on cash (16) (8) 10
  Net increase/(decrease) in cash and cash equivalents 215 (3,557) 3,974
> Cash and cash equivalents, beginning of year 1,133 4,690 716
  Cash and cash equivalents, end of year $ 1,348 $ 1,133 $ 4,690 See accompanying notes to consolidated financial statements.
  41

  Net cash used in financing activities (7,049) (12,016) (5,191)
  Effect of exchange rate changes on cash (16) (8) 10
  Net increase/(decrease) in cash and cash equivalents 215 (3,557) 3,974
  Cash and cash equivalents, beginning of year 1,133 4,690 716
> Cash and cash equivalents, end of year $ 1,348 $ 1,133 $ 4,690 See accompanying notes to consolidated financial statements.
  41
  Table of Contents
```
- **LOW cash_and_equivalents FY2023** (period ending 2023-02-03): $1,348.0 million (1,348,000,000)
  - filing: 10-K 0000060667-24-000033 -> https://www.sec.gov/Archives/edgar/data/60667/000006066724000033/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (In millions, except par value)
  February 2, 2024 February 3, 2023
  Assets
  Current assets:
> Cash and cash equivalents $ 921 $ 1,348
  Short-term investments 307 384
  Merchandise inventory – net 16,894 18,532

  Other – net (21) (5) (6)
  Net cash used in financing activities (6,666) (7,049) (12,016)
  Effect of exchange rate changes on cash — (16) (8)
  Net (decrease)/increase in cash and cash equivalents (427) 215 (3,557)
> Cash and cash equivalents, beginning of year 1,348 1,133 4,690
  Cash and cash equivalents, end of year $ 921 $ 1,348 $ 1,133 See accompanying notes to consolidated financial statements.
  42

  Net cash used in financing activities (6,666) (7,049) (12,016)
  Effect of exchange rate changes on cash — (16) (8)
  Net (decrease)/increase in cash and cash equivalents (427) 215 (3,557)
  Cash and cash equivalents, beginning of year 1,348 1,133 4,690
> Cash and cash equivalents, end of year $ 921 $ 1,348 $ 1,133 See accompanying notes to consolidated financial statements.
  42
  Table of Contents
```

## H-2611-079  (generated)

**Q:** What was the dollar change in Johnson & Johnson's cost of revenue between FY2021 and FY2022?

**Expected outcome:** answer

**Expected value:** $-5,025.0 million (-5,025,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **JNJ cost_of_revenue FY2021** (period ending 2021-01-03): $28,427.0 million (28,427,000,000)
  - filing: 10-K 0000200406-23-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040623000016/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  CONSOLIDATED STATEMENTS OF EARNINGS
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2022 2021 2020
  Sales to customers $ 94,943 93,775 82,584
> Cost of products sold 31,089 29,855 28,427
  Gross profit 63,854 63,920 54,157
  Selling, marketing and administrative expenses 24,765 24,659 22,084
```
- **JNJ cost_of_revenue FY2022** (period ending 2022-01-02): $23,402.0 million (23,402,000,000)
  - filing: 10-K 0000200406-24-000013 -> https://www.sec.gov/Archives/edgar/data/200406/000020040624000013/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Johnson & Johnson and subsidiaries consolidated statements of earnings
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2023 2022 2021
  Sales to customers $85,159 79,990 78,740
> Cost of products sold 26,553 24,596 23,402
  Gross profit 58,606 55,394 55,338
  Selling, marketing and administrative expenses 21,512 20,246 20,118
```

## H-2611-080  (generated)

**Q:** What was the dollar change in Eli Lilly's goodwill between FY2023 and FY2024?

**Expected outcome:** answer

**Expected value:** $830.3 million (830,300,000)  (tolerance {"kind": "relative", "rel": 0.005})

- **LLY goodwill FY2023** (period ending 2023-12-31): $4,939.7 million (4,939,700,000)
  - filing: 10-K 0000059478-25-000067 -> https://www.sec.gov/Archives/edgar/data/59478/000005947825000067/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Prepaid expenses 8,340.5 5,540.8
  Other current assets 111.4 149.5
  Total current assets 32,739.7 25,727.0
  Investments (Note 7) 3,215.9 3,052.2
> Goodwill (Note 8) 5,770.3 4,939.7
  Other intangibles, net (Note 8) 6,166.3 6,906.6
  Deferred tax assets (Note 14) 8,000.6 5,477.3
```
- **LLY goodwill FY2024** (period ending 2024-12-31): $5,770.0 million (5,770,000,000)
  - filing: 10-K 0000059478-26-000013 -> https://www.sec.gov/Archives/edgar/data/59478/000005947826000013/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other current assets 147 266
  Total current assets 55,629 32,740
  Noncurrent Assets
  Investments 2,802 3,216
> Goodwill 5,898 5,770
  Other intangibles, net 6,521 6,166
  Deferred tax assets 9,959 8,001
```

## H-2611-081  (generated)

**Q:** By what percentage did ConocoPhillips's diluted earnings per share change from fiscal 2020 to fiscal 2021?

**Expected outcome:** not_meaningful

- **COP eps_diluted FY2020** (period ending 2020-12-31): -2.51 USD/shares
  - filing: 10-K 0001163165-23-000006 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316523000006/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net income (loss) 18,680 8,079 (2,655)
  Less: net income attributable to noncontrolling interests — — (46)
  Net Income (Loss) Attributable to ConocoPhillips $ 18,680 8,079 (2,701)
  Net Income (Loss) Attributable to ConocoPhillips Per Share of Common Stock (dollars)
> Basic $ 14.62 6.09 (2.51)
  Diluted 14.57 6.07 (2.51)
  Average Common Shares Outstanding (in thousands)

  Less: net income attributable to noncontrolling interests — — (46)
  Net Income (Loss) Attributable to ConocoPhillips $ 18,680 8,079 (2,701)
  Net Income (Loss) Attributable to ConocoPhillips Per Share of Common Stock (dollars)
  Basic $ 14.62 6.09 (2.51)
> Diluted 14.57 6.07 (2.51)
  Average Common Shares Outstanding (in thousands)
  Basic 1,274,028 1,324,194 1,078,030

  Total Revenues and Other Income $ 19,256 3,762 1,685 24,703
  Income (loss) before income taxes (3,140) 787 (247) (2,600)
  Net Income (Loss) attributable to ConocoPhillips (2,701) 498 (189) (2,392)
  Earnings per share:
> Basic net loss $ (2.51) (1.75)
  Diluted net loss (2.51) (1.75)
  The unaudited supplemental pro forma financial information is presented for illustration purposes only and is not necessarily indicative of the operating results that would have occurred had the transactions been complet
```
- **COP eps_diluted FY2021** (period ending 2021-12-31): 6.07 USD/shares
  - filing: 10-K 0001163165-24-000010 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316524000010/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income tax provision (benefit) 5,331 9,548 4,633
  Net Income (Loss) $ 10,957 18,680 8,079
  Net Income (Loss) Per Share of Common Stock (dollars)
  Basic $ 9.08 14.62 6.09
> Diluted 9.06 14.57 6.07
  Average Common Shares Outstanding (in thousands)
  Basic 1,202,757 1,274,028 1,324,194

  Income (loss) before income taxes 12,712 1,201 13,913
  Net Income (Loss) 8,079 920 8,999
  Earnings per share:
  Basic net income (loss) $ 6.09 6.78
> Diluted net income (loss) 6.07 6.76
  The unaudited supplemental pro forma financial information is presented for illustration purposes only and is not necessarily indicative of the operating results that would have occurred had the transaction been complete
  Assets Sold

  Average common shares outstanding (in Millions) 1,203 1,274 1,324
  Add: Dilutive impact of options and unvested
  non-participating RSU/PSUs 3 4 4
  Average diluted shares outstanding (in Millions) 1,206 1,278 1,328
> Net Income (Loss) Per Share of Common Stock $ 9.06 14.57 6.07
  ConocoPhillips 2023 10-K
  130
```

## H-2611-082  (generated)

**Q:** By what percentage did Palo Alto Networks's net income attributable to the company change from fiscal 2021 to fiscal 2022?

**Expected outcome:** not_meaningful

- **PANW net_income FY2021** (period ending 2021-07-31): $-498.9 million (-498,900,000)
  - filing: 10-K 0001327567-23-000024 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756723000024/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Interest expense (27.2) (0.4) % (27.4) (0.5) % (163.3) (3.8) %
  Other income, net 206.2 3.0 % 9.0 0.1 % 2.4 — %
  Income (loss) before income taxes 566.3 8.2 % (207.2) (3.8) % (465.0) (10.9) %
  Provision for income taxes 126.6 1.8 % 59.8 1.1 % 33.9 0.8 %
> Net income (loss) $ 439.7 6.4 % $ (267.0) (4.9) % $ (498.9) (11.7) %
  (1)Includes share-based compensation as follows:
  Year Ended July 31,

  Interest expense (27.2) (27.4) (163.3)
  Other income, net 206.2 9.0 2.4
  Income (loss) before income taxes 566.3 (207.2) (465.0)
  Provision for income taxes 126.6 59.8 33.9
> Net income (loss) $ 439.7 $ (267.0) $ (498.9)
  Net income (loss) per share, basic $ 1.45 $ (0.90) $ (1.73)
  Net income (loss) per share, diluted $ 1.28 $ (0.90) $ (1.73)

  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME (LOSS)
  (In millions)
  Year Ended July 31,
  2023 2022 2021
> Net income (loss) $ 439.7 $ (267.0) $ (498.9)
  Other comprehensive income (loss), net of tax:
  Change in unrealized gains (losses) on investments (13.0) (25.0) (3.0)
```
- **PANW net_income FY2022** (period ending 2022-07-31): $-267.0 million (-267,000,000)
  - filing: 10-K 0001327567-24-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756724000029/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing

## H-2611-083  (generated)

**Q:** By what percentage did Palo Alto Networks's net income attributable to the company change from fiscal 2022 to fiscal 2023?

**Expected outcome:** not_meaningful

- **PANW net_income FY2022** (period ending 2022-07-31): $-267.0 million (-267,000,000)
  - filing: 10-K 0001327567-24-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756724000029/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing
- **PANW net_income FY2023** (period ending 2023-07-31): $439.7 million (439,700,000)
  - filing: 10-K 0001327567-25-000027 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756725000027/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Interest expense (3.0) — % (8.3) (0.1) % (27.2) (0.4) %
  Other income, net 355.8 3.8 % 312.7 3.9 % 206.2 3.0 %
  Income before income taxes 1,595.7 17.3 % 988.3 12.3 % 566.3 8.2 %
  Provision for (benefit from) income taxes 461.8 5.0 % (1,589.3) (19.8) % 126.6 1.8 %
> Net income $ 1,133.9 12.3 % $ 2,577.6 32.1 % $ 439.7 6.4 %
  (1)Includes share-based compensation as follows:
  Year Ended July 31,

  Interest expense (3.0) (8.3) (27.2)
  Other income, net 355.8 312.7 206.2
  Income before income taxes 1,595.7 988.3 566.3
  Provision for (benefit from) income taxes 461.8 (1,589.3) 126.6
> Net income $ 1,133.9 $ 2,577.6 $ 439.7
  Net income per share, basic $ 1.71 $ 4.04 $ 0.73
  Net income per share, diluted $ 1.60 $ 3.64 $ 0.64

  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (In millions)
  Year Ended July 31,
  2025 2024 2023
> Net income $ 1,133.9 $ 2,577.6 $ 439.7
  Other comprehensive income, net of tax:
  Change in unrealized gains (losses) on investments 18.5 48.2 (13.0)
```

## H-2611-084  (generated)

**Q:** By what percentage did 3M's operating income change from fiscal 2023 to fiscal 2024?

**Expected outcome:** not_meaningful

- **MMM operating_income FY2023** (period ending 2023-12-31): $-10,689.0 million (-10,689,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Adjustments for special items:
  Manufactured PFAS products (1,289) 205
  Adjusted amounts (non-GAAP measures) $ 7,212 $ 1,517 21.0 %
  Total Company
> GAAP amounts $ 24,610 $ (10,689) (43.4) % $ (11,271) $ (2,867) 25.4 % $ (8,402) $ (15.17)
  Adjustments for special items:
  Net costs for significant litigation — 14,869 15,245 3,615 11,630 21.00

  Selling, general and administrative expenses 3,997 4,221 19,198
  Research, development and related expenses 1,169 1,085 1,154
  Loss (gain) on business divestitures 162 — (36)
  Total operating expenses 20,319 19,753 35,299
> Operating income (loss) 4,629 4,822 (10,689)
  Other expense (income), net 416 3 582
  Income (loss) from continuing operations before income taxes 4,213 4,819 (11,271)

  Gain (loss) on business divestitures (162) — 36
  Russia exit (charges) benefits — — 18
  Transformation costs (69) — —
  Total Corporate and Other (639) (179) (15,229)
> Total Company operating income 4,629 4,822 (10,689)
  Other expense/(income), net 416 3 582
  Income from continuing operations before income taxes $ 4,213 $ 4,819 $ (11,271)
```
- **MMM operating_income FY2024** (period ending 2024-12-31): $4,822.0 million (4,822,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Adjustments for special items:
  Manufactured PFAS products (945) 144
  Adjusted amounts (non-GAAP measures) $ 7,435 $ 1,722 23.2 %
  Total Company
> GAAP amounts $ 24,575 $ 4,822 19.6 % $ 4,819 $ 804 16.7 % $ 4,009 $ 7.26
  Adjustments for special items:
  Net costs for significant litigation — 81 800 68 732 1.32

  Selling, general and administrative expenses 3,997 4,221 19,198
  Research, development and related expenses 1,169 1,085 1,154
  Loss (gain) on business divestitures 162 — (36)
  Total operating expenses 20,319 19,753 35,299
> Operating income (loss) 4,629 4,822 (10,689)
  Other expense (income), net 416 3 582
  Income (loss) from continuing operations before income taxes 4,213 4,819 (11,271)

  Gain (loss) on business divestitures (162) — 36
  Russia exit (charges) benefits — — 18
  Transformation costs (69) — —
  Total Corporate and Other (639) (179) (15,229)
> Total Company operating income 4,629 4,822 (10,689)
  Other expense/(income), net 416 3 582
  Income from continuing operations before income taxes $ 4,213 $ 4,819 $ (11,271)
```

## H-2611-085  (generated)

**Q:** By what percentage did Palo Alto Networks's operating income change from fiscal 2021 to fiscal 2022?

**Expected outcome:** not_meaningful

- **PANW operating_income FY2021** (period ending 2021-07-31): $-304.1 million (-304,100,000)
  - filing: 10-K 0001327567-23-000024 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756723000024/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (dollars in millions)
  Total revenue $ 6,892.7 $ 5,501.5 $ 4,256.1
  Total revenue year-over-year percentage increase 25.3 % 29.3 % 24.9 %
  Gross margin 72.3 % 68.8 % 70.0 %
> Operating income (loss) $ 387.3 $ (188.8) $ (304.1)
  Operating margin 5.6 % (3.4) % (7.1) %
  Billings $ 9,194.4 $ 7,471.5 $ 5,452.2

  Research and development 1,604.0 23.3 % 1,417.7 25.8 % 1,140.4 26.8 %
  Sales and marketing 2,544.0 36.9 % 2,148.9 39.0 % 1,753.8 41.1 %
  General and administrative 447.7 6.5 % 405.0 7.4 % 391.1 9.2 %
  Total operating expenses(1) 4,595.7 66.7 % 3,971.6 72.2 % 3,285.3 77.1 %
> Operating income (loss) 387.3 5.6 % (188.8) (3.4) % (304.1) (7.1) %
  Interest expense (27.2) (0.4) % (27.4) (0.5) % (163.3) (3.8) %
  Other income, net 206.2 3.0 % 9.0 0.1 % 2.4 — %

  Research and development 1,604.0 1,417.7 1,140.4
  Sales and marketing 2,544.0 2,148.9 1,753.8
  General and administrative 447.7 405.0 391.1
  Total operating expenses 4,595.7 3,971.6 3,285.3
> Operating income (loss) 387.3 (188.8) (304.1)
  Interest expense (27.2) (27.4) (163.3)
  Other income, net 206.2 9.0 2.4
```
- **PANW operating_income FY2022** (period ending 2022-07-31): $-188.8 million (-188,800,000)
  - filing: 10-K 0001327567-24-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756724000029/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (dollars in millions)
  Total revenue $ 8,027.5 $ 6,892.7 $ 5,501.5
  Total revenue year-over-year percentage increase 16.5 % 25.3 % 29.3 %
  Gross margin 74.3 % 72.3 % 68.8 %
> Operating income (loss) $ 683.9 $ 387.3 $ (188.8)
  Operating margin 8.5 % 5.6 % (3.4) %
  Billings $ 10,208.1 $ 9,194.4 $ 7,471.5

  Research and development 1,809.4 22.5 % 1,604.0 23.3 % 1,417.7 25.8 %
  Sales and marketing 2,794.5 34.8 % 2,544.0 36.9 % 2,148.9 39.0 %
  General and administrative 680.5 8.5 % 447.7 6.5 % 405.0 7.4 %
  Total operating expenses(1) 5,284.4 65.8 % 4,595.7 66.7 % 3,971.6 72.2 %
> Operating income (loss) 683.9 8.5 % 387.3 5.6 % (188.8) (3.4) %
  Interest expense (8.3) (0.1) % (27.2) (0.4) % (27.4) (0.5) %
  Other income, net 312.7 3.9 % 206.2 3.0 % 9.0 0.1 %

  Research and development 1,809.4 1,604.0 1,417.7
  Sales and marketing 2,794.5 2,544.0 2,148.9
  General and administrative 680.5 447.7 405.0
  Total operating expenses 5,284.4 4,595.7 3,971.6
> Operating income (loss) 683.9 387.3 (188.8)
  Interest expense (8.3) (27.2) (27.4)
  Other income, net 312.7 206.2 9.0
```

## H-2611-086  (generated)

**Q:** By what percentage did AT&T's diluted earnings per share change from fiscal 2022 to fiscal 2023?

**Expected outcome:** not_meaningful

- **T eps_diluted FY2022** (period ending 2022-12-31): -1.13 USD/shares
  - filing: 10-K 0000732717-25-000013 -> https://www.sec.gov/Archives/edgar/data/732717/000073271725000013/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Less: Preferred Stock Dividends (202) (208) (203)
  Net Income (Loss) Attributable to Common Stock $ 10,746 $ 14,192 $ (8,727)
  Basic Earnings (Loss) Per Share from continuing operations $ 1.49 $ 1.97 $ (1.10)
  Basic Loss Per Share from discontinued operations $ — $ — $ (0.03)
> Basic Earnings (Loss) Per Share Attributable to Common Stock $ 1.49 $ 1.97 $ (1.13)
  Diluted Earnings (Loss) Per Share from continuing operations $ 1.49 $ 1.97 $ (1.10)
  Diluted Loss Per Share from discontinued operations $ — $ — $ (0.03)

  Basic Loss Per Share from discontinued operations $ — $ — $ (0.03)
  Basic Earnings (Loss) Per Share Attributable to Common Stock $ 1.49 $ 1.97 $ (1.13)
  Diluted Earnings (Loss) Per Share from continuing operations $ 1.49 $ 1.97 $ (1.10)
  Diluted Loss Per Share from discontinued operations $ — $ — $ (0.03)
> Diluted Earnings (Loss) Per Share Attributable to Common Stock $ 1.49 $ 1.97 $ (1.13)
  The accompanying notes are an integral part of the consolidated financial statements.
  41
```
- **T eps_diluted FY2023** (period ending 2023-12-31): 1.97 USD/shares
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Less: Net Income Attributable to Noncontrolling Interest (1,433) (1,305) (1,223)
  Net Income Attributable to AT&T $ 21,953 $ 10,948 $ 14,400
  Less: Preferred Stock Dividends and Redemption Gain (64) (202) (208)
  Net Income Attributable to Common Stock $ 21,889 $ 10,746 $ 14,192
> Basic Earnings Per Share Attributable to Common Stock $ 3.04 $ 1.49 $ 1.97
  Diluted Earnings Per Share Attributable to Common Stock $ 3.04 $ 1.49 $ 1.97
  The accompanying notes are an integral part of the consolidated financial statements.

  Net Income Attributable to AT&T $ 21,953 $ 10,948 $ 14,400
  Less: Preferred Stock Dividends and Redemption Gain (64) (202) (208)
  Net Income Attributable to Common Stock $ 21,889 $ 10,746 $ 14,192
  Basic Earnings Per Share Attributable to Common Stock $ 3.04 $ 1.49 $ 1.97
> Diluted Earnings Per Share Attributable to Common Stock $ 3.04 $ 1.49 $ 1.97
  The accompanying notes are an integral part of the consolidated financial statements.
  42
```

## H-2611-087  (generated)

**Q:** By what percentage did AT&T's net income attributable to the company change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -142.4480852547184 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **T net_income FY2021** (period ending 2021-12-31): $20,081.0 million (20,081,000,000)
  - filing: 10-K 0000732717-24-000009 -> https://www.sec.gov/Archives/edgar/data/732717/000073271724000009/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (Loss) from Continuing Operations 15,623 (6,874) 23,776
  Loss from discontinued operations, net of tax — (181) (2,297)
  Net Income (Loss) 15,623 (7,055) 21,479
  Less: Net Income Attributable to Noncontrolling Interest (1,223) (1,469) (1,398)
> Net Income (Loss) Attributable to AT&T $ 14,400 $ (8,524) $ 20,081
  Less: Preferred Stock Dividends (208) (203) (207)
  Net Income (Loss) Attributable to Common Stock $ 14,192 $ (8,727) $ 19,874

  interests held by noncontrolling owners (407) 663 —
  Balance at end of year $ 114,519 $ 123,610 $ 130,112
  Retained (Deficit) Earnings
  Balance at beginning of year $ (19,415) $ 42,350 $ 37,457
> Net income (loss) attributable to AT&T 14,400 (8,524) 20,081
  Distribution of WarnerMedia — (45,041) —
  Preferred stock dividends — (207) (224)
```
- **T net_income FY2022** (period ending 2022-12-31): $-8,524.0 million (-8,524,000,000)
  - filing: 10-K 0000732717-25-000013 -> https://www.sec.gov/Archives/edgar/data/732717/000073271725000013/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income (Loss) from Continuing Operations 12,253 15,623 (6,874)
  Loss from discontinued operations, net of tax — — (181)
  Net Income (Loss) 12,253 15,623 (7,055)
  Less: Net Income Attributable to Noncontrolling Interest (1,305) (1,223) (1,469)
> Net Income (Loss) Attributable to AT&T $ 10,948 $ 14,400 $ (8,524)
  Less: Preferred Stock Dividends (202) (208) (203)
  Net Income (Loss) Attributable to Common Stock $ 10,746 $ 14,192 $ (8,727)

  interests held by noncontrolling owners (557) (407) 663
  Balance at end of year $ 109,108 $ 114,519 $ 123,610
  Retained Earnings (Deficit)
  Balance at beginning of year $ (5,015) $ (19,415) $ 42,350
> Net income (loss) attributable to AT&T 10,948 14,400 (8,524)
  Distribution of WarnerMedia — — (45,041)
  Preferred stock dividends (71) — (207)
```

## H-2611-088  (generated)

**Q:** By what percentage did Intuitive Surgical's income tax expense change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** 29.289325007433835 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG income_tax_expense FY2024** (period ending 2024-12-31): $336.3 million (336,300,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Income tax expense $ 434.8 $ 336.3 $ 141.6 $ 98.5 29 % $ 194.7 138 %
  Effective income tax rate 13.1% 12.6% 7.2%
  Our higher effective tax rate for 2025 compared to 2024 was primarily due to lower tax rate benefits from federal research and development credits and excess tax benefits associated with employee equity plans, partially 

  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
  Interest and other income, net 365.9 324.9 192.1
  Income before taxes 3,311.4 2,673.8 1,958.9
> Income tax expense 434.8 336.3 141.6
  Net income 2,876.6 2,337.5 1,817.3
  Less: net income attributable to noncontrolling interest in joint venture 20.6 14.9 19.3

  Federal (34.4) (157.7) (122.4)
  State (14.8) (23.9) (25.1)
  Foreign 68.3 46.3 (133.3)
  Total deferred income tax expense (benefit) 19.1 (135.3) (280.8)
> Total income tax expense $ 434.8 $ 336.3 $ 141.6
  On July 4, 2025, OBBBA was enacted, introducing amendments to U.S. tax laws with various effective dates from 2025 to 2027. The changes introduced by OBBBA did not have a material impact on the Company's effective tax ra
  The Company's provision for income taxes for 2023 reflected Swiss tax benefits of $92.3 million, net of a $67.3 million valuation allowance, related to certain tax assets recorded by our Swiss entity. In addition, a one-
```
- **ISRG income_tax_expense FY2025** (period ending 2025-12-31): $434.8 million (434,800,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Income tax expense $ 434.8 $ 336.3 $ 141.6 $ 98.5 29 % $ 194.7 138 %
  Effective income tax rate 13.1% 12.6% 7.2%
  Our higher effective tax rate for 2025 compared to 2024 was primarily due to lower tax rate benefits from federal research and development credits and excess tax benefits associated with employee equity plans, partially 

  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
  Interest and other income, net 365.9 324.9 192.1
  Income before taxes 3,311.4 2,673.8 1,958.9
> Income tax expense 434.8 336.3 141.6
  Net income 2,876.6 2,337.5 1,817.3
  Less: net income attributable to noncontrolling interest in joint venture 20.6 14.9 19.3

  Federal (34.4) (157.7) (122.4)
  State (14.8) (23.9) (25.1)
  Foreign 68.3 46.3 (133.3)
  Total deferred income tax expense (benefit) 19.1 (135.3) (280.8)
> Total income tax expense $ 434.8 $ 336.3 $ 141.6
  On July 4, 2025, OBBBA was enacted, introducing amendments to U.S. tax laws with various effective dates from 2025 to 2027. The changes introduced by OBBBA did not have a material impact on the Company's effective tax ra
  The Company's provision for income taxes for 2023 reflected Swiss tax benefits of $92.3 million, net of a $67.3 million valuation allowance, related to certain tax assets recorded by our Swiss entity. In addition, a one-
```

## H-2611-089  (generated)

**Q:** By what percentage did Meta Platforms's net income attributable to the company change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** 57.67378955910198 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **META net_income FY2019** (period ending 2019-12-31): $18,485.0 million (18,485,000,000)
  - filing: 10-K 0001326801-22-000018 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680122000018/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income from operations 46,753 32,671 23,986
  Interest and other income, net 531 509 826
  Income before provision for income taxes 47,284 33,180 24,812
  Provision for income taxes 7,914 4,034 6,327
> Net income $ 39,370 $ 29,146 $ 18,485
  The following table sets forth our consolidated statements of income data (as a percentage of revenue)(1):
  Year Ended December 31,

  Income from operations 46,753 32,671 23,986
  Interest and other income, net 531 509 826
  Income before provision for income taxes 47,284 33,180 24,812
  Provision for income taxes 7,914 4,034 6,327
> Net income $ 39,370 $ 29,146 $ 18,485
  Earnings per share attributable to Class A and Class B common stockholders:
  Basic $ 13.99 $ 10.22 $ 6.48

  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (In millions)
  Year Ended December 31,
  2021 2020 2019
> Net income $ 39,370 $ 29,146 $ 18,485
  Other comprehensive income (loss):
  Change in foreign currency translation adjustment, net of tax (1,116) 1,056 (151)
```
- **META net_income FY2020** (period ending 2020-12-31): $29,146.0 million (29,146,000,000)
  - filing: 10-K 0001326801-23-000013 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680123000013/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income from operations 28,944 46,753 32,671
  Interest and other income (expense), net (125) 531 509
  Income before provision for income taxes 28,819 47,284 33,180
  Provision for income taxes 5,619 7,914 4,034
> Net income $ 23,200 $ 39,370 $ 29,146
  The following table sets forth our consolidated statements of income data (as a percentage of revenue)(1):
  Year Ended December 31,

  Income from operations 28,944 46,753 32,671
  Interest and other income (expense), net (125) 531 509
  Income before provision for income taxes 28,819 47,284 33,180
  Provision for income taxes 5,619 7,914 4,034
> Net income $ 23,200 $ 39,370 $ 29,146
  Earnings per share attributable to Class A and Class B common stockholders:
  Basic $ 8.63 $ 13.99 $ 10.22

  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (In millions)
  Year Ended December 31,
  2022 2021 2020
> Net income $ 23,200 $ 39,370 $ 29,146
  Other comprehensive income (loss):
  Change in foreign currency translation adjustment, net of tax (1,184) (1,116) 1,056
```

## H-2611-090  (generated)

**Q:** By what percentage did Mondelēz International's diluted earnings per share change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -35.526315789473685 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ eps_diluted FY2021** (period ending 2021-12-31): 3.04 USD/shares
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %
  Net earnings attributable to
  Mondelēz International 2,717 4,300 (1,583) (36.8) %
  Diluted earnings per share attributable to
> Mondelēz International 1.96 3.04 (1.08) (35.5) %
  Net Revenues
  Net revenues increased $2,776 million (9.7%) to $31,496 million in 2022, and Organic Net Revenue (1) increased $3,477 million (12.3%) to $31,664 million. Emerging markets net revenues increased 20.3% and emerging markets

  Net earnings attributable to Mondelēz International of $2,717 million decreased by $1,583 million (36.8%) in 2022. Diluted EPS attributable to Mondelēz International was $1.96 in 2022, down $1.08 (35.5%) from 2021. Adjus
  For the Years Ended
  December 31,
  2022 2021 $ Change % Change
> Diluted EPS attributable to Mondelēz International $ 1.96 $ 3.04 $ (1.08) (35.5) %
  Simplify to Grow Program (2) 0.07 0.17 (0.10)
  Intangible asset impairment charges (2) 0.05 0.02 0.03

  less: Noncontrolling interest earnings (9) (9) (14)
  Net earnings attributable to Mondelēz International $ 4,959 $ 2,717 $ 4,300
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 3.64 $ 1.97 $ 3.06
> Diluted earnings per share attributable to Mondelēz International $ 3.62 $ 1.96 $ 3.04
  See accompanying notes to the consolidated financial statements.
  65
```
- **MDLZ eps_diluted FY2022** (period ending 2022-12-31): 1.96 USD/shares
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to
  Mondelēz International 4,959 2,717 2,242 82.5 %
  Diluted earnings per share attributable to
> Mondelēz International 3.62 1.96 1.66 84.7 %
  Net Revenues
  Net revenues increased $4,520 million (14.4%) to $36,016 million in 2023, and Organic Net Revenue (1) increased $4,572 million (14.7%) to $35,570 million. Emerging markets net revenues increased 15.0% and emerging market

  Net earnings attributable to Mondelēz International of $4,959 million increased by $2,242 million (82.5%) in 2023. Diluted EPS attributable to Mondelēz International was $3.62 in 2023, up $1.66 (84.7%) from 2022. Adjuste
  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
> Diluted EPS attributable to Mondelēz International $ 3.62 $ 1.96 $ 1.66 84.7 %
  Simplify to Grow Program (2) 0.08 0.07 0.01
  Intangible asset impairment charges (2) 0.01 0.05 (0.04)

  less: Noncontrolling interest earnings (12) (9) (9)
  Net earnings attributable to Mondelēz International $ 4,611 $ 4,959 $ 2,717
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 3.44 $ 3.64 $ 1.97
> Diluted earnings per share attributable to Mondelēz International $ 3.42 $ 3.62 $ 1.96
  See accompanying notes to the consolidated financial statements.
  68
```

## H-2611-091  (generated)

**Q:** By what percentage did Mondelēz International's total stockholders' equity change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -4.902897166507482 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ stockholders_equity FY2021** (period ending 2021-12-31): $28,269.0 million (28,269,000,000)
  - filing: 10-K 0001103982-23-000006 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398223000006/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Retained earnings 31,481 30,806
  Accumulated other comprehensive losses (10,947) (10,624)
  Treasury stock, at cost (630,646,687 shares at December 31, 2022 and
  604,907,239 shares at December 31, 2021) (25,794) (24,010)
> Total Mondelēz International Shareholders' Equity 26,883 28,269
  Noncontrolling interest 37 54
  TOTAL EQUITY 26,920 28,323
```
- **MDLZ stockholders_equity FY2022** (period ending 2022-12-31): $26,883.0 million (26,883,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Retained earnings 34,236 31,481
  Accumulated other comprehensive losses (10,946) (10,947)
  Treasury stock, at cost (648,055,073 shares at December 31, 2023 and
  630,646,687 shares at December 31, 2022) (27,174) (25,794)
> Total Mondelēz International Shareholders' Equity 28,332 26,883
  Noncontrolling interest 34 37
  TOTAL EQUITY 28,366 26,920
```

## H-2611-092  (generated)

**Q:** By what percentage did Danaher's stock-based compensation expense change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** 17.61006289308176 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **DHR share_based_compensation FY2019** (period ending 2019-12-31): $159.0 million (159,000,000)
  - filing: 10-K 0000313616-22-000061 -> https://www.sec.gov/Archives/edgar/data/313616/000031361622000061/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Noncash items:
  Depreciation 718 637 564
  Amortization of intangible assets 1,450 1,138 625
  Amortization of acquisition-related inventory fair value step-up 59 457 —
> Stock-based compensation expense 218 187 159
  Contract settlement expense 542 — —
  Pretax loss on early extinguishment of borrowings 96 26 7

  Pretax compensation expense 89 73 62
  Income tax benefit (18) (15) (13)
  Stock option expense, net of income taxes 71 58 49
  Total stock-based compensation:
> Pretax compensation expense 218 187 159
  Income tax benefit (44) (39) (33)
  Total stock-based compensation expense, net of income taxes $ 174 $ 148 $ 126
```
- **DHR share_based_compensation FY2020** (period ending 2020-12-31): $187.0 million (187,000,000)
  - filing: 10-K 0000313616-23-000087 -> https://www.sec.gov/Archives/edgar/data/313616/000031361623000087/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Noncash items:
  Depreciation 738 718 637
  Amortization of intangible assets 1,484 1,450 1,138
  Amortization of acquisition-related inventory fair value step-up — 59 457
> Stock-based compensation expense 336 218 187
  Contract settlement expense — 542 —
  Pretax loss on early extinguishment of borrowings — 96 26

  Pretax compensation expense 141 89 73
  Income tax benefit (28) (18) (15)
  Stock option expense, net of income taxes 113 71 58
  Total stock-based compensation:
> Pretax compensation expense 336 218 187
  Income tax benefit (68) (44) (39)
  Total stock-based compensation expense, net of income taxes $ 268 $ 174 $ 148
```

## H-2611-093  (generated)

**Q:** By what percentage did Danaher's revenue change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** 24.415163865780805 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **DHR revenue FY2019** (period ending 2019-12-31): $17,911.0 million (17,911,000,000)
  - filing: 10-K 0000313616-22-000061 -> https://www.sec.gov/Archives/edgar/data/313616/000031361622000061/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2021 2020 2019
  Life Sciences $ 14,958 $ 10,576 $ 6,951
  Diagnostics 9,844 7,403 6,561
  Environmental & Applied Solutions 4,651 4,305 4,399
> Total $ 29,453 $ 22,284 $ 17,911
  For information regarding the Company's sales by geographical region, refer to Note 5 to the Consolidated Financial Statements.
  LIFE SCIENCES

  •Incremental year-over-year costs associated with sales, service and marketing growth investments and incremental year-over-year material and labor costs, net of higher 2021 core sales volumes, incremental year-over-year
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2021 2020 2019
> Sales $ 29,453 $ 22,284 $ 17,911
  Cost of sales (11,501) (9,809) (7,927)
  Gross profit $ 17,952 $ 12,475 $ 9,984

  The year-over-year increase in gross profit margin during 2021 as compared with 2020 was due primarily to higher year-over-year sales volumes, including sales volumes from recently acquired businesses and the impact of t
  OPERATING EXPENSES
  Year Ended December 31
  ($ in millions) 2021 2020 2019
> Sales $ 29,453 $ 22,284 $ 17,911
  Selling, general and administrative ("SG&A") expenses (8,198) (6,896) (5,589)
  Research and development ("R&D") expenses (1,742) (1,348) (1,126)
```
- **DHR revenue FY2020** (period ending 2020-12-31): $22,284.0 million (22,284,000,000)
  - filing: 10-K 0000313616-23-000087 -> https://www.sec.gov/Archives/edgar/data/313616/000031361623000087/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Biotechnology $ 8,758 $ 8,570 $ 5,276
  Life Sciences 7,036 6,388 5,300
  Diagnostics 10,849 9,844 7,403
  Environmental & Applied Solutions 4,828 4,651 4,305
> Total $ 31,471 $ 29,453 $ 22,284
  For information regarding the Company's sales by geographical region, refer to Note 5 to the Consolidated Financial Statements.
  BIOTECHNOLOGY

  Depreciation and amortization of intangible assets as a percentage of sales decreased in 2022 as compared with 2021 primarily as a result of the increase in sales.
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2022 2021 2020
> Sales $ 31,471 $ 29,453 $ 22,284
  Cost of sales (12,522) (11,501) (9,809)
  Gross profit $ 18,949 $ 17,952 $ 12,475

  Table of Contents
  OPERATING EXPENSES
  Year Ended December 31
  ($ in millions) 2022 2021 2020
> Sales $ 31,471 $ 29,453 $ 22,284
  Selling, general and administrative ("SG&A") expenses (8,516) (8,198) (6,896)
  Research and development ("R&D") expenses (1,745) (1,742) (1,348)
```

## H-2611-094  (generated)

**Q:** By what percentage did Mondelēz International's stock-based compensation expense change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 0.684931506849315 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ share_based_compensation FY2023** (period ending 2023-12-31): $146.0 million (146,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  CASH PROVIDED BY/(USED IN) OPERATING ACTIVITIES
  Net earnings $ 2,466 $ 4,623 $ 4,968
  Adjustments to reconcile net earnings to operating cash flows:
  Depreciation and amortization 1,358 1,302 1,215
> Stock-based compensation expense 114 147 146
  Deferred income tax provision/(benefit) 16 257 (37)
  Asset impairments and accelerated depreciation 85 267 128

  For the Years Ended December 31,
  2025 2024 2023
  (in millions)
  Depreciation expense (2):
> Latin America $ 146 $ 151 $ 152
  AMEA 171 162 155
  Europe 315 275 241
```
- **MDLZ share_based_compensation FY2024** (period ending 2024-12-31): $147.0 million (147,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  CASH PROVIDED BY/(USED IN) OPERATING ACTIVITIES
  Net earnings $ 2,466 $ 4,623 $ 4,968
  Adjustments to reconcile net earnings to operating cash flows:
  Depreciation and amortization 1,358 1,302 1,215
> Stock-based compensation expense 114 147 146
  Deferred income tax provision/(benefit) 16 257 (37)
  Asset impairments and accelerated depreciation 85 267 128

  Changes in goodwill consisted of:
  Latin America AMEA Europe North America Total
  (in millions)
  Balance at December 31, 2023 $ 1,607 $ 3,065 $ 8,350 $ 10,874 $ 23,896
> Currency (291) (147) (508) (55) (1,001)
  Acquisition (1) — 122 — — 122
  Balance at December 31, 2024 $ 1,316 $ 3,040 $ 7,842 $ 10,819 $ 23,017

  Cross-currency swap contracts (609) 356 (330)
  Total $ (1,025) $ 394 $ (242)
  Amounts excluded from the assessment of hedge effectiveness (2)
  Foreign currency contracts $ 117 $ 7 $ 28
> Cross-currency swap contracts 147 179 120
  Total $ 264 $ 186 $ 148
  (1)Amounts recorded for unsettled and settled NIH derivative contracts are recorded within the cumulative translation adjustment section of other comprehensive earnings/(losses).
```

## H-2611-095  (generated)

**Q:** By what percentage did 3M's operating income change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** 15.98639455782313 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MMM operating_income FY2019** (period ending 2019-12-31): $6,174.0 million (6,174,000,000)
  - filing: 10-K 0000066740-22-000010 -> https://www.sec.gov/Archives/edgar/data/66740/000006674022000010/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Attributable to 3M Earnings Per
  Diluted Share Earnings per
  diluted share
  percent change
> Year ended December 31, 2019 GAAP $ 6,174 19.2 % $ 5,643 $ 1,114 19.7 % $ 4,517 $ 7.72
  Adjustments for special items:
  Significant litigation-related charges/benefits 762 762 172 590 1.01

  Selling, general and administrative expenses 7,197 6,929 7,029
  Research, development and related expenses 1,994 1,878 1,911
  Gain on sale of businesses — (389) (114)
  Total operating expenses 27,986 25,023 25,962
> Operating income 7,369 7,161 6,174
  Other expense (income), net 165 366 531
  Income before income taxes 7,204 6,795 5,643

  Gain/(loss) on sale of businesses — 389 114
  Divestiture-related restructuring actions — (55) —
  Other corporate expense - net (176) (226) (142)
  Total Corporate and Unallocated (176) 91 (790)
> Total Company operating income 7,369 7,161 6,174
  Other expense/(income), net 165 366 531
  Income before income taxes $ 7,204 $ 6,795 $ 5,643
```
- **MMM operating_income FY2020** (period ending 2020-12-31): $7,161.0 million (7,161,000,000)
  - filing: 10-K 0000066740-23-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674023000014/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  23
  Table of Contents
  Operating Income (Loss)
  (Dollars in millions, except per share amounts) Safety and Industrial Safety and Industrial Margin Transportation and Electronics Transportation and Electronics Margin Total Company Total Company Margin Income Before Tax
> Year ended December 31, 2020 GAAP $ 2,588 23.6% $ 1,701 20.2% $ 7,161 22.3 % $ 6,795 $ 1,337 19.7 % $ 5,449 $ 9.36
  Adjustments for special items:
  Net costs for significant litigation 205 — 353 353 136 217 0.37

  Research, development and related expenses 1,862 1,994 1,878
  Gain on business divestitures (2,724) — (389)
  Goodwill impairment expense 271 — —
  Total operating expenses 27,690 27,986 25,023
> Operating income 6,539 7,369 7,161
  Other expense (income), net 147 165 366
  Income before income taxes 6,392 7,204 6,795

  Russia exit charges (109) — —
  Total corporate special items 1,637 (214) 186
  Other corporate expense - net (118) 38 (95)
  Total Corporate and Unallocated 1,519 (176) 91
> Total Company operating income 6,539 7,369 7,161
  Other expense/(income), net 147 165 366
  Income before income taxes $ 6,392 $ 7,204 $ 6,795
```

## H-2611-096  (generated)

**Q:** By what percentage did Meta Platforms's income tax expense change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -28.999241849886275 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **META income_tax_expense FY2021** (period ending 2021-12-31): $7,914.0 million (7,914,000,000)
  - filing: 10-K 0001326801-24-000012 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680124000012/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total costs and expenses 88,151 87,665 71,176
  Income from operations 46,751 28,944 46,753
  Interest and other income (expense), net 677 (125) 531
  Income before provision for income taxes 47,428 28,819 47,284
> Provision for income taxes 8,330 5,619 7,914
  Net income $ 39,098 $ 23,200 $ 39,370
  The following table sets forth our consolidated statements of income data (as a percentage of revenue)(1):

  Provision for income taxes
  Year Ended December 31,
  2023 2022 2021 2023 vs 2022 % change 2022 vs 2021 % change
  (in millions, except percentages)
> Provision for income taxes $ 8,330 $ 5,619 $ 7,914 48 % (29) %
  Effective tax rate 18 % 19 % 17 %
  Our provision for income taxes in 2023 increased $2.71 billion, or 48%, compared to 2022, due to an increase in income before provision for income taxes.

  Total costs and expenses 88,151 87,665 71,176
  Income from operations 46,751 28,944 46,753
  Interest and other income (expense), net 677 (125) 531
  Income before provision for income taxes 47,428 28,819 47,284
> Provision for income taxes 8,330 5,619 7,914
  Net income $ 39,098 $ 23,200 $ 39,370
  Earnings per share attributable to Class A and Class B common stockholders:
```
- **META income_tax_expense FY2022** (period ending 2022-12-31): $5,619.0 million (5,619,000,000)
  - filing: 10-K 0001326801-25-000017 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680125000017/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total costs and expenses 95,121 88,151 87,665
  Income from operations 69,380 46,751 28,944
  Interest and other income (expense), net 1,283 677 (125)
  Income before provision for income taxes 70,663 47,428 28,819
> Provision for income taxes 8,303 8,330 5,619
  Net income $ 62,360 $ 39,098 $ 23,200
  The following table sets forth our consolidated statements of income data (as a percentage of revenue)(1):

  Provision for income taxes
  Year Ended December 31,
  2024 2023 2022 2024 vs 2023 % change 2023 vs 2022 % change
  (in millions, except percentages)
> Provision for income taxes $ 8,303 $ 8,330 $ 5,619 — % 48 %
  Effective tax rate 12 % 18 % 19 %
  Our provision for income taxes in 2024 decreased $27 million compared to 2023, due to a decrease in the effective tax rate, offset by an increase in income before provision for income taxes.

  Total costs and expenses 95,121 88,151 87,665
  Income from operations 69,380 46,751 28,944
  Interest and other income (expense), net 1,283 677 (125)
  Income before provision for income taxes 70,663 47,428 28,819
> Provision for income taxes 8,303 8,330 5,619
  Net income $ 62,360 $ 39,098 $ 23,200
  Earnings per share:
```

## H-2611-097  (generated)

**Q:** By what percentage did American Tower's long-term debt change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -10.565434795103167 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **AMT long_term_debt FY2021** (period ending 2021-12-31): $43,497.5 million (43,497,500,000)
  - filing: 10-K 0001053507-22-000017 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350722000017/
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
  We accrue distributions on unvested restricted stock units, which are payable upon vesting. The amount accrued for distributions payable related to unvested restricted stock units was $12.8 million and $12.6 million as o
  For more details on the cash distributions paid to our common stockholders during the year ended December 31, 2021, see note 15 to our consolidated financial statements included in this Annual Report.
  Material Cash Requirements—The following table summarizes material cash requirements from known contractual and other obligations as of December 31, 2021 (in millions):
  2022 2023 2024 2025 2026 Thereafter Total
> Debt obligations (1) $ 4,568.7 $ 4,512.7 $ 3,091.0 $ 8,134.5 $ 3,370.1 $ 19,820.5 $ 43,497.5
  Operating lease obligations (2) 1,125.9 1,071.7 1,028.0 969.4 919.9 6,935.4 12,050.3
  ______________

  2024 3,091.0
  2025 8,134.5
  2026 3,370.1
  Thereafter 19,820.5
> Total cash obligations 43,497.5
  Unamortized discounts, premiums and debt issuance costs and fair value adjustments, net (243.3)
  Balance as of December 31, 2021 $ 43,254.2
```
- **AMT long_term_debt FY2022** (period ending 2022-12-31): $38,901.8 million (38,901,800,000)
  - filing: 10-K 0001053507-23-000023 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350723000023/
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
  We accrue distributions on unvested restricted stock units, which are payable upon vesting. The amount accrued for distributions payable related to unvested restricted stock units was $17.0 million and $12.8 million as o
  For more details on the cash distributions paid to our common stockholders during the year ended December 31, 2022, see note 14 to our consolidated financial statements included in this Annual Report.
  Material Cash Requirements—The following table summarizes material cash requirements from known contractual and other obligations as of December 31, 2022 (in millions):
  2023 2024 2025 2026 2027 Thereafter Total
> Debt obligations (1) $ 4,514.2 $ 3,038.6 $ 7,501.3 $ 3,336.6 $ 5,969.2 $ 14,541.9 $ 38,901.8
  Operating lease obligations (2) 1,165.6 1,064.6 1,007.4 947.9 886.6 6,319.8 11,391.9
  ______________

  2025 7,501.3
  2026 3,336.6
  2027 5,969.2
  Thereafter 14,541.9
> Total cash obligations 38,901.8
  Unamortized discounts, premiums and debt issuance costs and fair value adjustments, net (231.6)
  Balance as of December 31, 2022 $ 38,670.2
```

## H-2611-098  (generated)

**Q:** By what percentage did Intuitive Surgical's net cash from operating activities change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 33.14588157459477 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG operating_cash_flow FY2023** (period ending 2023-12-31): $1,813.8 million (1,813,800,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  The following table summarizes our cash flows for the periods presented (in millions):
  Year Ended December 31,
  2025 2024 2023
  Net cash provided by (used in):
> Operating activities $ 3,030.5 $ 2,415.0 $ 1,813.8
  Investing activities 665.8 (3,272.8) (360.1)
  Financing activities (2,364.1) 150.9 (287.6)

  Accounts payable 57.9 (0.4) 41.7
  Accrued compensation and employee benefits 112.7 99.3 34.8
  Deferred revenue 75.2 31.2 53.4
  Other liabilities 34.1 108.3 (32.9)
> Net cash provided by operating activities 3,030.5 2,415.0 1,813.8
  Investing activities:
  Purchases of investments (1,215.9) (5,139.6) (2,207.4)
```
- **ISRG operating_cash_flow FY2024** (period ending 2024-12-31): $2,415.0 million (2,415,000,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing

## H-2611-099  (generated)

**Q:** By what percentage did Meta Platforms's research and development expense change from fiscal 2022 to fiscal 2023?

**Expected outcome:** answer

**Expected value:** 8.899767955175731 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **META research_and_development FY2022** (period ending 2022-12-31): $35,338.0 million (35,338,000,000)
  - filing: 10-K 0001326801-25-000017 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680125000017/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2024 2023 2022
  Revenue $ 164,501 $ 134,902 $ 116,609
  Costs and expenses:
  Cost of revenue 30,161 25,959 25,249
> Research and development 43,873 38,483 35,338
  Marketing and sales 11,347 12,301 15,262
  General and administrative 9,740 11,408 11,816

  Research and development
  Year Ended December 31,
  2024 2023 2022 2024 vs 2023 % change 2023 vs 2022 % change
  (in millions, except percentages)
> Research and development $ 43,873 $ 38,483 $ 35,338 14 % 9 %
  Percentage of revenue 27 % 29 % 30 %
  Research and development expenses in 2024 increased $5.39 billion, or 14%, compared to 2023. The increase was mostly due to higher employee compensation as well as infrastructure costs for research and development, parti

  2024 2023 2022
  Revenue $ 164,501 $ 134,902 $ 116,609
  Costs and expenses:
  Cost of revenue 30,161 25,959 25,249
> Research and development 43,873 38,483 35,338
  Marketing and sales 11,347 12,301 15,262
  General and administrative 9,740 11,408 11,816
```
- **META research_and_development FY2023** (period ending 2023-12-31): $38,483.0 million (38,483,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408

  Research and development
  Year Ended December 31,
  2025 2024 2023 2025 vs 2024 % change 2024 vs 2023 % change
  (in millions, except percentages)
> Research and development $ 57,372 $ 43,873 $ 38,483 31 % 14 %
  Percentage of revenue 29 % 27 % 29 %
  Research and development expenses in 2025 increased $13.50 billion, or 31%, compared to 2024. The increase was mostly due to higher employee compensation and infrastructure costs related to research and development, incl

  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
```

## H-2611-100  (generated)

**Q:** By what percentage did Intuitive Surgical's goodwill change from fiscal 2020 to fiscal 2021?

**Expected outcome:** answer

**Expected value:** 2.0493020493020495 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG goodwill FY2020** (period ending 2020-12-31): $336.7 million (336,700,000)
  - filing: 10-K 0001035267-23-000019 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526723000019/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Table of Contents
  Goodwill
  The following table summarizes the changes in the carrying amount of goodwill (in millions):
  Amount
> Balance as of December 31, 2020 $ 336.7
  Acquisition activity 8.0
  Translation and other (1.1)
```
- **ISRG goodwill FY2021** (period ending 2021-12-31): $343.6 million (343,600,000)
  - filing: 10-K 0001035267-24-000021 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526724000021/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  There were no material acquisitions in 2023, 2022, or 2021.
  Goodwill
  The following table summarizes the changes in the carrying amount of goodwill (in millions):
  Amount
> Balance as of December 31, 2021 $ 343.6
  Acquisition activity 6.5
  Translation and other (1.6)
```

## H-2611-101  (generated)

**Q:** By what percentage did AT&T's total assets change from fiscal 2022 to fiscal 2023?

**Expected outcome:** answer

**Expected value:** 1.0443015194127883 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **T total_assets FY2022** (period ending 2022-12-31): $402,853.0 million (402,853,000,000)
  - filing: 10-K 0000732717-24-000009 -> https://www.sec.gov/Archives/edgar/data/732717/000073271724000009/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other Intangible Assets – Net 5,283 5,354
  Investments in and Advances to Equity Affiliates 1,251 3,533
  Operating Lease Right-Of-Use Assets 20,905 21,814
  Other Assets 19,601 19,612
> Total Assets $ 407,060 $ 402,853
  Liabilities and Stockholders' Equity
  Current Liabilities

  Treasury stock (470,685,237 at December 31, 2023 and 493,156,816 at December 31, 2022, at cost) (16,128) (17,082)
  Accumulated other comprehensive income 2,300 2,766
  Noncontrolling interest 14,145 8,957
  Total stockholders' equity 117,442 106,457
> Total Liabilities and Stockholders' Equity $ 407,060 $ 402,853
  The accompanying notes are an integral part of the consolidated financial statements.
  45

  Expenditures
  Communications $ 504,006 $ — $ 16,876 $ 471,444 $ — $ 18,962
  Latin America 9,314 — 298 8,408 — 360
  Corporate and eliminations (106,260) 1,251 679 (76,999) 3,533 304
> Total $ 407,060 $ 1,251 $ 17,853 $ 402,853 $ 3,533 $ 19,626
  NOTE 5. REVENUE RECOGNITION
  We report our revenues net of sales taxes and record certain regulatory fees, primarily Universal Service Fund (USF) fees, on a net basis. No customer accounted for more than 10% of consolidated revenues in 2023, 2022 or
```
- **T total_assets FY2023** (period ending 2023-12-31): $407,060.0 million (407,060,000,000)
  - filing: 10-K 0000732717-25-000013 -> https://www.sec.gov/Archives/edgar/data/732717/000073271725000013/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other Intangible Assets – Net 5,255 5,283
  Investments in and Advances to Equity Affiliates 295 1,251
  Operating Lease Right-Of-Use Assets 20,909 20,905
  Other Assets 17,830 19,601
> Total Assets $ 394,795 $ 407,060
  Liabilities and Stockholders' Equity
  Current Liabilities

  Treasury stock (444,853,148 at December 31, 2024 and 470,685,237 at December 31, 2023, at cost) (15,023) (16,128)
  Accumulated other comprehensive income 795 2,300
  Noncontrolling interest 13,873 14,145
  Total stockholders' equity 118,245 117,442
> Total Liabilities and Stockholders' Equity $ 394,795 $ 407,060
  The accompanying notes are an integral part of the consolidated financial statements.
  43

  Expenditures
  Communications $ 481,757 $ — $ 19,335 $ 504,006 $ — $ 16,876
  Latin America 7,808 — 269 9,314 — 298
  Corporate and eliminations (94,770) 295 659 (106,260) 1,251 679
> Total $ 394,795 $ 295 $ 20,263 $ 407,060 $ 1,251 $ 17,853
  54
  AT&T Inc.
```

## H-2611-102  (generated)

**Q:** By what percentage did Palo Alto Networks's income tax expense change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** 382.1917808219178 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **PANW income_tax_expense FY2019** (period ending 2019-07-31): $7.3 million (7,300,000)
  - filing: 10-K 0001327567-21-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756721000029/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating loss (304.1) (7.1) % (179.0) (5.3) % (54.1) (1.9) %
  Interest expense (163.3) (3.8) % (88.7) (2.6) % (83.9) (2.9) %
  Other income, net 2.4 0.0 % 35.9 1.1 % 63.4 2.2 %
  Loss before income taxes (465.0) (10.9) % (231.8) (6.8) % (74.6) (2.6) %
> Provision for income taxes 33.9 0.8 % 35.2 1.0 % 7.3 0.2 %
  Net loss $ (498.9) (11.7) % $ (267.0) (7.8) % $ (81.9) (2.8) %
  ______________

  Year Ended July 31, Year Ended July 31,
  2021 2020 Change 2020 2019 Change
  Amount Amount Amount % Amount Amount Amount %
  (dollars in millions)
> Provision for income taxes $ 33.9 $ 35.2 $ (1.3) (3.7) % $ 35.2 $ 7.3 $ 27.9 382.2 %
  Effective tax rate (7.3) % (15.2) % (15.2) % (9.8) %
  We recorded an income tax provision for fiscal 2021. The provision for income taxes for fiscal 2021 was primarily due to income taxes in profitable foreign jurisdictions and withholding taxes. Our provision for income ta

  2021 2020 Change 2020 2019 Change
  Amount Amount Amount % Amount Amount Amount %
  (dollars in millions)
  Provision for income taxes $ 33.9 $ 35.2 $ (1.3) (3.7) % $ 35.2 $ 7.3 $ 27.9 382.2 %
> Effective tax rate (7.3) % (15.2) % (15.2) % (9.8) %
  We recorded an income tax provision for fiscal 2021. The provision for income taxes for fiscal 2021 was primarily due to income taxes in profitable foreign jurisdictions and withholding taxes. Our provision for income ta
  - 52 -
```
- **PANW income_tax_expense FY2020** (period ending 2020-07-31): $35.2 million (35,200,000)
  - filing: 10-K 0001327567-22-000028 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756722000028/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating loss (188.8) (3.4) % (304.1) (7.1) % (179.0) (5.3) %
  Interest expense (27.4) (0.5) % (163.3) (3.8) % (88.7) (2.6) %
  Other income, net 9.0 0.1 % 2.4 0.0 % 35.9 1.1 %
  Loss before income taxes (207.2) (3.8) % (465.0) (10.9) % (231.8) (6.8) %
> Provision for income taxes 59.8 1.1 % 33.9 0.8 % 35.2 1.0 %
  Net loss $ (267.0) (4.9) % $ (498.9) (11.7) % $ (267.0) (7.8) %
  ______________

  Year Ended July 31, Year Ended July 31,
  2022 2021 Change 2021 2020 Change
  Amount Amount Amount % Amount Amount Amount %
  (dollars in millions)
> Provision for income taxes $ 59.8 $ 33.9 $ 25.9 76.4 % $ 33.9 $ 35.2 $ (1.3) (3.7) %
  Effective tax rate (28.9) % (7.3) % (7.3) % (15.2) %
  We recorded an income tax provision for fiscal 2022. The provision for income taxes for fiscal 2022 was primarily due to income taxes in profitable foreign jurisdictions and withholding taxes. Our provision for income ta

  Operating loss (188.8) (304.1) (179.0)
  Interest expense (27.4) (163.3) (88.7)
  Other income, net 9.0 2.4 35.9
  Loss before income taxes (207.2) (465.0) (231.8)
> Provision for income taxes 59.8 33.9 35.2
  Net loss $ (267.0) $ (498.9) $ (267.0)
  Net loss per share, basic and diluted $ (2.71) $ (5.18) $ (2.76)
```

## H-2611-103  (generated)

**Q:** By what percentage did Johnson & Johnson's total liabilities change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -3.244158543577982 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **JNJ total_liabilities FY2021** (period ending 2021-01-03): $111,616.0 million (111,616,000,000)
  - filing: 10-K 0000200406-22-000022 -> https://www.sec.gov/Archives/edgar/data/200406/000020040622000022/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Deferred taxes on income (Note 8) 7,487 7,214
  Employee related obligations (Notes 9 and 10) 8,898 10,771
  Long-term taxes payable (Note 1) 5,713 6,559
  Other liabilities 10,686 11,944
> Total liabilities 107,995 111,616
  Commitments and Contingencies (Note 19)
  Shareholders' equity
```
- **JNJ total_liabilities FY2022** (period ending 2022-01-02): $107,995.0 million (107,995,000,000)
  - filing: 10-K 0000200406-23-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040623000016/
  - Metric: Total liabilities (balance sheet, at fiscal year end)
  - Also called: total liabilities, liabilities
  - Not the same as: LiabilitiesCurrent (current liabilities only)
  - Not the same as: LiabilitiesNoncurrent (noncurrent liabilities only)
  - Not the same as: LiabilitiesAndStockholdersEquity (includes equity)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Deferred taxes on income (Note 8) 6,374 7,487
  Employee related obligations (Notes 9 and 10) 6,767 8,898
  Long-term taxes payable (Note 1) 4,306 5,713
  Other liabilities 10,437 10,686
> Total liabilities 110,574 107,995
  Commitments and Contingencies (Note 19)
  Shareholders' equity
```

## H-2611-104  (generated)

**Q:** By what percentage did Danaher's total stockholders' equity change from fiscal 2022 to fiscal 2023?

**Expected outcome:** answer

**Expected value:** 6.796853160816261 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **DHR stockholders_equity FY2022** (period ending 2022-12-31): $50,082.0 million (50,082,000,000)
  - filing: 10-K 0000313616-24-000052 -> https://www.sec.gov/Archives/edgar/data/313616/000031361624000052/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock - $0.01 par value, 2.0 billion shares authorized; 880.5 million issued and 739.2 million outstanding as of December 31, 2023; 869.3 million issued and 728.3 million outstanding as of December 31, 2022 9 9
  Additional paid-in capital 14,151 12,072
  Retained earnings 41,074 39,205
  Accumulated other comprehensive income (loss) (1,748) (2,872)
> Total Danaher stockholders' equity 53,486 50,082
  Noncontrolling interests 4 8
  Total stockholders' equity 53,490 50,090
```
- **DHR stockholders_equity FY2023** (period ending 2023-12-31): $53,486.0 million (53,486,000,000)
  - filing: 10-K 0000313616-25-000043 -> https://www.sec.gov/Archives/edgar/data/313616/000031361625000043/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Additional paid-in capital 16,727 16,170
  Treasury stock (8,163) (2,019)
  Retained earnings 44,188 41,074
  Accumulated other comprehensive income (loss) (3,218) (1,748)
> Total Danaher stockholders' equity 49,543 53,486
  Noncontrolling interests 7 4
  Total stockholders' equity 49,550 53,490
```

## H-2611-105  (generated)

**Q:** By how many percentage points did Johnson & Johnson's gross margin change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** 4.7013224807230465 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **JNJ gross_profit FY2021** (period ending 2021-01-03): $54,157.0 million (54,157,000,000)
  - filing: 10-K 0000200406-23-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040623000016/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2022 2021 2020
  Sales to customers $ 94,943 93,775 82,584
  Cost of products sold 31,089 29,855 28,427
> Gross profit 63,854 63,920 54,157
  Selling, marketing and administrative expenses 24,765 24,659 22,084
  Research and development expense 14,603 14,714 12,159
```
- **JNJ revenue FY2021** (period ending 2021-01-03): $82,584.0 million (82,584,000,000)
  - filing: 10-K 0000200406-23-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040623000016/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  JOHNSON & JOHNSON AND SUBSIDIARIES
  CONSOLIDATED STATEMENTS OF EARNINGS
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2022 2021 2020
> Sales to customers $ 94,943 93,775 82,584
  Cost of products sold 31,089 29,855 28,427
  Gross profit 63,854 63,920 54,157

  Worldwide 27,427 27,060 22,959 1.4 17.9
  WORLDWIDE
  U.S. 48,580 47,156 43,133 3.0 9.3
  International 46,363 46,619 39,451 (0.6) 18.2
> Worldwide $ 94,943 93,775 82,584 1.3 % 13.6
  *Certain prior year amounts have been reclassified to conform to current year presentation
  **Percentage greater than 100% or not meaningful

  United States $ 48,580 47,156 43,133 $ 66,283 48,586
  Europe 23,449 23,594 18,980 38,774 43,257
  Western Hemisphere excluding U.S. 6,125 5,750 5,335 2,737 2,708
  Asia-Pacific, Africa 16,789 17,275 15,136 4,431 5,035
> Segments total 94,943 93,775 82,584 112,225 99,586
  General corporate 1,134 1,014
  Other non long-lived assets 74,019 81,418
```
- **JNJ gross_profit FY2022** (period ending 2022-01-02): $55,338.0 million (55,338,000,000)
  - filing: 10-K 0000200406-24-000013 -> https://www.sec.gov/Archives/edgar/data/200406/000020040624000013/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2023 2022 2021
  Sales to customers $85,159 79,990 78,740
  Cost of products sold 26,553 24,596 23,402
> Gross profit 58,606 55,394 55,338
  Selling, marketing and administrative expenses 21,512 20,246 20,118
  Research and development expense 15,085 14,135 14,277
```
- **JNJ revenue FY2022** (period ending 2022-01-02): $78,740.0 million (78,740,000,000)
  - filing: 10-K 0000200406-24-000013 -> https://www.sec.gov/Archives/edgar/data/200406/000020040624000013/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  44
  Johnson & Johnson and subsidiaries consolidated statements of earnings
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2023 2022 2021
> Sales to customers $85,159 79,990 78,740
  Cost of products sold 26,553 24,596 23,402
  Gross profit 58,606 55,394 55,338

  (Dollars in Millions) 2023 2022 2021 '23 vs. '22 '22 vs. '21
  WORLDWIDE
  U.S. 46,444 41,981 40,640 10.6 3.3
  International 38,715 38,009 38,100 1.9 (0.2)
> Worldwide $85,159 79,990 78,740 6.5 % 1.6
  *Percentage greater than 100% or not meaningful
  (1)Previously referred to as Pharmaceutical

  United States $46,444 41,981 40,640 $54,832 58,750
  Europe 20,410 20,664 20,595 31,616 29,878
  Western Hemisphere excluding U.S. 4,549 4,108 3,927 1,491 1,289
  Asia-Pacific, Africa 13,756 13,237 13,578 1,500 1,520
> Segments total 85,159 79,990 78,740 89,439 91,437
  Discontinued operations — 27,237
  General corporate 1,192 1,081
```

## H-2611-106  (generated)

**Q:** By how many percentage points did Meta Platforms's operating margin change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -14.82362893369057 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **META operating_income FY2021** (period ending 2021-12-31): $46,753.0 million (46,753,000,000)
  - filing: 10-K 0001326801-24-000012 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680124000012/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 38,483 35,338 24,655
  Marketing and sales 12,301 15,262 14,043
  General and administrative 11,408 11,816 9,829
  Total costs and expenses 88,151 87,665 71,176
> Income from operations 46,751 28,944 46,753
  Interest and other income (expense), net 677 (125) 531
  Income before provision for income taxes 47,428 28,819 47,284

  2023 2022 2021 2023 vs 2022 % change 2022 vs 2021 % change
  (in millions, except percentages)
  Family of Apps $ 62,871 $ 42,661 $ 56,946 47 % (25) %
  Reality Labs (16,120) (13,717) (10,193) (18) % (35) %
> Total income from operations $ 46,751 $ 28,944 $ 46,753 62 % (38) %
  Family of Apps
  FoA income from operations in 2023 increased $20.21 billion, or 47%, compared to 2022. The increase was mostly driven by higher advertising revenue and a decrease in marketing and sales expenses.

  Research and development 38,483 35,338 24,655
  Marketing and sales 12,301 15,262 14,043
  General and administrative 11,408 11,816 9,829
  Total costs and expenses 88,151 87,665 71,176
> Income from operations 46,751 28,944 46,753
  Interest and other income (expense), net 677 (125) 531
  Income before provision for income taxes 47,428 28,819 47,284
```
- **META revenue FY2021** (period ending 2021-12-31): $117,929.0 million (117,929,000,000)
  - filing: 10-K 0001326801-24-000012 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680124000012/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  In this section, we discuss the results of our operations for the year ended December 31, 2023 compared to the year ended December 31, 2022. For a discussion of the year ended December 31, 2022 compared to the year ended
  The following table sets forth our consolidated statements of income data (in millions):
  Year Ended December 31,
  2023 2022 2021
> Revenue $ 134,902 $ 116,609 $ 117,929
  Costs and expenses:
  Cost of revenue 25,959 25,249 22,649

  Advertising $ 131,948 $ 113,642 $ 114,934 16 % (1) %
  Other revenue 1,058 808 721 31 % 12 %
  Family of Apps 133,006 114,450 115,655 16 % (1) %
  Reality Labs 1,896 2,159 2,274 (12) % (5) %
> Total revenue $ 134,902 $ 116,609 $ 117,929 16 % (1) %
  Family of Apps
  FoA revenue in 2023 increased $18.56 billion, or 16%, compared to 2022. The increase was almost entirely driven by advertising revenue.

  CONSOLIDATED STATEMENTS OF INCOME
  (In millions, except per share amounts)
  Year Ended December 31,
  2023 2022 2021
> Revenue $ 134,902 $ 116,609 $ 117,929
  Costs and expenses:
  Cost of revenue 25,959 25,249 22,649
```
- **META operating_income FY2022** (period ending 2022-12-31): $28,944.0 million (28,944,000,000)
  - filing: 10-K 0001326801-25-000017 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680125000017/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Research and development 43,873 38,483 35,338
  Marketing and sales 11,347 12,301 15,262
  General and administrative 9,740 11,408 11,816
  Total costs and expenses 95,121 88,151 87,665
> Income from operations 69,380 46,751 28,944
  Interest and other income (expense), net 1,283 677 (125)
  Income before provision for income taxes 70,663 47,428 28,819

  2024 2023 2022 2024 vs 2023 % change 2023 vs 2022 % change
  (in millions, except percentages)
  Family of Apps $ 87,109 $ 62,871 $ 42,661 39 % 47 %
  Reality Labs (17,729) (16,120) (13,717) (10) % (18) %
> Total income from operations $ 69,380 $ 46,751 $ 28,944 48 % 62 %
  Family of Apps
  FoA income from operations in 2024 increased $24.24 billion, or 39%, compared to 2023. The increase in FoA income from operations was driven by higher advertising revenue which was partially offset by an increase in cost

  Research and development 43,873 38,483 35,338
  Marketing and sales 11,347 12,301 15,262
  General and administrative 9,740 11,408 11,816
  Total costs and expenses 95,121 88,151 87,665
> Income from operations 69,380 46,751 28,944
  Interest and other income (expense), net 1,283 677 (125)
  Income before provision for income taxes 70,663 47,428 28,819
```
- **META revenue FY2022** (period ending 2022-12-31): $116,609.0 million (116,609,000,000)
  - filing: 10-K 0001326801-25-000017 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680125000017/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  In this section, we discuss the results of our operations for the year ended December 31, 2024 compared to the year ended December 31, 2023. For a discussion of the year ended December 31, 2023 compared to the year ended
  The following table sets forth our consolidated statements of income data (in millions):
  Year Ended December 31,
  2024 2023 2022
> Revenue $ 164,501 $ 134,902 $ 116,609
  Costs and expenses:
  Cost of revenue 30,161 25,959 25,249

  Advertising $ 160,633 $ 131,948 $ 113,642 22 % 16 %
  Other revenue 1,722 1,058 808 63 % 31 %
  Family of Apps 162,355 133,006 114,450 22 % 16 %
  Reality Labs 2,146 1,896 2,159 13 % (12) %
> Total revenue $ 164,501 $ 134,902 $ 116,609 22 % 16 %
  Family of Apps
  FoA revenue in 2024 increased $29.35 billion, or 22%, compared to 2023. The increase was almost entirely driven by advertising revenue.

  CONSOLIDATED STATEMENTS OF INCOME
  (In millions, except per share amounts)
  Year Ended December 31,
  2024 2023 2022
> Revenue $ 164,501 $ 134,902 $ 116,609
  Costs and expenses:
  Cost of revenue 30,161 25,959 25,249
```

## H-2611-107  (generated)

**Q:** By how many percentage points did Johnson & Johnson's R&D as a share of revenue change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 0.5671743444615366 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **JNJ research_and_development FY2023** (period ending 2023-01-01): 0 USD
  - filing: 10-K 0000200406-25-000038 -> https://www.sec.gov/Archives/edgar/data/200406/000020040625000038/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For discussion on results of operations and financial condition pertaining to the fiscal years 2023 and 2022 see the Company's Annual Report on Form 10-K for the fiscal year ended December 31, 2023, Item 7. Management's 
  In 2024, worldwide sales increased 4.3% to $88.8 billion as compared to an increase of 6.5% in 2023. These sales changes consisted of the following:
  Sales increase/(decrease) due to: 2024 2023
  Volume 5.9 % 6.8 %
> Price 0.0 0.6
  Currency (1.6) (0.9)
  Total 4.3 % 6.5 %

  STELARA 10,361 10,858 (4.6) (3.4) (1.2)
  TREMFYA 3,670 3,147 16.6 18.1 (1.5)
  Other Immunology 3 11 (74.1) (74.1) —
  Total Infectious Diseases 3,396 4,418 (23.1) (22.7) (0.4)
> COVID-19 VACCINE 198 1,117 (82.4) (82.4) 0.0
  EDURANT/rilpivirine 1,272 1,150 10.6 10.6 0.0
  PREZISTA/PREZCOBIX/REZOLSTA/SYMTUZA 1,712 1,854 (7.7) (7.1) (0.6)

  TREMFYA 3,670 3,147 16.6 18.1 (1.5)
  Other Immunology 3 11 (74.1) (74.1) —
  Total Infectious Diseases 3,396 4,418 (23.1) (22.7) (0.4)
  COVID-19 VACCINE 198 1,117 (82.4) (82.4) 0.0
> EDURANT/rilpivirine 1,272 1,150 10.6 10.6 0.0
  PREZISTA/PREZCOBIX/REZOLSTA/SYMTUZA 1,712 1,854 (7.7) (7.1) (0.6)
  Other Infectious Diseases 214 297 (27.6) (25.0) (2.6)
```
- **JNJ revenue FY2023** (period ending 2023-01-01): $79,990.0 million (79,990,000,000)
  - filing: 10-K 0000200406-25-000038 -> https://www.sec.gov/Archives/edgar/data/200406/000020040625000038/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  44
  Johnson & Johnson and subsidiaries consolidated statements of earnings
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2024 2023 2022
> Sales to customers $88,821 85,159 79,990
  Cost of products sold 27,471 26,553 24,596
  Gross profit 61,350 58,606 55,394

  Worldwide 31,857 30,400 27,427 4.8 10.8
  WORLDWIDE
  U.S. 50,302 46,444 41,981 8.3 10.6
  International 38,519 38,715 38,009 (0.5) 1.9
> Worldwide $88,821 85,159 79,990 4.3 % 6.5
  * percentage greater than 100% or not meaningful
  (1)Previously referred to as Interventional Solutions

  United States $50,302 46,444 41,981 $70,670 54,832
  Europe 20,212 20,410 20,664 27,267 31,616
  Western Hemisphere excluding U.S. 4,714 4,549 4,108 1,728 1,491
  Asia-Pacific, Africa 13,593 13,756 13,237 1,454 1,500
> Segments total 88,821 85,159 79,990 101,119 89,439
  General corporate 1,217 1,192
  Other non long-lived assets 77,768 76,927
```
- **JNJ research_and_development FY2024** (period ending 2023-12-31): $483.0 million (483,000,000)
  - filing: 10-K 0000200406-26-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Adjustments to reconcile net earnings to cash flows from operating activities:
  Depreciation and amortization of property and intangibles 7,503 7,339 7,486
  Stock based compensation 1,354 1,176 1,162
  Asset write-downs 204 405 1,295
> Charges for acquired in-process research and development 109 1,841 483
  Gain on Kenvue separation — — (20,984)
  Net gain on sale of assets/businesses (263) (226) (117)
```
- **JNJ revenue FY2024** (period ending 2023-12-31): $85,159.0 million (85,159,000,000)
  - filing: 10-K 0000200406-26-000016 -> https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  43
  Johnson & Johnson and subsidiaries consolidated statements of earnings
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2025 2024 2023
> Sales to customers $94,193 88,821 85,159
  Cost of products sold 30,256 27,471 26,553
  Gross profit 63,937 61,350 58,606

  Worldwide 33,792 31,857 30,400 6.1 4.8
  WORLDWIDE
  U.S. 53,752 50,302 46,444 6.9 8.3
  International 40,441 38,519 38,715 5.0 (0.5)
> Worldwide $94,193 88,821 85,159 6.0 % 4.3
  * percentage greater than 100% or not meaningful
  (1)Previously in Other Oncology, Includes the sales of RYBREVANT and RYBREVANT + LAZCLUZE

  United States $53,752 50,302 46,444 $89,392 70,670
  Europe 21,535 20,212 20,410 27,987 27,267
  Western Hemisphere excluding U.S. 4,875 4,714 4,549 2,204 1,728
  Asia-Pacific, Africa 14,031 13,593 13,756 1,544 1,454
> Segments total 94,193 88,821 85,159 121,127 101,119
  General corporate 1,217 1,217
  Other non long-lived assets 76,866 77,768
```

## H-2611-108  (generated)

**Q:** By how many percentage points did Mondelēz International's R&D as a share of revenue change from fiscal 2022 to fiscal 2023?

**Expected outcome:** answer

**Expected value:** -0.04346556893913417 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ research_and_development FY2022** (period ending 2022-12-31): $346.0 million (346,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Table of Contents
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh

  Average Rate Amount
  Outstanding Weighted-
  Average Rate
  (in millions) (in millions)
> Commercial paper $ — — % $ 346 5.5 %
  Bank loans 71 12.1 % 74 17.2 %
  Total short-term borrowings $ 71 $ 420
```
- **MDLZ revenue FY2022** (period ending 2022-12-31): $31,496.0 million (31,496,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to

  Acquisitions (507) (529) (1,036)
  Currency 1,138 (42) 1,096
  Organic (Non-GAAP) $ 14,635 $ 20,935 $ 35,570
  For The Year Ended December 31, 2022
> Reported (GAAP) $ 12,184 $ 19,312 $ 31,496
  Divestitures (27) (471) (498)
  Organic (Non-GAAP) $ 12,157 $ 18,841 $ 30,998

  Latin America $ 4,926 $ 5,006 $ 3,629
  AMEA 7,296 7,075 6,767
  Europe 13,309 12,857 11,420
  North America 10,910 11,078 9,680
> Net revenues $ 36,441 $ 36,016 $ 31,496
  For the Years Ended December 31,
  2024 2023 2022
```
- **MDLZ research_and_development FY2023** (period ending 2023-12-31): $380.0 million (380,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We recognize revenue when control over the products transfers to our customers, which generally occurs upon delivery or shipment of the products. We account for product shipping, handling and insurance as fulfillment act
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh
```
- **MDLZ revenue FY2023** (period ending 2023-12-31): $36,016.0 million (36,016,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Consolidated Statements of Earnings
  For the Years Ended December 31
  (in millions of U.S. dollars, except per share data)
  2025 2024 2023
> Net revenues $ 38,537 $ 36,441 $ 36,016
  Cost of sales (27,602) (22,184) (22,252)
  Gross profit 10,935 14,257 13,764

  Operating income $ 6,345
  For The Year Ended December 31, 2023
  (in millions)
  Latin America AMEA Europe North America Total
> Net revenues $ 5,006 $ 7,075 $ 12,857 $ 11,078 $ 36,016
  Segment cost of sales (3,284) (4,320) (8,359) (6,474) (22,437)
  Segment selling, general and administrative expenses (1) (1,193) (1,642) (2,520) (2,512) (7,867)

  (in millions)
  Net revenues:
  United States $ 9,343 $ 9,469 $ 9,581
  Other 29,194 26,972 26,435
> Total net revenues $ 38,537 $ 36,441 $ 36,016
  As of December 31,
  2025 2024 2023
```

## H-2611-109  (generated)

**Q:** By how many percentage points did AT&T's operating margin change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** 3.658861913151143 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **T operating_income FY2024** (period ending 2024-12-31): $19,049.0 million (19,049,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Latin America 145 40 (141) — —
  Segment Operating Income 28,072 27,135 27,660 3.5 (1.9)
  Corporate (2,559) (2,902) (2,961) 11.8 2.0
  Certain significant items (1,351) (5,184) (1,238) 73.9 —
> AT&T Operating Income $ 24,162 $ 19,049 $ 23,461 26.8 % (18.8) %
  The Communications segment accounted for approximately 97% of our 2025 and 2024 total segment operating revenues and accounted for substantially all segment operating income in 2025 and 2024. This segment provides servic
  •Mobility provides nationwide wireless service and equipment.

  Asset impairments and abandonments
  and restructuring 838 5,075 1,193 (83.5) —
  Depreciation and amortization 20,886 20,580 18,777 1.5 9.6
  Total Operating Expenses 101,486 103,287 98,967 (1.7) 4.4
> Operating Income 24,162 19,049 23,461 26.8 (18.8)
  Interest expense 6,804 6,759 6,704 0.7 0.8
  Equity in net income of affiliates 1,895 1,989 1,675 (4.7) 18.7

  Selling, general and administrative 28,942 28,411 28,874
  Asset impairments and abandonments and restructuring 838 5,075 1,193
  Depreciation and amortization 20,886 20,580 18,777
  Total operating expenses 101,486 103,287 98,967
> Operating Income 24,162 19,049 23,461
  Other Income (Expense)
  Interest expense (6,804) (6,759) (6,704)
```
- **T revenue FY2024** (period ending 2024-12-31): $122,336.0 million (122,336,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating Revenues
  Communications $ 120,896 $ 117,652 $ 118,038 2.8 % (0.3) %
  Latin America 4,379 4,232 3,932 3.5 7.6
  Corporate 373 452 458 (17.5) (1.3)
> AT&T Operating Revenues $ 125,648 $ 122,336 $ 122,428 2.7 % (0.1) %
  Operating Income (Loss)
  Communications $ 27,927 $ 27,095 $ 27,801 3.1 % (2.5) %

  2023
  Operating revenues
  Service $ 101,158 $ 100,135 $ 99,649 1.0 % 0.5 %
  Equipment 24,490 22,201 22,779 10.3 (2.5)
> Total Operating Revenues 125,648 122,336 122,428 2.7 (0.1)
  Operating expenses
  Operations and support 79,762 77,632 78,997 2.7 (1.7)

  2025 2024 2023
  Operating Revenues
  Service $ 101,158 $ 100,135 $ 99,649
  Equipment 24,490 22,201 22,779
> Total operating revenues 125,648 122,336 122,428
  Operating Expenses
  Cost of revenues
```
- **T operating_income FY2025** (period ending 2025-12-31): $24,162.0 million (24,162,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Latin America 145 40 (141) — —
  Segment Operating Income 28,072 27,135 27,660 3.5 (1.9)
  Corporate (2,559) (2,902) (2,961) 11.8 2.0
  Certain significant items (1,351) (5,184) (1,238) 73.9 —
> AT&T Operating Income $ 24,162 $ 19,049 $ 23,461 26.8 % (18.8) %
  The Communications segment accounted for approximately 97% of our 2025 and 2024 total segment operating revenues and accounted for substantially all segment operating income in 2025 and 2024. This segment provides servic
  •Mobility provides nationwide wireless service and equipment.

  Asset impairments and abandonments
  and restructuring 838 5,075 1,193 (83.5) —
  Depreciation and amortization 20,886 20,580 18,777 1.5 9.6
  Total Operating Expenses 101,486 103,287 98,967 (1.7) 4.4
> Operating Income 24,162 19,049 23,461 26.8 (18.8)
  Interest expense 6,804 6,759 6,704 0.7 0.8
  Equity in net income of affiliates 1,895 1,989 1,675 (4.7) 18.7

  Selling, general and administrative 28,942 28,411 28,874
  Asset impairments and abandonments and restructuring 838 5,075 1,193
  Depreciation and amortization 20,886 20,580 18,777
  Total operating expenses 101,486 103,287 98,967
> Operating Income 24,162 19,049 23,461
  Other Income (Expense)
  Interest expense (6,804) (6,759) (6,704)
```
- **T revenue FY2025** (period ending 2025-12-31): $125,648.0 million (125,648,000,000)
  - filing: 10-K 0000732717-26-000120 -> https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating Revenues
  Communications $ 120,896 $ 117,652 $ 118,038 2.8 % (0.3) %
  Latin America 4,379 4,232 3,932 3.5 7.6
  Corporate 373 452 458 (17.5) (1.3)
> AT&T Operating Revenues $ 125,648 $ 122,336 $ 122,428 2.7 % (0.1) %
  Operating Income (Loss)
  Communications $ 27,927 $ 27,095 $ 27,801 3.1 % (2.5) %

  2023
  Operating revenues
  Service $ 101,158 $ 100,135 $ 99,649 1.0 % 0.5 %
  Equipment 24,490 22,201 22,779 10.3 (2.5)
> Total Operating Revenues 125,648 122,336 122,428 2.7 (0.1)
  Operating expenses
  Operations and support 79,762 77,632 78,997 2.7 (1.7)

  2025 2024 2023
  Operating Revenues
  Service $ 101,158 $ 100,135 $ 99,649
  Equipment 24,490 22,201 22,779
> Total operating revenues 125,648 122,336 122,428
  Operating Expenses
  Cost of revenues
```

## H-2611-110  (generated)

**Q:** By how many percentage points did ExxonMobil's R&D as a share of revenue change from fiscal 2022 to fiscal 2023?

**Expected outcome:** answer

**Expected value:** 0.061998238688428964 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **XOM research_and_development FY2022** (period ending 2022-12-31): $824.0 million (824,000,000)
  - filing: 10-K 0000034088-25-000010 -> https://www.sec.gov/Archives/edgar/data/34088/000003408825000010/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Additions to property, plant and equipment (1) 109,332 29,038 18,338
  Property, plant and equipment, less allowances 294,318 214,940 204,692
  Total assets 453,475 376,317 369,067
  Exploration expenses, including dry holes 826 751 1,025
> Research and development costs 987 879 824
  Long-term debt 36,755 37,483 40,559
  Total debt 41,710 41,573 41,193

  In response to Russia's military action in Ukraine, the Corporation announced in early 2022 that it planned to discontinue operations on the Sakhalin-1 project ("Sakhalin") and develop steps to exit the venture. In light
  86
  NOTES TO CONSOLIDATED FINANCIAL STATEMENTS
  Note 3. Miscellaneous Financial Information
> Research and development expenses totaled $987 million in 2024, $879 million in 2023, and $824 million in 2022.
  Net income included before-tax aggregate foreign exchange transaction losses of $507 million, $51 million, and $218 million in 2024, 2023, and 2022, respectively.
  LIFO Inventory. In 2024, 2023, and 2022, net income included gains of $176 million, $366 million, and $367 million, respectively, attributable to the combined effects of LIFO inventory accumulations and drawdowns. The ag
```
- **XOM revenue FY2022** (period ending 2022-12-31): $413,680.0 million (413,680,000,000)
  - filing: 10-K 0000034088-25-000010 -> https://www.sec.gov/Archives/edgar/data/34088/000003408825000010/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  18 339,247 334,697 398,675
  Income from equity affiliates
  7 6,194 6,385 11,463
  Other income 4,144 3,500 3,542
> Total revenues and other income 349,585 344,582 413,680
  Costs and other deductions
  Crude oil and product purchases 199,454 193,029 228,959

  Reconciliation of consolidated revenues
  Segment revenues and other income 568,344
  Other revenues (2) 659
  Elimination of intersegment revenues (155,323)
> Total consolidated revenues and other income 413,680
  Reconciliation of income (loss) attributable to ExxonMobil
  Total segment net income (loss) 57,403
```
- **XOM research_and_development FY2023** (period ending 2023-12-31): $900.0 million (900,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Issued for acquisitions 28,749 — — 34,603 63,352 — 63,352
  Dispositions — — — 948 948 — 948
  Balance as of December 31, 2024 46,238 470,903 (14,619) (238,817) 263,705 6,901 270,606
  Amortization of stock-based awards 812 — — — 812 — 812
> Other (900) (22) — — (922) 762 (160)
  Net income (loss) for the year — 28,844 — — 28,844 920 29,764
  Dividends - common shares — (17,231) — — (17,231) (947) (18,178)

  Impacts of Pioneer awards incorporated in the totals above include 49 thousand awards issued in 2025, (189) thousand vested and (65) thousand forfeited.
  Value of restricted stock units 2025 2024 2023
  Grant price (dollars) 115.02 118.57 103.16
  Value at date of grant: (millions of dollars)
> Units settled in stock 1,031 1,193 900
  Units settled in cash 108 129 101
  Total value 1,139 1,322 1,001
```
- **XOM revenue FY2023** (period ending 2023-12-31): $344,582.0 million (344,582,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  3 323,905 339,247 334,697
  Income from equity affiliates
  8 5,064 6,194 6,385
  Other income 3,269 4,144 3,500
> Total revenues and other income 332,238 349,585 344,582
  Costs and other deductions
  Crude oil and product purchases 184,248 199,454 193,029

  Reconciliation of consolidated revenues
  Segment revenues and other income 469,369
  Other revenues (2) 1,664
  Elimination of intersegment revenues (126,451)
> Total consolidated revenues and other income 344,582
  Reconciliation of income (loss) attributable to ExxonMobil
  Total segment income (loss) 37,801
```

## H-2611-111  (generated)

**Q:** By how many percentage points did Mondelēz International's operating margin change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -4.98078104094927 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ operating_income FY2021** (period ending 2021-12-31): $4,653.0 million (4,653,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  December 31,
  2022 2021 $ Change % Change
  (in millions, except per share data)
  Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
> Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %
  Net earnings attributable to

  For the Years Ended
  December 31,
  2022 2021 $ Change % Change
  (in millions)
> Operating Income $ 3,534 $ 4,653 $ (1,119) (24.0) %
  Simplify to Grow Program (2) 122 319 (197)
  Intangible asset impairment charges (3) 101 32 69

  Incremental costs due to war in Ukraine (7) 121 — 121
  Remeasurement of net monetary position (8) 40 13 27
  Impact from pension participation changes (9) (1) 48 (49)
  Impact from resolution of tax matters (6) — (5) 5
> Adjusted Operating Income (1) $ 4,885 $ 4,653 $ 232 5.0 %
  Unfavorable currency translation 312 — 312
  Adjusted Operating Income (constant currency) (1) $ 5,197 $ 4,653 $ 544 11.7 %
```
- **MDLZ revenue FY2021** (period ending 2021-12-31): $28,720.0 million (28,720,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2022 2021 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
  Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %

  Acquisitions (596) (620) (1,216)
  Currency 743 1,139 1,882
  Organic (Non-GAAP) $ 12,304 $ 19,360 $ 31,664
  For The Year Ended December 31, 2021
> Reported (GAAP) $ 10,132 $ 18,588 $ 28,720
  Divestitures (47) (486) (533)
  Organic (Non-GAAP) $ 10,085 $ 18,102 $ 28,187

  Latin America $ 5,006 $ 3,629 $ 2,797
  AMEA 7,075 6,767 6,465
  Europe 12,857 11,420 11,156
  North America 11,078 9,680 8,302
> Net revenues $ 36,016 $ 31,496 $ 28,720
  For the Years Ended December 31,
  2023 2022 2021
```
- **MDLZ operating_income FY2022** (period ending 2022-12-31): $3,534.0 million (3,534,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
  Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
> Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to
  Mondelēz International 4,959 2,717 2,242 82.5 %

  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions)
> Operating Income $ 5,502 $ 3,534 $ 1,968 55.7 %
  Simplify to Grow Program (2) 131 122 9
  Intangible asset impairment charges (3) 26 101 (75)

  General corporate expenses (330) (356) (245)
  Amortization of intangible assets (153) (151) (132)
  Gain on acquisition and divestitures 4 108 —
  Acquisition-related costs (3) — (330)
> Operating income $ 6,345 $ 5,502 $ 3,534
  48
  Table of Contents
```
- **MDLZ revenue FY2022** (period ending 2022-12-31): $31,496.0 million (31,496,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to

  Acquisitions (507) (529) (1,036)
  Currency 1,138 (42) 1,096
  Organic (Non-GAAP) $ 14,635 $ 20,935 $ 35,570
  For The Year Ended December 31, 2022
> Reported (GAAP) $ 12,184 $ 19,312 $ 31,496
  Divestitures (27) (471) (498)
  Organic (Non-GAAP) $ 12,157 $ 18,841 $ 30,998

  Latin America $ 4,926 $ 5,006 $ 3,629
  AMEA 7,296 7,075 6,767
  Europe 13,309 12,857 11,420
  North America 10,910 11,078 9,680
> Net revenues $ 36,441 $ 36,016 $ 31,496
  For the Years Ended December 31,
  2024 2023 2022
```

## H-2611-112  (generated)

**Q:** By how many percentage points did Mondelēz International's gross margin change from fiscal 2021 to fiscal 2022?

**Expected outcome:** answer

**Expected value:** -3.269564937458563 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ gross_profit FY2021** (period ending 2021-12-31): $11,254.0 million (11,254,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (in millions of U.S. dollars, except per share data)
  2023 2022 2021
  Net revenues $ 36,016 $ 31,496 $ 28,720
  Cost of sales (22,252) (20,184) (17,466)
> Gross profit 13,764 11,312 11,254
  Selling, general and administrative expenses (8,002) (7,384) (6,263)
  Asset impairment and exit costs (217) (262) (212)
```
- **MDLZ revenue FY2021** (period ending 2021-12-31): $28,720.0 million (28,720,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2022 2021 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
  Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %

  Acquisitions (596) (620) (1,216)
  Currency 743 1,139 1,882
  Organic (Non-GAAP) $ 12,304 $ 19,360 $ 31,664
  For The Year Ended December 31, 2021
> Reported (GAAP) $ 10,132 $ 18,588 $ 28,720
  Divestitures (47) (486) (533)
  Organic (Non-GAAP) $ 10,085 $ 18,102 $ 28,187

  Latin America $ 5,006 $ 3,629 $ 2,797
  AMEA 7,075 6,767 6,465
  Europe 12,857 11,420 11,156
  North America 11,078 9,680 8,302
> Net revenues $ 36,016 $ 31,496 $ 28,720
  For the Years Ended December 31,
  2023 2022 2021
```
- **MDLZ gross_profit FY2022** (period ending 2022-12-31): $11,312.0 million (11,312,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (in millions of U.S. dollars, except per share data)
  2024 2023 2022
  Net revenues $ 36,441 $ 36,016 $ 31,496
  Cost of sales (22,184) (22,252) (20,184)
> Gross profit 14,257 13,764 11,312
  Selling, general and administrative expenses (7,439) (8,002) (7,384)
  Asset impairment and exit costs (324) (217) (262)
```
- **MDLZ revenue FY2022** (period ending 2022-12-31): $31,496.0 million (31,496,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to

  Acquisitions (507) (529) (1,036)
  Currency 1,138 (42) 1,096
  Organic (Non-GAAP) $ 14,635 $ 20,935 $ 35,570
  For The Year Ended December 31, 2022
> Reported (GAAP) $ 12,184 $ 19,312 $ 31,496
  Divestitures (27) (471) (498)
  Organic (Non-GAAP) $ 12,157 $ 18,841 $ 30,998

  Latin America $ 4,926 $ 5,006 $ 3,629
  AMEA 7,296 7,075 6,767
  Europe 13,309 12,857 11,420
  North America 10,910 11,078 9,680
> Net revenues $ 36,441 $ 36,016 $ 31,496
  For the Years Ended December 31,
  2024 2023 2022
```

## H-2611-113  (generated)

**Q:** By how many percentage points did Mondelēz International's R&D as a share of revenue change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** -0.0597012027293644 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ research_and_development FY2024** (period ending 2024-12-31): $400.0 million (400,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We recognize revenue when control over the products transfers to our customers, which generally occurs upon delivery or shipment of the products. We account for product shipping, handling and insurance as fulfillment act
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh

  Principal Amount
  USD Equivalent
  May 2025 4.250% May 2028 $700 $700
  May 2025 4.500% May 2030 $500 $500
> May 2025 5.125% May 2035 $400 $400
  During 2024, we issued the following notes (in millions):
  Issuance Date Interest Rate Maturity Date

  Decreases relating to settlements with taxing authorities (58) (20) (11)
  Reductions resulting from the lapse of the applicable
  statute of limitations (14) (20) (29)
  Currency/other 26 (24) 5
> December 31 $ 400 $ 436 $ 442
  As of January 1, 2025, our unrecognized tax benefits were $436 million. If we had recognized all of these benefits, the net impact on our income tax provision would have been $348 million. Our unrecognized tax benefits w
  In connection with the 2017 enacted U.S. tax reform, we recorded a $1.3 billion transition tax liability that is payable in installments through 2026. As of December 31, 2025, the remaining liability was approximately $9
```
- **MDLZ revenue FY2024** (period ending 2024-12-31): $36,441.0 million (36,441,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024
  $ Change
  % Change
  (in millions, except per share data)
> Net revenues $ 38,537 $ 36,441 $ 2,096 5.8 %
  Operating income 3,548 6,345 (2,797) (44.1) %
  Net earnings attributable to

  Acquisitions (316) — (316)
  Currency-related items 134 (375) (241)
  Organic (Non-GAAP) $ 15,182 $ 22,764 $ 37,946
  For The Year Ended December 31, 2024
> Reported (GAAP) $ 14,163 $ 22,278 $ 36,441
  Divestitures — (41) (41)
  Short-term distributor agreements (3) (22) (25)

  Latin America $ 4,899 $ 4,926
  AMEA 7,932 7,296
  Europe 15,027 13,309
  North America 10,679 10,910
> Net revenues $ 38,537 $ 36,441
  Segment operating income:
  Latin America $ 569 $ 532
```
- **MDLZ research_and_development FY2025** (period ending 2025-12-31): $400.0 million (400,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We recognize revenue when control over the products transfers to our customers, which generally occurs upon delivery or shipment of the products. We account for product shipping, handling and insurance as fulfillment act
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh

  Principal Amount
  USD Equivalent
  May 2025 4.250% May 2028 $700 $700
  May 2025 4.500% May 2030 $500 $500
> May 2025 5.125% May 2035 $400 $400
  During 2024, we issued the following notes (in millions):
  Issuance Date Interest Rate Maturity Date

  Decreases relating to settlements with taxing authorities (58) (20) (11)
  Reductions resulting from the lapse of the applicable
  statute of limitations (14) (20) (29)
  Currency/other 26 (24) 5
> December 31 $ 400 $ 436 $ 442
  As of January 1, 2025, our unrecognized tax benefits were $436 million. If we had recognized all of these benefits, the net impact on our income tax provision would have been $348 million. Our unrecognized tax benefits w
  In connection with the 2017 enacted U.S. tax reform, we recorded a $1.3 billion transition tax liability that is payable in installments through 2026. As of December 31, 2025, the remaining liability was approximately $9
```
- **MDLZ revenue FY2025** (period ending 2025-12-31): $38,537.0 million (38,537,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024
  $ Change
  % Change
  (in millions, except per share data)
> Net revenues $ 38,537 $ 36,441 $ 2,096 5.8 %
  Operating income 3,548 6,345 (2,797) (44.1) %
  Net earnings attributable to

  Net earnings attributable to
  Mondelēz International 2,451 4,611 (2,160) (46.8) %
  Diluted earnings per share attributable to
  Mondelēz International 1.89 3.42 (1.53) (44.7) %
> Net Revenues – Net revenues increased $2,096 million (5.8%) to $38,537 million in 2025, and Organic Net Revenue increased $1,571 million (4.3%) to $37,946 million (1). Emerging markets net revenues increased 8.5% and eme
  Emerging
  Markets Developed

  Markets Developed
  Markets Mondelēz
  International
  For The Year Ended December 31, 2025
> Reported (GAAP) $ 15,364 $ 23,173 $ 38,537
  Divestitures — (34) (34)
  Acquisitions (316) — (316)
```

## H-2611-114  (generated)

**Q:** By how many percentage points did Mondelēz International's net margin change from fiscal 2020 to fiscal 2021?

**Expected outcome:** answer

**Expected value:** 1.5979301821865965 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ net_income FY2020** (period ending 2020-12-31): $3,555.0 million (3,555,000,000)
  - filing: 10-K 0001103982-23-000006 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398223000006/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenues $ 28,720 $ 26,581 $ 2,139 8.0 %
  Operating income 4,653 3,853 800 20.8 %
  Earnings from continuing operations 4,314 3,569 745 20.9 %
  Net earnings attributable to
> Mondelēz International 4,300 3,555 745 21.0 %
  Diluted earnings per share attributable to
  Mondelēz International 3.04 2.47 0.57 23.1 %

  Gain/(loss) on equity method investment transactions (22) 742 989
  Equity method investment net earnings 385 393 421
  Net earnings 2,726 4,314 3,569
  Noncontrolling interest earnings (9) (14) (14)
> Net earnings attributable to Mondelēz International $ 2,717 $ 4,300 $ 3,555
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 1.97 $ 3.06 $ 2.48

  Interest Total
  Equity
  Balances at January 1, 2020 $ — $ 32,019 $ 26,615 $ (10,254) $ (21,139) $ 76 $ 27,317
  Comprehensive earnings/(losses):
> Net earnings — — 3,555 — — 14 3,569
  Other comprehensive earnings/
  (losses), net of income taxes — — — (436) — 13 (423)
```
- **MDLZ revenue FY2020** (period ending 2020-12-31): $26,581.0 million (26,581,000,000)
  - filing: 10-K 0001103982-23-000006 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398223000006/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2021 2020 $ change % change
  (in millions, except per share data)
> Net revenues $ 28,720 $ 26,581 $ 2,139 8.0 %
  Operating income 4,653 3,853 800 20.8 %
  Earnings from continuing operations 4,314 3,569 745 20.9 %

  Latin America $ 3,629 $ 2,797 $ 2,477
  AMEA 6,767 6,465 5,740
  Europe 11,420 11,156 10,207
  North America 9,680 8,302 8,157
> Net revenues $ 31,496 $ 28,720 $ 26,581
  For the Years Ended December 31,
  2022 2021 2020

  Markets Total Emerging
  Markets Developed
  Markets Total
  (in millions) (in millions)
> Net Revenue $ 10,132 $ 18,588 $ 28,720 $ 9,097 $ 17,484 $ 26,581
  Impact of currency 64 (536) (472) — — —
  Impact of acquisitions — (254) (254) — — —
```
- **MDLZ net_income FY2021** (period ending 2021-12-31): $4,300.0 million (4,300,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
  Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %
  Net earnings attributable to
> Mondelēz International 2,717 4,300 (1,583) (36.8) %
  Diluted earnings per share attributable to
  Mondelēz International 1.96 3.04 (1.08) (35.5) %

  Gain/(loss) on equity method investment transactions 465 (22) 742
  Equity method investment net earnings 160 385 393
  Net earnings 4,968 2,726 4,314
  less: Noncontrolling interest earnings (9) (9) (14)
> Net earnings attributable to Mondelēz International $ 4,959 $ 2,717 $ 4,300
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 3.64 $ 1.97 $ 3.06

  Interest Total
  Equity
  Balances at January 1, 2021 $ — $ 32,070 $ 28,402 $ (10,690) $ (22,204) $ 76 $ 27,654
  Comprehensive earnings/(losses):
> Net earnings — — 4,300 — — 14 4,314
  Other comprehensive earnings/
  (losses), net of income taxes — — — 66 — (16) 50
```
- **MDLZ revenue FY2021** (period ending 2021-12-31): $28,720.0 million (28,720,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2022 2021 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
  Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %

  Acquisitions (596) (620) (1,216)
  Currency 743 1,139 1,882
  Organic (Non-GAAP) $ 12,304 $ 19,360 $ 31,664
  For The Year Ended December 31, 2021
> Reported (GAAP) $ 10,132 $ 18,588 $ 28,720
  Divestitures (47) (486) (533)
  Organic (Non-GAAP) $ 10,085 $ 18,102 $ 28,187

  Latin America $ 5,006 $ 3,629 $ 2,797
  AMEA 7,075 6,767 6,465
  Europe 12,857 11,420 11,156
  North America 11,078 9,680 8,302
> Net revenues $ 36,016 $ 31,496 $ 28,720
  For the Years Ended December 31,
  2023 2022 2021
```

## H-2611-115  (generated)

**Q:** By how many percentage points did Meta Platforms's R&D as a share of revenue change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** 1.8777580285542994 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **META research_and_development FY2024** (period ending 2024-12-31): $43,873.0 million (43,873,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408

  Research and development
  Year Ended December 31,
  2025 2024 2023 2025 vs 2024 % change 2024 vs 2023 % change
  (in millions, except percentages)
> Research and development $ 57,372 $ 43,873 $ 38,483 31 % 14 %
  Percentage of revenue 29 % 27 % 29 %
  Research and development expenses in 2025 increased $13.50 billion, or 31%, compared to 2024. The increase was mostly due to higher employee compensation and infrastructure costs related to research and development, incl

  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
```
- **META revenue FY2024** (period ending 2024-12-31): $164,501.0 million (164,501,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  December 31, Year Ended
  December 31,
  2025 2024 % change 2025 2024 % change 2025 2024 % change
  (in millions, except percentages)
> Revenue $ 198,759 $ 162,355 22% $ 2,207 $ 2,146 3% $ 200,966 $ 164,501 22%
  Costs and expenses 96,290 75,246 28% 21,400 19,875 8% 117,690 95,121 24%
  Income (loss) from operations $ 102,469 $ 87,109 18% $ (19,193) $ (17,729) (8)% $ 83,276 $ 69,380 20%

  In this section, we discuss the results of our operations for the year ended December 31, 2025 compared to the year ended December 31, 2024. For a discussion of the year ended December 31, 2024 compared to the year ended
  The following table sets forth our consolidated statements of income data (in millions):
  Year Ended December 31,
  2025 2024 2023
> Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959

  Advertising $ 196,175 $ 160,633 $ 131,948 22 % 22 %
  Other revenue 2,584 1,722 1,058 50 % 63 %
  Family of Apps 198,759 162,355 133,006 22 % 22 %
  Reality Labs 2,207 2,146 1,896 3 % 13 %
> Total revenue $ 200,966 $ 164,501 $ 134,902 22 % 22 %
  Family of Apps
  FoA revenue in 2025 increased $36.40 billion, or 22%, compared to 2024. The increase was almost entirely driven by advertising revenue.
```
- **META research_and_development FY2025** (period ending 2025-12-31): $57,372.0 million (57,372,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408

  Research and development
  Year Ended December 31,
  2025 2024 2023 2025 vs 2024 % change 2024 vs 2023 % change
  (in millions, except percentages)
> Research and development $ 57,372 $ 43,873 $ 38,483 31 % 14 %
  Percentage of revenue 29 % 27 % 29 %
  Research and development expenses in 2025 increased $13.50 billion, or 31%, compared to 2024. The increase was mostly due to higher employee compensation and infrastructure costs related to research and development, incl

  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
```
- **META revenue FY2025** (period ending 2025-12-31): $200,966.0 million (200,966,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  December 31, Year Ended
  December 31,
  2025 2024 % change 2025 2024 % change 2025 2024 % change
  (in millions, except percentages)
> Revenue $ 198,759 $ 162,355 22% $ 2,207 $ 2,146 3% $ 200,966 $ 164,501 22%
  Costs and expenses 96,290 75,246 28% 21,400 19,875 8% 117,690 95,121 24%
  Income (loss) from operations $ 102,469 $ 87,109 18% $ (19,193) $ (17,729) (8)% $ 83,276 $ 69,380 20%

  In this section, we discuss the results of our operations for the year ended December 31, 2025 compared to the year ended December 31, 2024. For a discussion of the year ended December 31, 2024 compared to the year ended
  The following table sets forth our consolidated statements of income data (in millions):
  Year Ended December 31,
  2025 2024 2023
> Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959

  Advertising $ 196,175 $ 160,633 $ 131,948 22 % 22 %
  Other revenue 2,584 1,722 1,058 50 % 63 %
  Family of Apps 198,759 162,355 133,006 22 % 22 %
  Reality Labs 2,207 2,146 1,896 3 % 13 %
> Total revenue $ 200,966 $ 164,501 $ 134,902 22 % 22 %
  Family of Apps
  FoA revenue in 2025 increased $36.40 billion, or 22%, compared to 2024. The increase was almost entirely driven by advertising revenue.
```

## H-2611-116  (generated)

**Q:** By how many percentage points did 3M's net margin change from fiscal 2023 to fiscal 2024?

**Expected outcome:** answer

**Expected value:** 45.40407653390863 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MMM net_income FY2023** (period ending 2023-12-31): $-6,995.0 million (-6,995,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net income (loss) from continuing operations including noncontrolling interest 3,262 4,024 (8,386)
  Less: net income attributable to noncontrolling interest 12 15 16
  Net income (loss) from continuing operations attributable to 3M 3,250 4,009 (8,402)
  Net income from discontinued operations, net of taxes — 164 1,407
> Net income (loss) attributable to 3M $ 3,250 $ 4,173 $ (6,995)
  Earnings (loss) per share attributable to 3M common shareholders:
  Weighted average 3M common shares outstanding — basic 537.4 550.8 553.9

  3M Company and Subsidiaries
  Consolidated Statement of Comprehensive Income (Loss)
  Years ended December 31,
  (Millions) 2025 2024 2023
> Net income (loss) attributable to 3M $ 3,250 $ 4,173 $ (6,995)
  Net income attributable to noncontrolling interest 12 15 16
  Net income (loss) including noncontrolling interest 3,262 4,188 (6,979)

  Treasury stock
  Accumulated other comprehensive income (loss)
  Non-controlling interest
  Balance at December 31, 2022 $ 14,770 $ 6,700 $ 47,950 $ (33,255) $ (6,673) $ 48
> Net income (loss) (6,979) (6,995) 16
  Other comprehensive income (loss), net of tax (105) (105) —
  Dividends declared ($6.00 per share, Note 8) (3,311) (3,311)
```
- **MMM revenue FY2023** (period ending 2023-12-31): $24,610.0 million (24,610,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Adjustments for special items:
  Manufactured PFAS products (1,289) 205
  Adjusted amounts (non-GAAP measures) $ 7,212 $ 1,517 21.0 %
  Total Company
> GAAP amounts $ 24,610 $ (10,689) (43.4) % $ (11,271) $ (2,867) 25.4 % $ (8,402) $ (15.17)
  Adjustments for special items:
  Net costs for significant litigation — 14,869 15,245 3,615 11,630 21.00

  3M Company and Subsidiaries
  Consolidated Statement of Income (Loss)
  Years ended December 31,
  (Millions, except per share amounts) 2025 2024 2023
> Net sales $ 24,948 $ 24,575 $ 24,610
  Operating expenses
  Cost of sales 14,991 14,447 14,983

  Home Improvement 1,486 1,486 1,448
  Packaging and Expression 1,126 1,174 1,222
  Total Consumer Business segment 4,920 4,931 5,026
  Corporate and Other 372 303 127
> Total Company $ 24,948 $ 24,575 $ 24,610
  Net sales by geographic area (millions) 2025 2024 2023
  Americas $ 13,579 $ 13,405 $ 13,268
```
- **MMM net_income FY2024** (period ending 2024-12-31): $4,173.0 million (4,173,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net income (loss) from continuing operations including noncontrolling interest 3,262 4,024 (8,386)
  Less: net income attributable to noncontrolling interest 12 15 16
  Net income (loss) from continuing operations attributable to 3M 3,250 4,009 (8,402)
  Net income from discontinued operations, net of taxes — 164 1,407
> Net income (loss) attributable to 3M $ 3,250 $ 4,173 $ (6,995)
  Earnings (loss) per share attributable to 3M common shareholders:
  Weighted average 3M common shares outstanding — basic 537.4 550.8 553.9

  3M Company and Subsidiaries
  Consolidated Statement of Comprehensive Income (Loss)
  Years ended December 31,
  (Millions) 2025 2024 2023
> Net income (loss) attributable to 3M $ 3,250 $ 4,173 $ (6,995)
  Net income attributable to noncontrolling interest 12 15 16
  Net income (loss) including noncontrolling interest 3,262 4,188 (6,979)

  Reacquired stock (33) (33)
  Dividend to noncontrolling interest (3) (3)
  Issuances pursuant to stock options and benefit plans 264 (165) 429
  Balance at December 31, 2023 4,868 6,965 37,479 (32,859) (6,778) 61
> Net income 4,188 4,173 15
  Other comprehensive income (loss), net of tax 462 463 (1)
  Solventum spin-off (2,167) (2,751) 584
```
- **MMM revenue FY2024** (period ending 2024-12-31): $24,575.0 million (24,575,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024
  GAAP
  Adjusted(a) GAAP
  Adjusted(a)
> Net sales (millions) $ 24,948 $ 24,279 $ 24,575 $ 23,630
  Total sales change 1.5 % 2.7 % (0.1) % 1.3 %
  Organic sales change(b) 0.9 % 2.1 % (0.2) % 1.2 %

  Total sales change 1.3 % 1.4 % 2.4 % 1.5 %
  2024
  Americas Asia Pacific
  EMEA Worldwide
> Net sales (millions) $ 13,405 $ 6,994 $ 4,176 $ 24,575
  % of worldwide sales 54.5 % 28.5 % 17.0 % 100.0 %
  Components of net sales change:

  Adjustments for special items:
  Manufactured PFAS products (945) 144
  Adjusted amounts (non-GAAP measures) $ 7,435 $ 1,722 23.2 %
  Total Company
> GAAP amounts $ 24,575 $ 4,822 19.6 % $ 4,819 $ 804 16.7 % $ 4,009 $ 7.26
  Adjustments for special items:
  Net costs for significant litigation — 81 800 68 732 1.32
```

## H-2611-117  (generated)

**Q:** By how many percentage points did Mondelēz International's operating margin change from fiscal 2022 to fiscal 2023?

**Expected outcome:** answer

**Expected value:** 4.056071317384749 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ operating_income FY2022** (period ending 2022-12-31): $3,534.0 million (3,534,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
  Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
> Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to
  Mondelēz International 4,959 2,717 2,242 82.5 %

  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions)
> Operating Income $ 5,502 $ 3,534 $ 1,968 55.7 %
  Simplify to Grow Program (2) 131 122 9
  Intangible asset impairment charges (3) 26 101 (75)

  General corporate expenses (330) (356) (245)
  Amortization of intangible assets (153) (151) (132)
  Gain on acquisition and divestitures 4 108 —
  Acquisition-related costs (3) — (330)
> Operating income $ 6,345 $ 5,502 $ 3,534
  48
  Table of Contents
```
- **MDLZ revenue FY2022** (period ending 2022-12-31): $31,496.0 million (31,496,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to

  Acquisitions (507) (529) (1,036)
  Currency 1,138 (42) 1,096
  Organic (Non-GAAP) $ 14,635 $ 20,935 $ 35,570
  For The Year Ended December 31, 2022
> Reported (GAAP) $ 12,184 $ 19,312 $ 31,496
  Divestitures (27) (471) (498)
  Organic (Non-GAAP) $ 12,157 $ 18,841 $ 30,998

  Latin America $ 4,926 $ 5,006 $ 3,629
  AMEA 7,296 7,075 6,767
  Europe 13,309 12,857 11,420
  North America 10,910 11,078 9,680
> Net revenues $ 36,441 $ 36,016 $ 31,496
  For the Years Ended December 31,
  2024 2023 2022
```
- **MDLZ operating_income FY2023** (period ending 2023-12-31): $5,502.0 million (5,502,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Selling, general and administrative expenses (7,173) (7,439) (8,002)
  Asset impairments and exit costs (85) (324) (217)
  Gain on divestitures and acquisition 13 4 108
  Amortization of intangible assets (142) (153) (151)
> Operating income 3,548 6,345 5,502
  Benefit plan non-service (expense)/income (252) 96 82
  Interest and other expense, net (282) (180) (310)

  Mark-to-market gains from derivatives 189
  General corporate expenses (356)
  Amortization of intangible assets (151)
  Gain on divestiture 108
> Operating income $ 5,502
  (1) SG&A for all reportable segments includes: Advertising & consumer expenses and overhead expenses.
  107
```
- **MDLZ revenue FY2023** (period ending 2023-12-31): $36,016.0 million (36,016,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Consolidated Statements of Earnings
  For the Years Ended December 31
  (in millions of U.S. dollars, except per share data)
  2025 2024 2023
> Net revenues $ 38,537 $ 36,441 $ 36,016
  Cost of sales (27,602) (22,184) (22,252)
  Gross profit 10,935 14,257 13,764

  Operating income $ 6,345
  For The Year Ended December 31, 2023
  (in millions)
  Latin America AMEA Europe North America Total
> Net revenues $ 5,006 $ 7,075 $ 12,857 $ 11,078 $ 36,016
  Segment cost of sales (3,284) (4,320) (8,359) (6,474) (22,437)
  Segment selling, general and administrative expenses (1) (1,193) (1,642) (2,520) (2,512) (7,867)

  (in millions)
  Net revenues:
  United States $ 9,343 $ 9,469 $ 9,581
  Other 29,194 26,972 26,435
> Total net revenues $ 38,537 $ 36,441 $ 36,016
  As of December 31,
  2025 2024 2023
```

## H-2611-118  (generated)

**Q:** By how many percentage points did Johnson & Johnson's net margin change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** -0.32614130784456297 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **JNJ net_income FY2019** (period ending 2018-12-30): $15,297.0 million (15,297,000,000)
  - filing: 10-K 0000200406-21-000008 -> https://www.sec.gov/Archives/edgar/data/200406/000020040621000008/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other (income) expense, net 2,899 2,525 1,405
  Restructuring (Note 20) 247 266 251
  Earnings before provision for taxes on income 16,497 17,328 17,999
  Provision for taxes on income (Note 8) 1,783 2,209 2,702
> Net earnings $ 14,714 15,119 15,297
  Net earnings per share (Notes 1 and 15)
  Basic $ 5.59 5.72 5.70

  JOHNSON & JOHNSON AND SUBSIDIARIES
  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (Dollars in Millions) (Note 1)
  2020 2019 2018
> Net earnings $ 14,714 15,119 15,297
  Other comprehensive income (loss), net of tax
  Foreign currency translation (233) 164 (1,518)

  Stock
  Amount
  Balance, December 31, 2017 $ 60,160 101,793 (13,199) 3,120 (31,554)
  Cumulative adjustment(1) (486) (254) (232)
> Net earnings 15,297 15,297
  Cash dividends paid ($3.54 per share) (9,494) (9,494)
  Employee compensation and stock option plans 1,949 (1,111) 3,060
```
- **JNJ revenue FY2019** (period ending 2018-12-30): $81,581.0 million (81,581,000,000)
  - filing: 10-K 0000200406-21-000008 -> https://www.sec.gov/Archives/edgar/data/200406/000020040621000008/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  JOHNSON & JOHNSON AND SUBSIDIARIES
  CONSOLIDATED STATEMENTS OF EARNINGS
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2020 2019 2018
> Sales to customers $ 82,584 82,059 81,581
  Cost of products sold 28,427 27,556 27,091
  Gross profit 54,157 54,503 54,490

  Worldwide 22,959 25,963 26,994 (11.6) (3.8)
  WORLDWIDE
  U.S. 43,133 42,097 41,884 2.5 0.5
  International 39,451 39,962 39,697 (1.3) 0.7
> Worldwide $ 82,584 82,059 81,581 0.6 % 0.6
  (3)Previously referred to as Spine & Other
  *Certain prior year amounts have been reclassified to conform to current year presentation

  United States $ 43,133 42,097 41,884 $ 49,951 41,528
  Europe 18,980 18,466 18,753 49,363 48,015
  Western Hemisphere excluding U.S. 5,335 5,941 6,113 2,734 2,862
  Asia-Pacific, Africa 15,136 15,555 14,831 5,484 5,486
> Segments total 82,584 82,059 81,581 107,532 97,891
  General corporate 1,029 1,049
  Other non long-lived assets 66,333 58,788
```
- **JNJ net_income FY2020** (period ending 2019-12-29): $15,119.0 million (15,119,000,000)
  - filing: 10-K 0000200406-22-000022 -> https://www.sec.gov/Archives/edgar/data/200406/000020040622000022/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other (income) expense, net 489 2,899 2,525
  Restructuring (Note 20) 252 247 266
  Earnings before provision for taxes on income 22,776 16,497 17,328
  Provision for taxes on income (Note 8) 1,898 1,783 2,209
> Net earnings $ 20,878 14,714 15,119
  Net earnings per share (Notes 1 and 15)
  Basic $ 7.93 5.59 5.72

  JOHNSON & JOHNSON AND SUBSIDIARIES
  CONSOLIDATED STATEMENTS OF COMPREHENSIVE INCOME
  (Dollars in Millions) (Note 1)
  2021 2020 2019
> Net earnings $ 20,878 14,714 15,119
  Other comprehensive income (loss), net of tax
  Foreign currency translation (1,079) (233) 164

  Issued Amount Treasury
  Stock
  Amount
  Balance, December 30, 2018 $ 59,752 106,216 (15,222) 3,120 (34,362)
> Net earnings 15,119 15,119
  Cash dividends paid ($3.75 per share) (9,917) (9,917)
  Employee compensation and stock option plans 1,933 (758) 2,691
```
- **JNJ revenue FY2020** (period ending 2019-12-29): $82,059.0 million (82,059,000,000)
  - filing: 10-K 0000200406-22-000022 -> https://www.sec.gov/Archives/edgar/data/200406/000020040622000022/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  JOHNSON & JOHNSON AND SUBSIDIARIES
  CONSOLIDATED STATEMENTS OF EARNINGS
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2021 2020 2019
> Sales to customers $ 93,775 82,584 82,059
  Cost of products sold 29,855 28,427 27,556
  Gross profit 63,920 54,157 54,503

  Worldwide 27,060 22,959 25,963 17.9 (11.6)
  WORLDWIDE
  U.S. 47,156 43,133 42,097 9.3 2.5
  International 46,619 39,451 39,962 18.2 (1.3)
> Worldwide $ 93,775 82,584 82,059 13.6 % 0.6
  *Certain prior year amounts have been reclassified to conform to current year presentation
  **Percentage greater than 100% or not meaningful

  United States $ 47,156 43,133 42,097 $ 48,586 49,951
  Europe 23,594 18,980 18,466 43,257 49,363
  Western Hemisphere excluding U.S. 5,750 5,335 5,941 2,708 2,734
  Asia-Pacific, Africa 17,275 15,136 15,555 5,035 5,484
> Segments total 93,775 82,584 82,059 99,586 107,532
  General corporate 1,014 1,029
  Other non long-lived assets 81,418 66,333
```

## H-2611-119  (generated)

**Q:** By how many percentage points did FedEx's net margin change from fiscal 2019 to fiscal 2020?

**Expected outcome:** answer

**Expected value:** 1.0830983360778812 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **FDX net_income FY2019** (period ending 2019-05-31): $540.0 million (540,000,000)
  - filing: 10-K 0001564590-21-037031 -> https://www.sec.gov/Archives/edgar/data/1048911/000156459021037031/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  5,231
  $
  1,286
  $
> 540
  BASIC EARNINGS PER COMMON SHARE
  $

  5,231
  $
  1,286
  $
> 540
  OTHER COMPREHENSIVE LOSS:
  Foreign currency translation adjustments, net of tax expense of $13 in

  5,231
  $
  1,286
  $
> 540
  Adjustments to reconcile net income to cash provided by operating
  activities:
```
- **FDX revenue FY2019** (period ending 2019-05-31): $69,693.0 million (69,693,000,000)
  - filing: 10-K 0001564590-21-037031 -> https://www.sec.gov/Archives/edgar/data/1048911/000156459021037031/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  83,959
  $
  69,217
  $
> 69,693
  OPERATING EXPENSES:
  Salaries and employee benefits

  20,522
  7,582
  22
  4,236
> 69,693
  Depreciation and amortization
  2021

  83,959
  $
  69,217
  $
> 69,693
  GEOGRAPHICAL INFORMATION(5)
  Revenue:
```
- **FDX net_income FY2020** (period ending 2020-05-31): $1,286.0 million (1,286,000,000)
  - filing: 10-K 0000950170-22-012762 -> https://www.sec.gov/Archives/edgar/data/1048911/000095017022012762/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  3,826
  $
  5,231
  $
> 1,286
  BASIC EARNINGS PER COMMON SHARE
  $

  3,826
  $
  5,231
  $
> 1,286
  OTHER COMPREHENSIVE INCOME (LOSS):
  Foreign currency translation adjustments, net of tax benefit of

  3,826
  $
  5,231
  $
> 1,286
  Adjustments to reconcile net income to cash provided by operating
  activities:
```
- **FDX revenue FY2020** (period ending 2020-05-31): $69,217.0 million (69,217,000,000)
  - filing: 10-K 0000950170-22-012762 -> https://www.sec.gov/Archives/edgar/data/1048911/000095017022012762/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  93,512
  $
  83,959
  $
> 69,217
  OPERATING EXPENSES:
  Salaries and employee benefits

  22,733
  7,102
  22
  3,847
> 69,217
  Depreciation and amortization
  2022

  93,512
  $
  83,959
  $
> 69,217
  GEOGRAPHICAL INFORMATION(4)
  Revenue:
```

## H-2611-120  (generated)

**Q:** By how many percentage points did UnitedHealth Group's net margin change from fiscal 2024 to fiscal 2025?

**Expected outcome:** answer

**Expected value:** -0.9050739560590313 pp  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **UNH net_income FY2024** (period ending 2024-12-31): $14,405.0 million (14,405,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings before income taxes 14,697 20,071 29,112 (5,374) (27)
  Provision for income taxes (1,890) (4,829) (5,968) 2,939 (61)
  Net earnings 12,807 15,242 23,144 (2,435) (16)
  Earnings attributable to noncontrolling interests (751) (837) (763) 86 (10)
> Net earnings attributable to UnitedHealth Group common shareholders $ 12,056 $ 14,405 $ 22,381 $ (2,349) (16) %
  Diluted earnings per share attributable to UnitedHealth Group common shareholders $ 13.23 $ 15.51 $ 23.86 $ (2.28) (15) %
  Medical care ratio (a) 89.1 % 85.5 % 83.2 % 3.6 %

  Earnings before income taxes 14,697 20,071 29,112
  Provision for income taxes (1,890) (4,829) (5,968)
  Net earnings 12,807 15,242 23,144
  Earnings attributable to noncontrolling interests (751) (837) (763)
> Net earnings attributable to UnitedHealth Group common shareholders $ 12,056 $ 14,405 $ 22,381
  Earnings per share attributable to UnitedHealth Group common shareholders:
  Basic $ 13.28 $ 15.64 $ 24.12

  Redeemable noncontrolling interests fair value and other adjustments (201) (201)
  Acquisition and other adjustments of nonredeemable noncontrolling interests 1,928 1,928
  Distributions to nonredeemable noncontrolling interests (516) (516)
  Balance at December 31, 2023 924 9 — 95,774 (1,971) (5,056) 5,665 94,421
> Net earnings 14,405 663 15,068
  Other comprehensive (loss) income (255) 3,895 3,640
  Issuances of common stock, and related tax effects 8 — 1,485 1,485
```
- **UNH revenue FY2024** (period ending 2024-12-31): $400,278.0 million (400,278,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```
- **UNH net_income FY2025** (period ending 2025-12-31): $12,056.0 million (12,056,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Earnings before income taxes 14,697 20,071 29,112 (5,374) (27)
  Provision for income taxes (1,890) (4,829) (5,968) 2,939 (61)
  Net earnings 12,807 15,242 23,144 (2,435) (16)
  Earnings attributable to noncontrolling interests (751) (837) (763) 86 (10)
> Net earnings attributable to UnitedHealth Group common shareholders $ 12,056 $ 14,405 $ 22,381 $ (2,349) (16) %
  Diluted earnings per share attributable to UnitedHealth Group common shareholders $ 13.23 $ 15.51 $ 23.86 $ (2.28) (15) %
  Medical care ratio (a) 89.1 % 85.5 % 83.2 % 3.6 %

  Earnings before income taxes 14,697 20,071 29,112
  Provision for income taxes (1,890) (4,829) (5,968)
  Net earnings 12,807 15,242 23,144
  Earnings attributable to noncontrolling interests (751) (837) (763)
> Net earnings attributable to UnitedHealth Group common shareholders $ 12,056 $ 14,405 $ 22,381
  Earnings per share attributable to UnitedHealth Group common shareholders:
  Basic $ 13.28 $ 15.64 $ 24.12

  Redeemable noncontrolling interests fair value and other adjustments (53) (53)
  Acquisition and other adjustments of nonredeemable noncontrolling interests 26 26
  Distributions to nonredeemable noncontrolling interests (744) (744)
  Balance at December 31, 2024 915 9 — 96,036 (2,226) (1,161) 5,610 98,268
> Net earnings 12,056 677 12,733
  Other comprehensive income 1,148 178 1,326
  Issuances of common stock, and related tax effects 3 — 649 649
```
- **UNH revenue FY2025** (period ending 2025-12-31): $447,567.0 million (447,567,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```

## H-2611-121  (generated)

**Q:** What was Danaher's operating margin in fiscal 2023?

**Expected outcome:** answer

**Expected value:** 21.77480117203851 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **DHR operating_income FY2023** (period ending 2023-12-31): $5,202.0 million (5,202,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Gross profit 14,523 14,206 14,034
  Operating costs:
  Selling, general and administrative expenses (8,235) (7,759) (7,329)
  Research and development expenses (1,598) (1,584) (1,503)
> Operating profit 4,690 4,863 5,202
  Nonoperating income (expense):
  Other income (expense), net (222) (56) (175)

  Depreciation (162) (129) (379) (670) (5) (675)
  Amortization of intangible assets (864) (429) (198) (1,491) — (1,491)
  Impairments(b) (54) — (23) (77) — (77)
  Other segment items(c) (4,183) (5,374) (6,571) (16,128) (317) (16,445)
> Operating profit $ 1,909 $ 1,209 $ 2,406 $ 5,524 $ (322) $ 5,202
  (a) Other consists of unallocated corporate costs and other costs not considered part of management's evaluation of reportable segment operating performance.
  (b) For information on the impairments, refer to Note 10.
```
- **DHR revenue FY2023** (period ending 2023-12-31): $23,890.0 million (23,890,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Biotechnology $ 7,293 $ 6,759 $ 7,172
  Life Sciences 7,334 7,329 7,141
  Diagnostics 9,941 9,787 9,577
> Total $ 24,568 $ 23,875 $ 23,890
  For information regarding the Company's sales by geographical region, refer to Note 5 to the accompanying Consolidated Financial Statements.
  BIOTECHNOLOGY

  •2025 resolution of an acquisition contingency - 10 basis points
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2025 2024 2023
> Sales $ 24,568 $ 23,875 $ 23,890
  Cost of sales (10,045) (9,669) (9,856)
  Gross profit $ 14,523 $ 14,206 $ 14,034

  The year-over-year decrease in gross profit margin during 2025 as compared with 2024 was due primarily to the impact of currency exchange rates, tariff costs and the 2025 impairment charges discussed above, net of the ne
  OPERATING EXPENSES
  Year Ended December 31
  ($ in millions) 2025 2024 2023
> Sales $ 24,568 $ 23,875 $ 23,890
  Selling, general and administrative ("SG&A") expenses (8,235) (7,759) (7,329)
  Research and development expenses (1,598) (1,584) (1,503)
```

## H-2611-122  (generated)

**Q:** What was Mondelēz International's gross margin in fiscal 2021?

**Expected outcome:** answer

**Expected value:** 39.18523676880223 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ gross_profit FY2021** (period ending 2021-12-31): $11,254.0 million (11,254,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (in millions of U.S. dollars, except per share data)
  2023 2022 2021
  Net revenues $ 36,016 $ 31,496 $ 28,720
  Cost of sales (22,252) (20,184) (17,466)
> Gross profit 13,764 11,312 11,254
  Selling, general and administrative expenses (8,002) (7,384) (6,263)
  Asset impairment and exit costs (217) (262) (212)
```
- **MDLZ revenue FY2021** (period ending 2021-12-31): $28,720.0 million (28,720,000,000)
  - filing: 10-K 0001103982-24-000019 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398224000019/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2022 2021 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 31,496 $ 28,720 $ 2,776 9.7 %
  Operating income 3,534 4,653 (1,119) (24.0) %
  Earnings from continuing operations 2,726 4,314 (1,588) (36.8) %

  Acquisitions (596) (620) (1,216)
  Currency 743 1,139 1,882
  Organic (Non-GAAP) $ 12,304 $ 19,360 $ 31,664
  For The Year Ended December 31, 2021
> Reported (GAAP) $ 10,132 $ 18,588 $ 28,720
  Divestitures (47) (486) (533)
  Organic (Non-GAAP) $ 10,085 $ 18,102 $ 28,187

  Latin America $ 5,006 $ 3,629 $ 2,797
  AMEA 7,075 6,767 6,465
  Europe 12,857 11,420 11,156
  North America 11,078 9,680 8,302
> Net revenues $ 36,016 $ 31,496 $ 28,720
  For the Years Ended December 31,
  2023 2022 2021
```

## H-2611-123  (generated)

**Q:** What was Intuitive Surgical's net margin in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 28.376404661837906 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG net_income FY2025** (period ending 2025-12-31): $2,856.0 million (2,856,000,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing
- **ISRG revenue FY2025** (period ending 2025-12-31): $10,064.7 million (10,064,700,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Instruments and accessories $ 6,018.9 $ 5,079.0 $ 4,276.6
  Systems 2,473.7 1,966.0 1,679.7
  Total product revenue 8,492.6 7,045.0 5,956.3
  Service 1,572.1 1,307.1 1,167.8
> Total revenue $ 10,064.7 $ 8,352.1 $ 7,124.1
  U.S. $ 6,815.8 $ 5,589.4 $ 4,688.6
  OUS 3,248.9 2,762.7 2,435.5

  Service 1,572.1 1,307.1 1,167.8
  Total revenue $ 10,064.7 $ 8,352.1 $ 7,124.1
  U.S. $ 6,815.8 $ 5,589.4 $ 4,688.6
  OUS 3,248.9 2,762.7 2,435.5
> Total revenue $ 10,064.7 $ 8,352.1 $ 7,124.1
  % of Revenue — U.S. 68% 67% 66%
  % of Revenue — OUS 32% 33% 34%

  2025 2024 2023
  Revenue:
  Product $ 8,492.6 $ 7,045.0 $ 5,956.3
  Service 1,572.1 1,307.1 1,167.8
> Total revenue 10,064.7 8,352.1 7,124.1
  Cost of revenue:
  Product 2,866.1 2,313.1 2,041.8
```

## H-2611-124  (generated)

**Q:** What was Intuitive Surgical's gross margin in fiscal 2019?

**Expected outcome:** answer

**Expected value:** 69.44735960701126 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG gross_profit FY2019** (period ending 2019-12-31): $3,110.2 million (3,110,200,000)
  - filing: 10-K 0001035267-22-000014 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526722000014/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Service 287.5 5 % 266.9 6 % 249.2 6 %
  Total cost of revenue 1,751.6 31 % 1,497.2 34 % 1,368.3 31 %
  Product gross profit 3,329.8 58 % 2,404.3 55 % 2,635.2 59 %
  Service gross profit 628.7 11 % 456.9 11 % 475.0 10 %
> Gross profit 3,958.5 69 % 2,861.2 66 % 3,110.2 69 %
  Operating expenses:
  Selling, general and administrative 1,466.5 25 % 1,216.3 28 % 1,178.4 26 %

  Cost of revenue:
  Product 1,464.1 1,230.3 1,119.1
  Service 287.5 266.9 249.2
  Total cost of revenue 1,751.6 1,497.2 1,368.3
> Gross profit 3,958.5 2,861.2 3,110.2
  Operating expenses:
  Selling, general and administrative 1,466.5 1,216.3 1,178.4
```
- **ISRG revenue FY2019** (period ending 2019-12-31): $4,478.5 million (4,478,500,000)
  - filing: 10-K 0001035267-22-000014 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526722000014/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  revenue
  Revenue:
  Product $ 4,793.9 84 % $ 3,634.6 83 % $ 3,754.3 84 %
  Service 916.2 16 % 723.8 17 % 724.2 16 %
> Total revenue 5,710.1 100 % 4,358.4 100 % 4,478.5 100 %
  Cost of revenue:
  Product 1,464.1 26 % 1,230.3 28 % 1,119.1 25 %

  Instruments and accessories $ 3,100.5 $ 2,455.7 $ 2,408.2
  Systems 1,693.4 1,178.9 1,346.1
  Total product revenue 4,793.9 3,634.6 3,754.3
  Services 916.2 723.8 724.2
> Total revenue $ 5,710.1 $ 4,358.4 $ 4,478.5
  U.S. $ 3,853.2 $ 2,962.7 $ 3,129.5
  OUS 1,856.9 1,395.7 1,349.0

  Services 916.2 723.8 724.2
  Total revenue $ 5,710.1 $ 4,358.4 $ 4,478.5
  U.S. $ 3,853.2 $ 2,962.7 $ 3,129.5
  OUS 1,856.9 1,395.7 1,349.0
> Total revenue $ 5,710.1 $ 4,358.4 $ 4,478.5
  % of Revenue - U.S. 67 % 68 % 70 %
  % of Revenue - OUS 33 % 32 % 30 %
```

## H-2611-125  (generated)

**Q:** What was UnitedHealth Group's operating margin in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 4.237130977038075 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **UNH operating_income FY2025** (period ending 2025-12-31): $18,964.0 million (18,964,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Operating income (income statement, for the fiscal year)
  - Also called: operating income, operating profit, income from operations, operating loss
  - Not the same as: IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest (pre-tax income)
  - Not the same as: GrossProfit (before operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating costs 59,592 53,013 54,628 6,579 12
  Cost of products sold 50,655 46,694 38,770 3,961 8
  Depreciation and amortization 4,361 4,099 3,972 262 6
  Total operating costs 428,603 367,991 339,264 60,612 16
> Earnings from operations 18,964 32,287 32,358 (13,323) (41)
  Interest expense (4,002) (3,906) (3,246) (96) 2
  Loss on sale of subsidiary and subsidiaries held for sale (265) (8,310) — 8,045 (97)

  Optum Health (278) 7,770 6,560 (8,048) (104)
  Optum Insight 2,624 3,097 4,268 (473) (15)
  Optum Rx 7,193 5,836 5,115 1,357 23
  Optum 9,539 16,703 15,943 (7,164) (43)
> Consolidated earnings from operations $ 18,964 $ 32,287 $ 32,358 $ (13,323) (41) %
  Operating margin
  UnitedHealthcare 2.7 % 5.2 % 5.8 % (2.5) %

  Operating costs 59,592 53,013 54,628
  Cost of products sold 50,655 46,694 38,770
  Depreciation and amortization 4,361 4,099 3,972
  Total operating costs 428,603 367,991 339,264
> Earnings from operations 18,964 32,287 32,358
  Interest expense (4,002) (3,906) (3,246)
  Loss on sale of subsidiary and subsidiaries held for sale (265) (8,310) —
```
- **UNH revenue FY2025** (period ending 2025-12-31): $447,567.0 million (447,567,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```

## H-2611-126  (generated)

**Q:** What was Intuitive Surgical's R&D as a share of revenue in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 13.71271895690904 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG research_and_development FY2024** (period ending 2024-12-31): $1,145.3 million (1,145,300,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Research and development (1) $ 1,311.8 $ 1,145.3 $ 998.8 $ 166.5 15 % $ 146.5 15 %
  % of Total revenue 13% 14% 14%
  ________

  Total cost of revenue 3,422.4 2,717.9 2,394.6
  Gross profit 6,642.3 5,634.2 4,729.5
  Operating expenses:
  Selling, general and administrative 2,385.0 2,140.0 1,963.9
> Research and development 1,311.8 1,145.3 998.8
  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
```
- **ISRG revenue FY2024** (period ending 2024-12-31): $8,352.1 million (8,352,100,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Instruments and accessories $ 6,018.9 $ 5,079.0 $ 4,276.6
  Systems 2,473.7 1,966.0 1,679.7
  Total product revenue 8,492.6 7,045.0 5,956.3
  Service 1,572.1 1,307.1 1,167.8
> Total revenue $ 10,064.7 $ 8,352.1 $ 7,124.1
  U.S. $ 6,815.8 $ 5,589.4 $ 4,688.6
  OUS 3,248.9 2,762.7 2,435.5

  Service 1,572.1 1,307.1 1,167.8
  Total revenue $ 10,064.7 $ 8,352.1 $ 7,124.1
  U.S. $ 6,815.8 $ 5,589.4 $ 4,688.6
  OUS 3,248.9 2,762.7 2,435.5
> Total revenue $ 10,064.7 $ 8,352.1 $ 7,124.1
  % of Revenue — U.S. 68% 67% 66%
  % of Revenue — OUS 32% 33% 34%

  2025 2024 2023
  Revenue:
  Product $ 8,492.6 $ 7,045.0 $ 5,956.3
  Service 1,572.1 1,307.1 1,167.8
> Total revenue 10,064.7 8,352.1 7,124.1
  Cost of revenue:
  Product 2,866.1 2,313.1 2,041.8
```

## H-2611-127  (generated)

**Q:** What was Palo Alto Networks's gross margin in fiscal 2019?

**Expected outcome:** answer

**Expected value:** 72.1202924541316 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **PANW gross_profit FY2019** (period ending 2019-07-31): $2,091.2 million (2,091,200,000)
  - filing: 10-K 0001327567-21-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756721000029/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cost of revenue:
  Product 308.5 7.2 % 294.4 8.6 % 315.9 10.9 %
  Subscription and support 966.4 22.8 % 705.1 20.7 % 492.5 17.0 %
  Total cost of revenue(1) 1,274.9 30.0 % 999.5 29.3 % 808.4 27.9 %
> Total gross profit 2,981.2 70.0 % 2,408.9 70.7 % 2,091.2 72.1 %
  Operating expenses:
  Research and development 1,140.4 26.8 % 768.1 22.5 % 539.5 18.6 %

  Margin
  (dollars in millions)
  Product $ 811.8 72.5 % $ 769.8 72.3 % $ 780.3 71.2 %
  Subscription and support 2,169.4 69.2 % 1,639.1 69.9 % 1,310.9 72.7 %
> Total gross profit $ 2,981.2 70.0 % $ 2,408.9 70.7 % $ 2,091.2 72.1 %
  - 49 -
  Table of Contents

  Cost of revenue:
  Product 308.5 294.4 315.9
  Subscription and support 966.4 705.1 492.5
  Total cost of revenue 1,274.9 999.5 808.4
> Total gross profit 2,981.2 2,408.9 2,091.2
  Operating expenses:
  Research and development 1,140.4 768.1 539.5
```
- **PANW revenue FY2019** (period ending 2019-07-31): $2,899.6 million (2,899,600,000)
  - filing: 10-K 0001327567-21-000029 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756721000029/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash, cash equivalents, and investments $ 3,789.4 $ 4,302.2
  Year Ended July 31,
  2021 2020 2019
  (dollars in millions)
> Total revenue $ 4,256.1 $ 3,408.4 $ 2,899.6
  Total revenue year-over-year percentage increase 24.9 % 17.5 % 27.5 %
  Gross margin 70.0 % 70.7 % 72.1 %

  Year Ended July 31,
  2021 2020 2019
  (in millions)
  Billings:
> Total revenue $ 4,256.1 $ 3,408.4 $ 2,899.6
  Add: change in total deferred revenue, net of acquired deferred revenue 1,196.1 893.3 590.2
  Billings $ 5,452.2 $ 4,301.7 $ 3,489.8

  (dollars in millions)
  Revenue:
  Product $ 1,120.3 26.3 % $ 1,064.2 31.2 % $ 1,096.2 37.8 %
  Subscription and support 3,135.8 73.7 % 2,344.2 68.8 % 1,803.4 62.2 %
> Total revenue 4,256.1 100.0 % 3,408.4 100.0 % 2,899.6 100.0 %
  Cost of revenue:
  Product 308.5 7.2 % 294.4 8.6 % 315.9 10.9 %
```

## H-2611-128  (generated)

**Q:** What was FedEx's net margin in fiscal 2025?

**Expected outcome:** answer

**Expected value:** 4.653913518185747 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **FDX net_income FY2025** (period ending 2025-05-31): $4,092.0 million (4,092,000,000)
  - filing: 10-K 0001048911-26-000105 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891126000105/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Operating margin:
  Federal Express segment 7.2 % 6.5 % 70 bp
  FedEx Freight segment 7.0 % 16.7 % (970) bp
  Consolidated operating margin 5.8 % 5.9 % (10) bp
> Consolidated net income $ 4,433 $ 4,092 8
  Diluted earnings per share $ 18.55 $ 16.81 10
  The following table shows changes in revenue and operating income results by reportable segment for 2026 compared to 2025 (in millions):

  LIQUIDITY
  Cash and cash equivalents totaled $13.3 billion at May 31, 2026, compared to $5.5 billion at May 31, 2025. The following table provides a summary of our cash flows for the years ended May 31 (in millions):
  2026 2025
  Operating activities:
> Net income $ 4,433 $ 4,092
  Retirement plans mark-to-market adjustments (647) (515)
  Asset impairment charges 23 21

  Capital expenditures (3,809) (4,055)
  Purchase of investments (682) (262)
  Proceeds from sale of investments 483 110
  Proceeds from asset dispositions and other investments 97 115
> Cash used in investing activities (3,911) (4,092)
  Financing activities:
  Proceeds from debt issuances 5,289 —
```
- **FDX revenue FY2025** (period ending 2025-05-31): $87,926.0 million (87,926,000,000)
  - filing: 10-K 0001048911-26-000105 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891126000105/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  -42-
  CONSOLIDATED RESULTS
  The following table compares summary operating results (dollars in millions, except per share amounts) for the years ended May 31:
  2026 2025 Percent Change
> Consolidated revenue $ 94,720 $ 87,926 8
  Operating income (loss):
  Federal Express segment 5,912 4,885 21

  CONSOLIDATED STATEMENTS OF INCOME
  (IN MILLIONS, EXCEPT PER SHARE AMOUNTS)
  Years ended May 31,
  2026 2025 2024
> REVENUE $ 94,720 $ 87,926 $ 87,693
  OPERATING EXPENSES:
  Salaries and employee benefits 33,844 31,232 30,961

  2026 2025 2024
  Reconciliation of segment revenue:
  Total Federal Express and FedEx Freight revenue $ 91,068 $ 84,196 $ 84,092
  Other revenues(1) 3,652 3,730 3,601
> Total consolidated revenue $ 94,720 $ 87,926 $ 87,693
  Reconciliation of segment operating income to income before income taxes:
  Total Federal Express and FedEx Freight operating income $ 6,528 $ 6,374 $ 6,640
```

## H-2611-129  (generated)

**Q:** What was Mondelēz International's net margin in fiscal 2022?

**Expected outcome:** answer

**Expected value:** 8.626492252984507 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MDLZ net_income FY2022** (period ending 2022-12-31): $2,717.0 million (2,717,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Net income attributable to the company (income statement, for the fiscal year)
  - Also called: net income, net earnings, profit, net loss, bottom line, earnings
  - Not the same as: NetIncomeLossAvailableToCommonStockholdersBasic (after preferred dividends; an EPS numerator)
  - Not the same as: ComprehensiveIncomeNetOfTax (includes other comprehensive income)
  - Not the same as: OperatingIncomeLoss (before non-operating items and taxes)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (in millions, except per share data)
  Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to
> Mondelēz International 4,959 2,717 2,242 82.5 %
  Diluted earnings per share attributable to
  Mondelēz International 3.62 1.96 1.66 84.7 %

  (Loss)/gain on equity method investment transactions (337) 465 (22)
  Equity method investment net earnings 168 160 385
  Net earnings 4,623 4,968 2,726
  less: Noncontrolling interest earnings (12) (9) (9)
> Net earnings attributable to Mondelēz International $ 4,611 $ 4,959 $ 2,717
  Per share data:
  Basic earnings per share attributable to Mondelēz International $ 3.44 $ 3.64 $ 1.97

  Interest Total
  Equity
  Balances at January 1, 2022 $ — $ 32,097 $ 30,806 $ (10,624) $ (24,010) $ 54 $ 28,323
  Comprehensive earnings/(losses):
> Net earnings — — 2,717 — — 9 2,726
  Other comprehensive earnings/
  (losses), net of income taxes — — — (323) — (14) (337)
```
- **MDLZ revenue FY2022** (period ending 2022-12-31): $31,496.0 million (31,496,000,000)
  - filing: 10-K 0001103982-25-000030 -> https://www.sec.gov/Archives/edgar/data/1103982/000110398225000030/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  For the Years Ended
  December 31,
  2023 2022 $ Change % Change
  (in millions, except per share data)
> Net revenues $ 36,016 $ 31,496 $ 4,520 14.4 %
  Operating income 5,502 3,534 1,968 55.7 %
  Net earnings attributable to

  Acquisitions (507) (529) (1,036)
  Currency 1,138 (42) 1,096
  Organic (Non-GAAP) $ 14,635 $ 20,935 $ 35,570
  For The Year Ended December 31, 2022
> Reported (GAAP) $ 12,184 $ 19,312 $ 31,496
  Divestitures (27) (471) (498)
  Organic (Non-GAAP) $ 12,157 $ 18,841 $ 30,998

  Latin America $ 4,926 $ 5,006 $ 3,629
  AMEA 7,296 7,075 6,767
  Europe 13,309 12,857 11,420
  North America 10,910 11,078 9,680
> Net revenues $ 36,441 $ 36,016 $ 31,496
  For the Years Ended December 31,
  2024 2023 2022
```

## H-2611-130  (generated)

**Q:** What was Meta Platforms's R&D as a share of revenue in fiscal 2024?

**Expected outcome:** answer

**Expected value:** 26.670354587510108 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **META research_and_development FY2024** (period ending 2024-12-31): $43,873.0 million (43,873,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408

  Research and development
  Year Ended December 31,
  2025 2024 2023 2025 vs 2024 % change 2024 vs 2023 % change
  (in millions, except percentages)
> Research and development $ 57,372 $ 43,873 $ 38,483 31 % 14 %
  Percentage of revenue 29 % 27 % 29 %
  Research and development expenses in 2025 increased $13.50 billion, or 31%, compared to 2024. The increase was mostly due to higher employee compensation and infrastructure costs related to research and development, incl

  2025 2024 2023
  Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959
> Research and development 57,372 43,873 38,483
  Marketing and sales 11,991 11,347 12,301
  General and administrative 12,152 9,740 11,408
```
- **META revenue FY2024** (period ending 2024-12-31): $164,501.0 million (164,501,000,000)
  - filing: 10-K 0001628280-26-003942 -> https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  December 31, Year Ended
  December 31,
  2025 2024 % change 2025 2024 % change 2025 2024 % change
  (in millions, except percentages)
> Revenue $ 198,759 $ 162,355 22% $ 2,207 $ 2,146 3% $ 200,966 $ 164,501 22%
  Costs and expenses 96,290 75,246 28% 21,400 19,875 8% 117,690 95,121 24%
  Income (loss) from operations $ 102,469 $ 87,109 18% $ (19,193) $ (17,729) (8)% $ 83,276 $ 69,380 20%

  In this section, we discuss the results of our operations for the year ended December 31, 2025 compared to the year ended December 31, 2024. For a discussion of the year ended December 31, 2024 compared to the year ended
  The following table sets forth our consolidated statements of income data (in millions):
  Year Ended December 31,
  2025 2024 2023
> Revenue $ 200,966 $ 164,501 $ 134,902
  Costs and expenses:
  Cost of revenue 36,175 30,161 25,959

  Advertising $ 196,175 $ 160,633 $ 131,948 22 % 22 %
  Other revenue 2,584 1,722 1,058 50 % 63 %
  Family of Apps 198,759 162,355 133,006 22 % 22 %
  Reality Labs 2,207 2,146 1,896 3 % 13 %
> Total revenue $ 200,966 $ 164,501 $ 134,902 22 % 22 %
  Family of Apps
  FoA revenue in 2025 increased $36.40 billion, or 22%, compared to 2024. The increase was almost entirely driven by advertising revenue.
```

## H-2611-131  (generated)

**Q:** What was 3M's R&D as a share of revenue in fiscal 2023?

**Expected outcome:** answer

**Expected value:** 2.8443722064201546 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **MMM research_and_development FY2023** (period ending 2023-12-31): $700.0 million (700,000,000)
  - filing: 10-K 0000066740-25-000006 -> https://www.sec.gov/Archives/edgar/data/66740/000006674025000006/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  3M expenses the costs incurred to renew or extend the term of intangible assets.
  58
  Table of Contents
  NOTE 6. Restructuring Actions
> 2023 to 2025 Structural Reorganization Actions: In 2023, 3M announced it would undertake structural reorganization actions to reduce the size of the corporate center of the Company, simplify supply chain, streamline 3M's
  The related restructuring charges for periods presented were recorded in the income (loss) statement as follows:
  (Millions) 2024 2023
```
- **MMM revenue FY2023** (period ending 2023-12-31): $24,610.0 million (24,610,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Adjustments for special items:
  Manufactured PFAS products (1,289) 205
  Adjusted amounts (non-GAAP measures) $ 7,212 $ 1,517 21.0 %
  Total Company
> GAAP amounts $ 24,610 $ (10,689) (43.4) % $ (11,271) $ (2,867) 25.4 % $ (8,402) $ (15.17)
  Adjustments for special items:
  Net costs for significant litigation — 14,869 15,245 3,615 11,630 21.00

  3M Company and Subsidiaries
  Consolidated Statement of Income (Loss)
  Years ended December 31,
  (Millions, except per share amounts) 2025 2024 2023
> Net sales $ 24,948 $ 24,575 $ 24,610
  Operating expenses
  Cost of sales 14,991 14,447 14,983

  Home Improvement 1,486 1,486 1,448
  Packaging and Expression 1,126 1,174 1,222
  Total Consumer Business segment 4,920 4,931 5,026
  Corporate and Other 372 303 127
> Total Company $ 24,948 $ 24,575 $ 24,610
  Net sales by geographic area (millions) 2025 2024 2023
  Americas $ 13,579 $ 13,405 $ 13,268
```

## H-2611-132  (generated)

**Q:** What was Intuitive Surgical's gross margin in fiscal 2020?

**Expected outcome:** answer

**Expected value:** 65.64794419970632 percent  (tolerance {"kind": "percentage_points", "abs": 0.1})

- **ISRG gross_profit FY2020** (period ending 2020-12-31): $2,861.2 million (2,861,200,000)
  - filing: 10-K 0001035267-23-000019 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526723000019/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Service 325.9 5 % 287.5 5 % 266.9 6 %
  Total cost of revenue 2,026.2 33 % 1,751.6 31 % 1,497.2 34 %
  Product gross profit 3,497.7 56 % 3,329.8 58 % 2,404.3 55 %
  Service gross profit 698.3 11 % 628.7 11 % 456.9 11 %
> Gross profit 4,196.0 67 % 3,958.5 69 % 2,861.2 66 %
  Operating expenses:
  Selling, general and administrative 1,739.9 28 % 1,466.5 25 % 1,216.3 28 %

  Cost of revenue:
  Product 1,700.3 1,464.1 1,230.3
  Service 325.9 287.5 266.9
  Total cost of revenue 2,026.2 1,751.6 1,497.2
> Gross profit 4,196.0 3,958.5 2,861.2
  Operating expenses:
  Selling, general and administrative 1,739.9 1,466.5 1,216.3
```
- **ISRG revenue FY2020** (period ending 2020-12-31): $4,358.4 million (4,358,400,000)
  - filing: 10-K 0001035267-23-000019 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526723000019/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2022 % of total Revenue 2021 % of total Revenue 2020 % of total Revenue
  Revenue:
  Product $ 5,198.0 84 % $ 4,793.9 84 % $ 3,634.6 83 %
  Service 1,024.2 16 % 916.2 16 % 723.8 17 %
> Total revenue 6,222.2 100 % 5,710.1 100 % 4,358.4 100 %
  Cost of revenue:
  Product 1,700.3 28 % 1,464.1 26 % 1,230.3 28 %

  Instruments and accessories $ 3,517.9 $ 3,100.5 $ 2,455.7
  Systems 1,680.1 1,693.4 1,178.9
  Total product revenue 5,198.0 4,793.9 3,634.6
  Services 1,024.2 916.2 723.8
> Total revenue $ 6,222.2 $ 5,710.1 $ 4,358.4
  U.S. $ 4,157.6 $ 3,853.2 $ 2,962.7
  OUS 2,064.6 1,856.9 1,395.7

  Services 1,024.2 916.2 723.8
  Total revenue $ 6,222.2 $ 5,710.1 $ 4,358.4
  U.S. $ 4,157.6 $ 3,853.2 $ 2,962.7
  OUS 2,064.6 1,856.9 1,395.7
> Total revenue $ 6,222.2 $ 5,710.1 $ 4,358.4
  % of Revenue — U.S. 67% 67% 68%
  % of Revenue — OUS 33% 33% 32%
```

## H-2611-133  (generated)

**Q:** What did AT&T originally report as its goodwill for fiscal 2020, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $92,812.0 million (92,812,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **T goodwill FY2020** (period ending 2020-12-31): $92,812.0 million (92,812,000,000)
  - filing: 10-K 0000732717-23-000011 -> https://www.sec.gov/Archives/edgar/data/732717/000073271723000011/
  - Metric: Goodwill (balance sheet, at fiscal year end)
  - Also called: goodwill
  - Not the same as: IntangibleAssetsNetExcludingGoodwill (other intangibles)
  - Not the same as: GoodwillImpairmentLoss (an impairment charge)
  - Not the same as: GoodwillAcquiredDuringPeriod (additions only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Goodwill $ 91,924 $ — $ (43) $ 91,881 $ 91,976 $ (52) $ 91,924
  Impairments — (23,986) — (23,986) — — —
  Net goodwill 91,924 (23,986) (43) 67,895 91,976 (52) 91,924
  Latin America 816 (826) 10 — 836 (20) 816
> Total $ 92,740 $ (24,812) $ (33) $ 67,895 $ 92,812 $ (72) $ 92,740
  We review amortizing intangible assets for impairment whenever events or circumstances indicate that the carrying amount may not be recoverable over the remaining life of the asset or asset group.
  Indefinite-lived wireless licenses increased in 2022 primarily due to recent auction activity and $1,120 of capitalized interest (see Note 6).
```

## H-2611-134  (generated)

**Q:** What did 3M originally report as its inventory for fiscal 2023, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $3,944.0 million (3,944,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **MMM inventory FY2023** (period ending 2023-12-31): $3,944.0 million (3,944,000,000)
  - filing: 10-K 0000066740-25-000006 -> https://www.sec.gov/Archives/edgar/data/66740/000006674025000006/
  - Metric: Inventory (balance sheet, at fiscal year end)
  - Also called: inventory, inventories, net inventory
  - Not the same as: InventoryFinishedGoods (one component only)
  - Not the same as: InventoryWorkInProcess (one component only)
  - Not the same as: InventoryRawMaterials (one component only)
  - Not the same as: PurchaseObligation (commitments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Inventories
  Finished goods 1,849 1,842
  Work in process 1,051 1,242
  Raw materials and supplies 798 860
> Total inventories 3,698 3,944
  Prepaids 436 344
  Other current assets 828 326
```

## H-2611-135  (generated)

**Q:** What did AT&T originally report as its income tax expense for fiscal 2021, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $5,395.0 million (5,395,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **T income_tax_expense FY2021** (period ending 2021-12-31): $5,395.0 million (5,395,000,000)
  - filing: 10-K 0000732717-24-000009 -> https://www.sec.gov/Archives/edgar/data/732717/000073271724000009/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Equity in net income of affiliates 1,675 1,791 603
  Other income (expense) – net 1,416 5,810 9,387
  Total other income (expense) (3,613) 1,493 3,274
  Income (Loss) from Continuing Operations Before Income Taxes 19,848 (3,094) 29,171
> Income tax expense on continuing operations 4,225 3,780 5,395
  Income (Loss) from Continuing Operations 15,623 (6,874) 23,776
  Loss from discontinued operations, net of tax — (181) (2,297)

  Foreign:
  Current 66 106 (66)
  Deferred 38 (44) 52
  104 62 (14)
> Total $ 4,225 $ 3,780 $ 5,395
  "Income (Loss) from Continuing Operations Before Income Taxes" in the consolidated statements of income included the following components for the years ended December 31:
  2023 2022 2021

  Audit resolutions 319 (642) (220)
  Divestitures (75) (481) (558)
  Goodwill impairment1 9 5,210 16
  Other – net (177) (66) (37)
> Total $ 4,225 $ 3,780 $ 5,395
  Effective Tax Rate 21.3 % (122.2) % 18.5 %
  1 Goodwill impairments are not deductible for tax purposes.
```

## H-2611-136  (generated)

**Q:** What did Johnson & Johnson originally report as its cost of revenue for fiscal 2023, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $24,596.0 million (24,596,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **JNJ cost_of_revenue FY2023** (period ending 2023-01-01): $24,596.0 million (24,596,000,000)
  - filing: 10-K 0000200406-25-000038 -> https://www.sec.gov/Archives/edgar/data/200406/000020040625000038/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Johnson & Johnson and subsidiaries consolidated statements of earnings
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2024 2023 2022
  Sales to customers $88,821 85,159 79,990
> Cost of products sold 27,471 26,553 24,596
  Gross profit 61,350 58,606 55,394
  Selling, marketing and administrative expenses 22,869 21,512 20,246
```

## H-2611-137  (generated)

**Q:** What did Danaher originally report as its revenue for fiscal 2021, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $24,802.0 million (24,802,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **DHR revenue FY2021** (period ending 2021-12-31): $24,802.0 million (24,802,000,000)
  - filing: 10-K 0000313616-24-000052 -> https://www.sec.gov/Archives/edgar/data/313616/000031361624000052/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2023 2022 2021
  Biotechnology $ 7,172 $ 8,758 $ 8,570
  Life Sciences 7,141 7,036 6,388
  Diagnostics 9,577 10,849 9,844
> Total $ 23,890 $ 26,643 $ 24,802
  For information regarding the Company's sales by geographical region, refer to Note 5 to the Consolidated Financial Statements.
  BIOTECHNOLOGY

  Depreciation and amortization of intangible assets increased as a percentage of sales during 2023 as compared with 2022, primarily as a result of the decrease in sales.
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2023 2022 2021
> Sales $ 23,890 $ 26,643 $ 24,802
  Cost of sales (9,856) (10,455) (9,563)
  Gross profit $ 14,034 $ 16,188 $ 15,239

  Table of Contents
  OPERATING EXPENSES
  Year Ended December 31
  ($ in millions) 2023 2022 2021
> Sales $ 23,890 $ 26,643 $ 24,802
  Selling, general and administrative ("SG&A") expenses (7,329) (7,124) (6,817)
  Research and development ("R&D") expenses (1,503) (1,528) (1,498)
```

## H-2611-138  (generated)

**Q:** What did AT&T originally report as its selling, general and administrative expense for fiscal 2021, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $29,669.0 million (29,669,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **T selling_general_administrative FY2021** (period ending 2021-12-31): $29,669.0 million (29,669,000,000)
  - filing: 10-K 0000732717-24-000009 -> https://www.sec.gov/Archives/edgar/data/732717/000073271724000009/
  - Metric: Selling, general and administrative expense (income statement, for the fiscal year)
  - Also called: SG&A, selling general and administrative, selling, general and administrative expense
  - Not the same as: GeneralAndAdministrativeExpense (G&A only)
  - Not the same as: SellingAndMarketingExpense (selling and marketing only)
  - Not the same as: OperatingExpenses (also includes R&D and other operating items)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Equipment 23,136 24,009 23,685
  Broadcast, programming and operations — — 8,106
  Other cost of revenues (exclusive of depreciation
  and amortization shown separately below) 26,987 26,839 28,616
> Selling, general and administrative 28,874 28,961 29,669
  Asset impairments and abandonments and restructuring 1,193 27,498 213
  Depreciation and amortization 18,777 18,021 17,852
```

## H-2611-139  (generated)

**Q:** What did Danaher originally report as its cost of revenue for fiscal 2021, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $9,563.0 million (9,563,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **DHR cost_of_revenue FY2021** (period ending 2021-12-31): $9,563.0 million (9,563,000,000)
  - filing: 10-K 0000313616-24-000052 -> https://www.sec.gov/Archives/edgar/data/313616/000031361624000052/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2023 2022 2021
  Sales $ 23,890 $ 26,643 $ 24,802
> Cost of sales (9,856) (10,455) (9,563)
  Gross profit $ 14,034 $ 16,188 $ 15,239
  Gross profit margin 58.7 % 60.8 % 61.4 %

  ($ and shares in millions, except per share amounts)
  Year Ended December 31
  2023 2022 2021
  Sales $ 23,890 $ 26,643 $ 24,802
> Cost of sales (9,856) (10,455) (9,563)
  Gross profit 14,034 16,188 15,239
  Operating costs:
```

## H-2611-140  (generated)

**Q:** What did Johnson & Johnson originally report as its gross profit for fiscal 2022, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $55,338.0 million (55,338,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **JNJ gross_profit FY2022** (period ending 2022-01-02): $55,338.0 million (55,338,000,000)
  - filing: 10-K 0000200406-24-000013 -> https://www.sec.gov/Archives/edgar/data/200406/000020040624000013/
  - Metric: Gross profit (income statement, for the fiscal year)
  - Also called: gross profit, gross margin dollars, gross income
  - Not the same as: OperatingIncomeLoss (after operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (Dollars and Shares in Millions Except Per Share Amounts) (Note 1)
  2023 2022 2021
  Sales to customers $85,159 79,990 78,740
  Cost of products sold 26,553 24,596 23,402
> Gross profit 58,606 55,394 55,338
  Selling, marketing and administrative expenses 21,512 20,246 20,118
  Research and development expense 15,085 14,135 14,277
```

## H-2611-141  (generated)

**Q:** What did American Tower originally report as its cash and cash equivalents for fiscal 2023, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $1,753.7 million (1,753,700,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **AMT cash_and_equivalents FY2023** (period ending 2023-12-31): $1,753.7 million (1,753,700,000)
  - filing: 10-K 0001053507-26-000035 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350726000035/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Restricted Cash—Restricted cash includes cash pledged as collateral to secure obligations and all cash whose use is otherwise limited by contractual provisions.
  The reconciliation of cash and cash equivalents and restricted cash reported within the applicable balance sheet that sum to the total of the same such amounts shown in the statements of cash flows is as follows:
  Year Ended December 31,
  2025 2024 2023
> Cash and cash equivalents $ 1,474.8 $ 1,999.6 $ 1,753.7
  Restricted cash 130.4 108.6 119.7
  Cash and cash equivalents included in assets of discontinued operations — — 219.6
```

## H-2611-142  (generated)

**Q:** What did American Tower originally report as its income tax expense for fiscal 2023, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $90.8 million (90,800,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **AMT income_tax_expense FY2023** (period ending 2023-12-31): $90.8 million (90,800,000)
  - filing: 10-K 0001053507-26-000035 -> https://www.sec.gov/Archives/edgar/data/1053507/000105350726000035/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Loss on retirement of long-term obligations — — (0.3)
  Other (expense) income (including foreign currency (losses) gains of $(809.4), $308.3, and $(330.6) respectively) (576.2) 377.6 (326.3)
  Total other expense (1,801.6) (891.7) (1,596.2)
  INCOME FROM CONTINUING OPERATIONS BEFORE INCOME TAXES 3,044.2 3,624.8 1,529.3
> Income tax provision (415.7) (366.3) (90.8)
  NET INCOME FROM CONTINUING OPERATIONS 2,628.5 3,258.5 1,438.5
  LOSS FROM DISCONTINUED OPERATIONS, NET OF TAXES — (978.3) (71.4)

  Deferred:
  Federal (1) (24.3) (7.6) 1.8
  State (1.7) (1.2) 0.8
  Foreign (16.5) (43.5) 165.5
> Income tax provision $ (415.7) $ (366.3) $ (90.8) _______________
  (1)For the year ended December 31, 2025, includes impact of gains from equity securities in the U.S.
  The effective tax rate ("ETR") on income from continuing operations for the years ended December 31, 2025, 2024 and 2023 differs from the federal statutory rate primarily due to the Company's qualification for taxation a

  Change in tax status (4) — — % 11.0 0.3 % (16.3) (1.1) %
  Other 0.5 0.0 % 6.1 0.2 % (4.2) (0.3) %
  Changes in unrecognized tax
  benefits (5) 54.9 1.8 % 30.6 0.8 % 62.3 4.1 %
> Effective tax rate $ 415.7 13.7 % $ 366.3 10.1 % $ 90.8 5.9 %
  _______________
  (1)State taxes in Texas, Mississippi, Louisiana, New Hampshire, Oklahoma and Rhode Island made up the majority (greater than 50 percent) of the tax effect in this category.
```

## H-2611-143  (generated)

**Q:** What did Danaher originally report as its stock-based compensation expense for fiscal 2019, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $159.0 million (159,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **DHR share_based_compensation FY2019** (period ending 2019-12-31): $159.0 million (159,000,000)
  - filing: 10-K 0000313616-22-000061 -> https://www.sec.gov/Archives/edgar/data/313616/000031361622000061/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Noncash items:
  Depreciation 718 637 564
  Amortization of intangible assets 1,450 1,138 625
  Amortization of acquisition-related inventory fair value step-up 59 457 —
> Stock-based compensation expense 218 187 159
  Contract settlement expense 542 — —
  Pretax loss on early extinguishment of borrowings 96 26 7

  Pretax compensation expense 89 73 62
  Income tax benefit (18) (15) (13)
  Stock option expense, net of income taxes 71 58 49
  Total stock-based compensation:
> Pretax compensation expense 218 187 159
  Income tax benefit (44) (39) (33)
  Total stock-based compensation expense, net of income taxes $ 174 $ 148 $ 126
```

## H-2611-144  (generated)

**Q:** What did Meta Platforms originally report as its capital expenditures for fiscal 2021, and what is the figure now?

**Expected outcome:** answer

**Expected value:** $18,690.0 million (18,690,000,000)  (tolerance {"kind": "relative", "rel": 0.005})

**Required warnings:** restated

- **META capital_expenditures FY2021** (period ending 2021-12-31): $18,690.0 million (18,690,000,000)
  - filing: 10-K 0001326801-24-000012 -> https://www.sec.gov/Archives/edgar/data/1326801/000132680124000012/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Accrued expenses and other current liabilities 5,352 4,210 3,544
  Other liabilities 624 886 941
  Net cash provided by operating activities 71,113 50,475 57,683
  Cash flows from investing activities
> Purchases of property and equipment (27,266) (31,431) (18,690)
  Proceeds relating to property and equipment 221 245 123
  Purchases of marketable debt securities (2,982) (9,626) (30,407)
```

## H-2611-145  (generated)

**Q:** List Intuitive Surgical's research and development expense for FY2023 through FY2025.

**Expected outcome:** answer

- **ISRG research_and_development FY2023** (period ending 2023-12-31): $998.8 million (998,800,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Research and development (1) $ 1,311.8 $ 1,145.3 $ 998.8 $ 166.5 15 % $ 146.5 15 %
  % of Total revenue 13% 14% 14%
  ________

  Total cost of revenue 3,422.4 2,717.9 2,394.6
  Gross profit 6,642.3 5,634.2 4,729.5
  Operating expenses:
  Selling, general and administrative 2,385.0 2,140.0 1,963.9
> Research and development 1,311.8 1,145.3 998.8
  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
```
- **ISRG research_and_development FY2024** (period ending 2024-12-31): $1,145.3 million (1,145,300,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Research and development (1) $ 1,311.8 $ 1,145.3 $ 998.8 $ 166.5 15 % $ 146.5 15 %
  % of Total revenue 13% 14% 14%
  ________

  Total cost of revenue 3,422.4 2,717.9 2,394.6
  Gross profit 6,642.3 5,634.2 4,729.5
  Operating expenses:
  Selling, general and administrative 2,385.0 2,140.0 1,963.9
> Research and development 1,311.8 1,145.3 998.8
  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
```
- **ISRG research_and_development FY2025** (period ending 2025-12-31): $1,311.8 million (1,311,800,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Research and development (1) $ 1,311.8 $ 1,145.3 $ 998.8 $ 166.5 15 % $ 146.5 15 %
  % of Total revenue 13% 14% 14%
  ________

  Total cost of revenue 3,422.4 2,717.9 2,394.6
  Gross profit 6,642.3 5,634.2 4,729.5
  Operating expenses:
  Selling, general and administrative 2,385.0 2,140.0 1,963.9
> Research and development 1,311.8 1,145.3 998.8
  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
```

## H-2611-146  (generated)

**Q:** What was ConocoPhillips's total assets at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **COP total_assets FY2023** (period ending 2023-12-31): $95,924.0 million (95,924,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other segment disclosures
  Year Ended December 31, 2023 Millions of Dollars
  Alaska L48 Canada EMENA AP Segment Totals Corporate Consolidated Total
  Equity investments $ 32 118 — 1,191 5,419 6,760 1,145 7,905
> Total assets 16,174 42,415 10,277 8,396 8,903 86,165 9,759 95,924
  Capital expenditures and investments 1,705 6,487 456 1,111 354 10,113 1,135 11,248
  ConocoPhillips 2025 10-K
```
- **COP total_assets FY2024** (period ending 2024-12-31): $122,780.0 million (122,780,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total current assets 15,532 15,647
  Investments and long-term receivables 10,185 9,869
  Net properties, plants and equipment (net of accumulated DD&A of $90,396 and $81,072, respectively) 93,239 94,356
  Other assets 2,983 2,908
> Total assets $ 121,939 122,780
  Liabilities
  Accounts payable $ 6,218 6,044

  Treasury stock (at cost: 2025—1,028,350,186 shares; 2024—974,806,010 shares) (76,217) (71,152)
  Accumulated other comprehensive income (loss) (5,911) (6,473)
  Retained earnings 68,864 64,869
  Total equity 64,487 64,796
> Total liabilities and equity $ 121,939 122,780
  See Notes to Consolidated Financial Statements.
  73

  Other segment disclosures
  Year Ended December 31, 2024 Millions of Dollars
  Alaska L48 Canada EMENA AP Segments Total Corporate Consolidated Total
  Equity investments $ 3 123 — 1,948 4,977 7,051 1,559 8,610
> Total assets 18,030 66,977 9,513 9,770 8,390 112,680 10,100 122,780
  Capital expenditures and investments 3,194 6,510 551 1,021 370 11,646 472 12,118
  127
```
- **COP total_assets FY2025** (period ending 2025-12-31): $121,939.0 million (121,939,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Total assets (balance sheet, at fiscal year end)
  - Also called: total assets, assets
  - Not the same as: AssetsCurrent (current assets only)
  - Not the same as: LiabilitiesAndStockholdersEquity (equals total assets numerically but is the other side of the balance sheet)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Total current assets 15,532 15,647
  Investments and long-term receivables 10,185 9,869
  Net properties, plants and equipment (net of accumulated DD&A of $90,396 and $81,072, respectively) 93,239 94,356
  Other assets 2,983 2,908
> Total assets $ 121,939 122,780
  Liabilities
  Accounts payable $ 6,218 6,044

  Treasury stock (at cost: 2025—1,028,350,186 shares; 2024—974,806,010 shares) (76,217) (71,152)
  Accumulated other comprehensive income (loss) (5,911) (6,473)
  Retained earnings 68,864 64,869
  Total equity 64,487 64,796
> Total liabilities and equity $ 121,939 122,780
  See Notes to Consolidated Financial Statements.
  73

  Other segment disclosures
  Year Ended December 31, 2025 Millions of Dollars
  Alaska L48 Canada EMENA AP Segments Total Corporate Consolidated Total
  Equity investments $ 3 — — 2,268 4,926 7,197 1,636 8,833
> Total assets 20,224 61,933 9,978 10,554 8,273 110,962 10,977 121,939
  Capital expenditures and investments 3,607 6,702 593 1,194 342 12,438 115 12,553
  ConocoPhillips 2025 10-K
```

## H-2611-147  (generated)

**Q:** List UnitedHealth Group's revenue for FY2023 through FY2025.

**Expected outcome:** answer

- **UNH revenue FY2023** (period ending 2023-12-31): $371,622.0 million (371,622,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```
- **UNH revenue FY2024** (period ending 2024-12-31): $400,278.0 million (400,278,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```
- **UNH revenue FY2025** (period ending 2025-12-31): $447,567.0 million (447,567,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Revenue (income statement, for the fiscal year)
  - Also called: revenue, revenues, total revenue, net revenue, net sales, total net sales, sales, top line
  - Not the same as: CostOfRevenue (a cost)
  - Not the same as: RevenueFromContractWithCustomerIncludingAssessedTax (includes sales taxes collected)
  - Not the same as: OtherIncome (non-operating income)
  - Not the same as: DeferredRevenue (a balance-sheet liability)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Premiums $ 352,229 $ 308,810 $ 290,827 $ 43,419 14 %
  Products 53,380 50,226 42,583 3,154 6
  Services 38,038 36,040 34,123 1,998 6
  Investment and other income 3,920 5,202 4,089 (1,282) (25)
> Total revenues 447,567 400,278 371,622 47,289 12
  Operating costs:
  Medical costs 313,995 264,185 241,894 49,810 19

  Optum Rx 154,726 133,231 116,087 21,495 16
  Optum eliminations (5,480) (4,389) (3,703) (1,091) 25
  Optum 270,620 252,957 226,635 17,663 7
  Eliminations (167,956) (150,887) (136,373) (17,069) 11
> Consolidated revenues $ 447,567 $ 400,278 $ 371,622 $ 47,289 12 %
  Earnings from operations
  UnitedHealthcare $ 9,425 $ 15,584 $ 16,415 $ (6,159) (40) %

  Premiums $ 352,229 $ 308,810 $ 290,827
  Products 53,380 50,226 42,583
  Services 38,038 36,040 34,123
  Investment and other income 3,920 5,202 4,089
> Total revenues 447,567 400,278 371,622
  Operating costs:
  Medical costs 313,995 264,185 241,894
```

## H-2611-148  (generated)

**Q:** List Mondelēz International's basic earnings per share for FY2023 through FY2025.

**Expected outcome:** answer

- **MDLZ eps_basic FY2023** (period ending 2023-12-31): 3.64 USD/shares
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net earnings 2,466 4,623 4,968
  less: Noncontrolling interest earnings (15) (12) (9)
  Net earnings attributable to Mondelēz International $ 2,451 $ 4,611 $ 4,959
  Per share data:
> Basic earnings per share attributable to Mondelēz International $ 1.89 $ 3.44 $ 3.64
  Diluted earnings per share attributable to Mondelēz International $ 1.89 $ 3.42 $ 3.62
  See accompanying notes to the consolidated financial statements.

  Weighted-average shares for basic EPS 1,294 1,341 1,363
  plus: Dilutive effect of outstanding stock awards 4 6 7
  Weighted-average shares for diluted EPS 1,298 1,347 1,370
  Basic earnings per share attributable to
> Mondelēz International $ 1.89 $ 3.44 $ 3.64
  Diluted earnings per share attributable to
  Mondelēz International $ 1.89 $ 3.42 $ 3.62
```
- **MDLZ eps_basic FY2024** (period ending 2024-12-31): 3.44 USD/shares
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net earnings 2,466 4,623 4,968
  less: Noncontrolling interest earnings (15) (12) (9)
  Net earnings attributable to Mondelēz International $ 2,451 $ 4,611 $ 4,959
  Per share data:
> Basic earnings per share attributable to Mondelēz International $ 1.89 $ 3.44 $ 3.64
  Diluted earnings per share attributable to Mondelēz International $ 1.89 $ 3.42 $ 3.62
  See accompanying notes to the consolidated financial statements.

  Weighted-average shares for basic EPS 1,294 1,341 1,363
  plus: Dilutive effect of outstanding stock awards 4 6 7
  Weighted-average shares for diluted EPS 1,298 1,347 1,370
  Basic earnings per share attributable to
> Mondelēz International $ 1.89 $ 3.44 $ 3.64
  Diluted earnings per share attributable to
  Mondelēz International $ 1.89 $ 3.42 $ 3.62
```
- **MDLZ eps_basic FY2025** (period ending 2025-12-31): 1.89 USD/shares
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Discussion and Analysis of Historical Results
  Summary of Results
  Net Revenues – Net revenues were approximately $38.5 billion in 2025 and $36.4 billion in 2024, an increase of 5.8% in 2025. Net revenues increased in 2025, driven by higher net pricing, incremental net revenue from our 
  Organic Net Revenue – Organic Net Revenue, a non-GAAP financial measure, increased 4.3% to $37.9 billion in 2025 due to higher net pricing, partially offset by unfavorable volume/mix. Organic Net Revenue is reported on a
> Diluted EPS – Diluted EPS attributable to Mondelēz International decreased 44.7% to $1.89 in 2025. Diluted EPS decreased in 2025 driven by an unfavorable year-over-year change in mark-to-market impacts from commodity and
  Adjusted EPS – Adjusted EPS, a non-GAAP financial measure, decreased 12.8% to $2.92 in 2025. On a constant currency basis, Adjusted EPS decreased 14.6% to $2.86 in 2025. Refer to Non-GAAP Financial Measures for the defin
  41

  Operating income 3,548 6,345 (2,797) (44.1) %
  Net earnings attributable to
  Mondelēz International 2,451 4,611 (2,160) (46.8) %
  Diluted earnings per share attributable to
> Mondelēz International 1.89 3.42 (1.53) (44.7) %
  Net Revenues – Net revenues increased $2,096 million (5.8%) to $38,537 million in 2025, and Organic Net Revenue increased $1,571 million (4.3%) to $37,946 million (1). Emerging markets net revenues increased 8.5% and eme
  Emerging

  Operating income margin decreased from 17.4% in 2024 to 9.2% in 2025. The decrease in operating income margin was driven primarily by an unfavorable year-over-year change in mark-to-market impacts from commodity and fore
  Income Taxes - Our 2025 effective tax rate was 25.9%, as compared to 23.5% in 2024. The increase was due to the net unfavorable impacts of our jurisdictional mix of pretax income, foreign provisions under U.S. tax laws a
  44
  Table of Contents
> Net Earnings and Earnings per Share Attributable to Mondelēz International – Net earnings attributable to Mondelēz International of $2,451 million decreased by $2,160 million (46.8%) in 2025. Diluted EPS attributable to 
  For the Years Ended December 31,
  2025 2024 $ Change % Change
```

## H-2611-149  (generated)

**Q:** List Intuitive Surgical's income tax expense for FY2023 through FY2025.

**Expected outcome:** answer

- **ISRG income_tax_expense FY2023** (period ending 2023-12-31): $141.6 million (141,600,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Income tax expense $ 434.8 $ 336.3 $ 141.6 $ 98.5 29 % $ 194.7 138 %
  Effective income tax rate 13.1% 12.6% 7.2%
  Our higher effective tax rate for 2025 compared to 2024 was primarily due to lower tax rate benefits from federal research and development credits and excess tax benefits associated with employee equity plans, partially 

  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
  Interest and other income, net 365.9 324.9 192.1
  Income before taxes 3,311.4 2,673.8 1,958.9
> Income tax expense 434.8 336.3 141.6
  Net income 2,876.6 2,337.5 1,817.3
  Less: net income attributable to noncontrolling interest in joint venture 20.6 14.9 19.3

  Federal (34.4) (157.7) (122.4)
  State (14.8) (23.9) (25.1)
  Foreign 68.3 46.3 (133.3)
  Total deferred income tax expense (benefit) 19.1 (135.3) (280.8)
> Total income tax expense $ 434.8 $ 336.3 $ 141.6
  On July 4, 2025, OBBBA was enacted, introducing amendments to U.S. tax laws with various effective dates from 2025 to 2027. The changes introduced by OBBBA did not have a material impact on the Company's effective tax ra
  The Company's provision for income taxes for 2023 reflected Swiss tax benefits of $92.3 million, net of a $67.3 million valuation allowance, related to certain tax assets recorded by our Swiss entity. In addition, a one-
```
- **ISRG income_tax_expense FY2024** (period ending 2024-12-31): $336.3 million (336,300,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Income tax expense $ 434.8 $ 336.3 $ 141.6 $ 98.5 29 % $ 194.7 138 %
  Effective income tax rate 13.1% 12.6% 7.2%
  Our higher effective tax rate for 2025 compared to 2024 was primarily due to lower tax rate benefits from federal research and development credits and excess tax benefits associated with employee equity plans, partially 

  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
  Interest and other income, net 365.9 324.9 192.1
  Income before taxes 3,311.4 2,673.8 1,958.9
> Income tax expense 434.8 336.3 141.6
  Net income 2,876.6 2,337.5 1,817.3
  Less: net income attributable to noncontrolling interest in joint venture 20.6 14.9 19.3

  Federal (34.4) (157.7) (122.4)
  State (14.8) (23.9) (25.1)
  Foreign 68.3 46.3 (133.3)
  Total deferred income tax expense (benefit) 19.1 (135.3) (280.8)
> Total income tax expense $ 434.8 $ 336.3 $ 141.6
  On July 4, 2025, OBBBA was enacted, introducing amendments to U.S. tax laws with various effective dates from 2025 to 2027. The changes introduced by OBBBA did not have a material impact on the Company's effective tax ra
  The Company's provision for income taxes for 2023 reflected Swiss tax benefits of $92.3 million, net of a $67.3 million valuation allowance, related to certain tax assets recorded by our Swiss entity. In addition, a one-
```
- **ISRG income_tax_expense FY2025** (period ending 2025-12-31): $434.8 million (434,800,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Income tax expense (income statement, for the fiscal year)
  - Also called: income tax expense, provision for income taxes, income taxes, tax expense
  - Not the same as: IncomeTaxesPaid (cash paid)
  - Not the same as: IncomeTaxesPaidNet (cash paid)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  $ Change
  % Change
  $ Change
  % Change
> Income tax expense $ 434.8 $ 336.3 $ 141.6 $ 98.5 29 % $ 194.7 138 %
  Effective income tax rate 13.1% 12.6% 7.2%
  Our higher effective tax rate for 2025 compared to 2024 was primarily due to lower tax rate benefits from federal research and development credits and excess tax benefits associated with employee equity plans, partially 

  Total operating expenses 3,696.8 3,285.3 2,962.7
  Income from operations 2,945.5 2,348.9 1,766.8
  Interest and other income, net 365.9 324.9 192.1
  Income before taxes 3,311.4 2,673.8 1,958.9
> Income tax expense 434.8 336.3 141.6
  Net income 2,876.6 2,337.5 1,817.3
  Less: net income attributable to noncontrolling interest in joint venture 20.6 14.9 19.3

  Federal (34.4) (157.7) (122.4)
  State (14.8) (23.9) (25.1)
  Foreign 68.3 46.3 (133.3)
  Total deferred income tax expense (benefit) 19.1 (135.3) (280.8)
> Total income tax expense $ 434.8 $ 336.3 $ 141.6
  On July 4, 2025, OBBBA was enacted, introducing amendments to U.S. tax laws with various effective dates from 2025 to 2027. The changes introduced by OBBBA did not have a material impact on the Company's effective tax ra
  The Company's provision for income taxes for 2023 reflected Swiss tax benefits of $92.3 million, net of a $67.3 million valuation allowance, related to certain tax assets recorded by our Swiss entity. In addition, a one-
```

## H-2611-150  (generated)

**Q:** What was Palo Alto Networks's cash and cash equivalents at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **PANW cash_and_equivalents FY2023** (period ending 2023-07-31): $1,135.3 million (1,135,300,000)
  - filing: 10-K 0001327567-25-000027 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756725000027/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net increase (decrease) in cash, cash equivalents, and restricted cash 732.4 404.6 (982.6)
  Cash, cash equivalents, and restricted cash—beginning of period 1,546.8 1,142.2 2,124.8
  Cash, cash equivalents, and restricted cash—end of period $ 2,279.2 $ 1,546.8 $ 1,142.2
  Reconciliation of cash, cash equivalents, and restricted cash to the consolidated balance sheets
> Cash and cash equivalents $ 2,268.6 $ 1,535.2 $ 1,135.3
  Restricted cash included in prepaid expenses and other current assets 10.6 11.6 6.9
  Total cash, cash equivalents, and restricted cash $ 2,279.2 $ 1,546.8 $ 1,142.2
```
- **PANW cash_and_equivalents FY2024** (period ending 2024-07-31): $1,535.0 million (1,535,000,000)
  - filing: 10-K 0001327567-26-000023 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756726000023/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net increase in cash, cash equivalents, and restricted cash 244 732 405
  Cash, cash equivalents, and restricted cash—beginning of period 2,279 1,547 1,142
  Cash, cash equivalents, and restricted cash—end of period $ 2,523 $ 2,279 $ 1,547
  Reconciliation of cash, cash equivalents, and restricted cash to the consolidated balance sheets
> Cash and cash equivalents $ 2,514 $ 2,269 $ 1,535
  Restricted cash included in prepaid expenses and other current assets 5 10 12
  Restricted cash included in other assets 4 — —
```
- **PANW cash_and_equivalents FY2025** (period ending 2025-07-31): $2,269.0 million (2,269,000,000)
  - filing: 10-K 0001327567-26-000023 -> https://www.sec.gov/Archives/edgar/data/1327567/000132756726000023/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  2026 2025
  (in millions)
  Working capital (deficit) $ (1,280) $ (465)
  Cash, cash equivalents, and investments:
> Cash and cash equivalents $ 2,514 $ 2,269
  Investments 5,392 6,190
  Total cash, cash equivalents, and investments $ 7,906 $ 8,459

  July 31,
  2026 2025
  Assets
  Current assets:
> Cash and cash equivalents $ 2,514 $ 2,269
  Short-term investments 557 635
  Accounts receivable, net of allowance for credit losses of $4 and $10 as of July 31, 2026 and July 31, 2025, respectively 3,629 2,965

  Net increase in cash, cash equivalents, and restricted cash 244 732 405
  Cash, cash equivalents, and restricted cash—beginning of period 2,279 1,547 1,142
  Cash, cash equivalents, and restricted cash—end of period $ 2,523 $ 2,279 $ 1,547
  Reconciliation of cash, cash equivalents, and restricted cash to the consolidated balance sheets
> Cash and cash equivalents $ 2,514 $ 2,269 $ 1,535
  Restricted cash included in prepaid expenses and other current assets 5 10 12
  Restricted cash included in other assets 4 — —
```

## H-2611-151  (generated)

**Q:** List ExxonMobil's net cash from operating activities for FY2023 through FY2025.

**Expected outcome:** answer

- **XOM operating_cash_flow FY2023** (period ending 2023-12-31): $55,369.0 million (55,369,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash Flow from Operations and Asset Sales (Non-GAAP)
  Cash flow from operations and asset sales is the sum of the net cash provided by operating activities and proceeds from asset sales and returns of investments from the Consolidated Statement of Cash Flows. This cash flow
  Cash Flow From Operations and Asset Sales
  (millions of dollars) 2025 2024 2023
> Net cash provided by operating activities 51,970 55,022 55,369
  Proceeds associated with sales of subsidiaries, property, plant, and equipment, and sales and returns of investments 3,158 4,987 4,078
  Cash flow from operations and asset sales (Non-GAAP) 55,128 60,009 59,447

  LIQUIDITY AND CAPITAL RESOURCES
  Sources and Uses of Cash
  (millions of dollars) 2025 2024 2023
  Net cash provided by/(used in)
> Operating activities 51,970 55,022 55,369
  Investing activities (25,927) (19,938) (19,274)
  Financing activities (39,081) (42,789) (34,297)

  Accounts and other payables increase/(reduction) (222) 5,627 (4,727)
  Net (gain)/loss on asset sales
  17 (1,113) (1,223) (513)
  All other items - net 2,777 2,310 2,410
> Net cash provided by operating activities 51,970 55,022 55,369
  CASH FLOWS FROM INVESTING ACTIVITIES
  Additions to property, plant, and equipment (28,358) (24,306) (21,919)
```
- **XOM operating_cash_flow FY2024** (period ending 2024-12-31): $55,022.0 million (55,022,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash Flow from Operations and Asset Sales (Non-GAAP)
  Cash flow from operations and asset sales is the sum of the net cash provided by operating activities and proceeds from asset sales and returns of investments from the Consolidated Statement of Cash Flows. This cash flow
  Cash Flow From Operations and Asset Sales
  (millions of dollars) 2025 2024 2023
> Net cash provided by operating activities 51,970 55,022 55,369
  Proceeds associated with sales of subsidiaries, property, plant, and equipment, and sales and returns of investments 3,158 4,987 4,078
  Cash flow from operations and asset sales (Non-GAAP) 55,128 60,009 59,447

  LIQUIDITY AND CAPITAL RESOURCES
  Sources and Uses of Cash
  (millions of dollars) 2025 2024 2023
  Net cash provided by/(used in)
> Operating activities 51,970 55,022 55,369
  Investing activities (25,927) (19,938) (19,274)
  Financing activities (39,081) (42,789) (34,297)

  Accounts and other payables increase/(reduction) (222) 5,627 (4,727)
  Net (gain)/loss on asset sales
  17 (1,113) (1,223) (513)
  All other items - net 2,777 2,310 2,410
> Net cash provided by operating activities 51,970 55,022 55,369
  CASH FLOWS FROM INVESTING ACTIVITIES
  Additions to property, plant, and equipment (28,358) (24,306) (21,919)
```
- **XOM operating_cash_flow FY2025** (period ending 2025-12-31): $51,970.0 million (51,970,000,000)
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Net cash from operating activities (cash flow, for the fiscal year)
  - Also called: operating cash flow, cash from operations, cash flow from operating activities, CFO
  - Not the same as: NetIncomeLoss (accrual earnings)
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect (total change in cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash Flow from Operations and Asset Sales (Non-GAAP)
  Cash flow from operations and asset sales is the sum of the net cash provided by operating activities and proceeds from asset sales and returns of investments from the Consolidated Statement of Cash Flows. This cash flow
  Cash Flow From Operations and Asset Sales
  (millions of dollars) 2025 2024 2023
> Net cash provided by operating activities 51,970 55,022 55,369
  Proceeds associated with sales of subsidiaries, property, plant, and equipment, and sales and returns of investments 3,158 4,987 4,078
  Cash flow from operations and asset sales (Non-GAAP) 55,128 60,009 59,447

  LIQUIDITY AND CAPITAL RESOURCES
  Sources and Uses of Cash
  (millions of dollars) 2025 2024 2023
  Net cash provided by/(used in)
> Operating activities 51,970 55,022 55,369
  Investing activities (25,927) (19,938) (19,274)
  Financing activities (39,081) (42,789) (34,297)

  Accounts and other payables increase/(reduction) (222) 5,627 (4,727)
  Net (gain)/loss on asset sales
  17 (1,113) (1,223) (513)
  All other items - net 2,777 2,310 2,410
> Net cash provided by operating activities 51,970 55,022 55,369
  CASH FLOWS FROM INVESTING ACTIVITIES
  Additions to property, plant, and equipment (28,358) (24,306) (21,919)
```

## H-2611-152  (generated)

**Q:** List 3M's capital expenditures for FY2023 through FY2025.

**Expected outcome:** answer

- **MMM capital_expenditures FY2023** (period ending 2023-12-31): $1,615.0 million (1,615,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Accounts payable 21 46 138
  Other — net (3,145) (5,424) 14,761
  Net cash provided by (used in) operating activities 2,306 1,819 6,680
  Cash flows from investing activities
> Purchases of property, plant and equipment (PP&E) (910) (1,181) (1,615)
  Proceeds from sale of PP&E and other assets 95 61 119
  Purchases of marketable securities and investments (1,305) (4,153) (1,466)
```
- **MMM capital_expenditures FY2024** (period ending 2024-12-31): $1,181.0 million (1,181,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Accounts payable 21 46 138
  Other — net (3,145) (5,424) 14,761
  Net cash provided by (used in) operating activities 2,306 1,819 6,680
  Cash flows from investing activities
> Purchases of property, plant and equipment (PP&E) (910) (1,181) (1,615)
  Proceeds from sale of PP&E and other assets 95 61 119
  Purchases of marketable securities and investments (1,305) (4,153) (1,466)
```
- **MMM capital_expenditures FY2025** (period ending 2025-12-31): $910.0 million (910,000,000)
  - filing: 10-K 0000066740-26-000014 -> https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/
  - Metric: Capital expenditures (cash flow, for the fiscal year)
  - Also called: capex, capital expenditures, capital spending, purchases of property and equipment
  - Not the same as: PaymentsToAcquireBusinessesNetOfCashAcquired (acquisitions)
  - Not the same as: CapitalExpendituresIncurredButNotYetPaid (non-cash accrual)
  - Not the same as: PropertyPlantAndEquipmentAdditions (additions including non-cash)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  (Millions, except employees) 2025 2024 2025 2024 2025 2024
  Americas 35,500 36,000 $ 663 $ 829 $ 5,123 $ 5,284
  Asia Pacific 13,500 13,500 114 128 1,010 1,053
  Europe, Middle East and Africa 11,500 12,000 133 147 968 1,051
> Total Company 60,500 61,500 $ 910 $ 1,104 $ 7,101 $ 7,388
  Employment: Employment decreased in 2025 when compared to 2024. The above table, as applicable, includes the impact of acquisitions, net of divestitures, and other actions.
  Capital Spending/Property, Plant and Equipment - Net: Amounts relative to these items in the above table relate to 3M's continuing operations and do not include amounts associated with discontinued operations (refer to N

  Accounts payable 21 46 138
  Other — net (3,145) (5,424) 14,761
  Net cash provided by (used in) operating activities 2,306 1,819 6,680
  Cash flows from investing activities
> Purchases of property, plant and equipment (PP&E) (910) (1,181) (1,615)
  Proceeds from sale of PP&E and other assets 95 61 119
  Purchases of marketable securities and investments (1,305) (4,153) (1,466)

  Safety and Industrial $ 347 $ 373 $ 285
  Transportation and Electronics 300 468 723
  Consumer 61 80 105
  Corporate and Other 202 183 275
> Total continuing operations $ 910 $ 1,104 $ 1,388
  101
  Table of Contents
```

## H-2611-153  (generated)

**Q:** What was FedEx's cash and cash equivalents at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **FDX cash_and_equivalents FY2023** (period ending 2023-05-31): $6,856.0 million (6,856,000,000)
  - filing: 10-K 0000950170-24-083577 -> https://www.sec.gov/Archives/edgar/data/1048911/000095017024083577/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Cash and cash equivalents at end of period
  $
  6,501
  $
> 6,856
  Cash Provided by Operating Activities. Cash flows from operating activities decreased $0.5 billion in 2024 primarily due to working capital changes, driven by an increase in accounts receivable, partially offset by an in
  Cash Used in Investing Activities. Capital expenditures were 16% lower in 2024 primarily due to decreased spending on package handling and ground support equipment and information technology. See "Capital Resources" belo

  Cash and cash equivalents
  $
  6,501
  $
> 6,856
  Receivables, less allowances of $775 and $800
  10,087

  )
  (190
  )
  Cash and cash equivalents at beginning of period
> 6,856
  6,897
  7,087
```
- **FDX cash_and_equivalents FY2024** (period ending 2024-05-31): $6,501.0 million (6,501,000,000)
  - filing: 10-K 0001048911-25-000011 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891125000011/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other, net (30) (11)
  Cash used in financing activities (4,019) (3,426)
  Effect of exchange rate changes on cash 76 (41)
  Net decrease in cash and cash equivalents $ (999) $ (355)
> Cash and cash equivalents at end of period $ 5,502 $ 6,501
  Cash Provided by Operating Activities. Cash flows from operating activities decreased $1.3 billion in 2025 primarily due to working capital changes driven by an increase in accounts receivable and a decrease in accrued i
  Cash Used in Investing Activities. Capital expenditures decreased in 2025 primarily due to decreased spending on aircraft and related equipment, facilities and other, vehicles and trailers, and information and technology

  May 31,
  2025 2024
  ASSETS
  CURRENT ASSETS
> Cash and cash equivalents $ 5,502 $ 6,501
  Receivables, less allowances of $773 and $775 11,368 10,087
  Spare parts, supplies, and fuel, less allowances of $308 and $288 602 614

  Other, net (30) (11) 1
  Cash used in financing activities (4,019) (3,426) (2,597)
  Effect of exchange rate changes on cash 76 (41) (118)
  Net decrease in cash and cash equivalents (999) (355) (41)
> Cash and cash equivalents at beginning of period 6,501 6,856 6,897
  Cash and cash equivalents at end of period $ 5,502 $ 6,501 $ 6,856
  The accompanying notes are an integral part of these consolidated financial statements.
```
- **FDX cash_and_equivalents FY2025** (period ending 2025-05-31): $5,502.0 million (5,502,000,000)
  - filing: 10-K 0001048911-26-000105 -> https://www.sec.gov/Archives/edgar/data/1048911/000104891126000105/
  - Metric: Cash and cash equivalents (balance sheet, at fiscal year end)
  - Also called: cash, cash and cash equivalents, cash balance
  - Not the same as: CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents (includes restricted cash (cash-flow statement total))
  - Not the same as: CashCashEquivalentsAndShortTermInvestments (includes short-term investments)
  - Not the same as: MarketableSecuritiesCurrent (investments)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Other, net (55) (30)
  Cash provided by (used in) financing activities 2,749 (4,019)
  Effect of exchange rate changes on cash 46 76
  Net increase (decrease) in cash and cash equivalents 7,809 (999)
> Cash and cash equivalents at the end of period $ 13,311 $ 5,502
  Cash Provided by Operating Activities. Cash flows from operating activities increased $1.9 billion in 2026 primarily due to higher net income, net of non-cash adjustments, and favorable working capital changes driven by 
  Cash Used in Investing Activities. Capital expenditures decreased $0.2 billion in fiscal 2026 primarily due to lower spending on "aircraft and related equipment" at Federal Express and "vehicles and trailers" at Federal 

  May 31,
  2026 2025
  ASSETS
  CURRENT ASSETS
> Cash and cash equivalents $ 13,311 $ 5,502
  Receivables, less allowances of $864 and $773 12,672 11,368
  Spare parts, supplies, and fuel, less allowances of $324 and $308 669 602

  Other, net (55) (30) (11)
  Cash provided by (used in) financing activities 2,749 (4,019) (3,426)
  Effect of exchange rate changes on cash 46 76 (41)
  Net increase (decrease) in cash and cash equivalents 7,809 (999) (355)
> Cash and cash equivalents at beginning of period 5,502 6,501 6,856
  Cash and cash equivalents at end of period $ 13,311 $ 5,502 $ 6,501
  The accompanying notes are an integral part of these consolidated financial statements.
```

## H-2611-154  (generated)

**Q:** List Mondelēz International's research and development expense for FY2023 through FY2025.

**Expected outcome:** answer

- **MDLZ research_and_development FY2023** (period ending 2023-12-31): $380.0 million (380,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We recognize revenue when control over the products transfers to our customers, which generally occurs upon delivery or shipment of the products. We account for product shipping, handling and insurance as fulfillment act
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh
```
- **MDLZ research_and_development FY2024** (period ending 2024-12-31): $400.0 million (400,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We recognize revenue when control over the products transfers to our customers, which generally occurs upon delivery or shipment of the products. We account for product shipping, handling and insurance as fulfillment act
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh

  Principal Amount
  USD Equivalent
  May 2025 4.250% May 2028 $700 $700
  May 2025 4.500% May 2030 $500 $500
> May 2025 5.125% May 2035 $400 $400
  During 2024, we issued the following notes (in millions):
  Issuance Date Interest Rate Maturity Date

  Decreases relating to settlements with taxing authorities (58) (20) (11)
  Reductions resulting from the lapse of the applicable
  statute of limitations (14) (20) (29)
  Currency/other 26 (24) 5
> December 31 $ 400 $ 436 $ 442
  As of January 1, 2025, our unrecognized tax benefits were $436 million. If we had recognized all of these benefits, the net impact on our income tax provision would have been $348 million. Our unrecognized tax benefits w
  In connection with the 2017 enacted U.S. tax reform, we recorded a $1.3 billion transition tax liability that is payable in installments through 2026. As of December 31, 2025, the remaining liability was approximately $9
```
- **MDLZ research_and_development FY2025** (period ending 2025-12-31): $400.0 million (400,000,000)
  - filing: 10-K 0001628280-26-005345 -> https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  We recognize revenue when control over the products transfers to our customers, which generally occurs upon delivery or shipment of the products. We account for product shipping, handling and insurance as fulfillment act
  Revenues are recorded net of trade and sales incentives and estimated product returns. Known or expected pricing or revenue adjustments, such as trade discounts, rebates or returns, are estimated at the time of sale. We 
  Key sales terms, such as pricing and quantities ordered, are established on a frequent basis such that most customer arrangements and related incentives have a one year or shorter duration. As such, we do not capitalize 
  Marketing, Advertising and Research and Development
> We promote our products with marketing and advertising programs. These programs include, but are not limited to, cooperative advertising, in-store displays and consumer marketing promotions. For interim reporting purpose
  Stock-based Compensation
  We maintain a share-based compensation plan, which authorizes the granting of various equity-based incentives, including stock options (including stock appreciation rights), deferred stock units (DSUs) and performance sh

  Principal Amount
  USD Equivalent
  May 2025 4.250% May 2028 $700 $700
  May 2025 4.500% May 2030 $500 $500
> May 2025 5.125% May 2035 $400 $400
  During 2024, we issued the following notes (in millions):
  Issuance Date Interest Rate Maturity Date

  Decreases relating to settlements with taxing authorities (58) (20) (11)
  Reductions resulting from the lapse of the applicable
  statute of limitations (14) (20) (29)
  Currency/other 26 (24) 5
> December 31 $ 400 $ 436 $ 442
  As of January 1, 2025, our unrecognized tax benefits were $436 million. If we had recognized all of these benefits, the net impact on our income tax provision would have been $348 million. Our unrecognized tax benefits w
  In connection with the 2017 enacted U.S. tax reform, we recorded a $1.3 billion transition tax liability that is payable in installments through 2026. As of December 31, 2025, the remaining liability was approximately $9
```

## H-2611-155  (generated)

**Q:** List ConocoPhillips's research and development expense for FY2023 through FY2025.

**Expected outcome:** answer

- **COP research_and_development FY2023** (period ending 2023-12-31): $81.0 million (81,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Natural gas liquids (MBD)
  Consolidated operations 411 304 279
  Equity affiliates 8 8 8
  Total natural gas liquids 419 312 287
> Bitumen (MBD) 133 122 81
  Natural gas (MMCFD)
  Consolidated operations 2,859 2,200 1,916

  Net Income (Loss) ($MM) $ 741 712 402
  Average Net Production
  Crude oil (MBD) 17 17 9
  Natural gas liquids (MBD) 6 6 3
> Bitumen (MBD) 133 122 81
  Natural gas (MMCFD) 125 115 65
  Total Production (MBOED) 177 164 104

  Total liabilities assumed $ 10,148
  Net assets acquired $ 16,507
  With the completion of the transaction, we acquired proved properties of approximately $13.2 billion, with $12.1 billion in Lower 48 and $1.1 billion in Equatorial Guinea, and unproved properties of $10.8 billion in Lowe
  We have recognized approximately $587 million of transaction-related costs, the majority of which were expensed in the fourth quarter of 2024. These non-recurring costs related primarily to employee severance and related
> 81
  ConocoPhillips 2025 10-K
  Notes to Consolidated Financial Statements
```
- **COP research_and_development FY2024** (period ending 2024-12-31): $81.0 million (81,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Natural gas liquids (MBD)
  Consolidated operations 411 304 279
  Equity affiliates 8 8 8
  Total natural gas liquids 419 312 287
> Bitumen (MBD) 133 122 81
  Natural gas (MMCFD)
  Consolidated operations 2,859 2,200 1,916

  Net Income (Loss) ($MM) $ 741 712 402
  Average Net Production
  Crude oil (MBD) 17 17 9
  Natural gas liquids (MBD) 6 6 3
> Bitumen (MBD) 133 122 81
  Natural gas (MMCFD) 125 115 65
  Total Production (MBOED) 177 164 104

  Total liabilities assumed $ 10,148
  Net assets acquired $ 16,507
  With the completion of the transaction, we acquired proved properties of approximately $13.2 billion, with $12.1 billion in Lower 48 and $1.1 billion in Equatorial Guinea, and unproved properties of $10.8 billion in Lowe
  We have recognized approximately $587 million of transaction-related costs, the majority of which were expensed in the fourth quarter of 2024. These non-recurring costs related primarily to employee severance and related
> 81
  ConocoPhillips 2025 10-K
  Notes to Consolidated Financial Statements
```
- **COP research_and_development FY2025** (period ending 2025-12-31): $78.0 million (78,000,000)
  - filing: 10-K 0001163165-26-000009 -> https://www.sec.gov/Archives/edgar/data/1163165/000116316526000009/
  - Metric: Research and development expense (income statement, for the fiscal year)
  - Also called: research and development, R&D, R&D expense, research spending, R&D spend
  - Not the same as: ResearchAndDevelopmentInProcess (acquired in-process R&D only)
  - Not the same as: ShareBasedCompensation (stock compensation across all functions)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Natural gas ($ per MCF) 3.81 3.90 4.47
  The Alaska segment primarily explores for, produces, transports and markets crude oil, NGLs and natural gas. In 2025, Alaska contributed 12 percent of our consolidated liquids production and one percent of our consolidat
  Net Income (Loss)
  Alaska reported earnings of $730 million in 2025, compared with earnings of $1,326 million in 2024.
> Decreases to earnings included lower revenues resulting from lower commodity prices of $509 million, partly offset by higher produced volumes of $78 million. Additional decreases to earnings included higher production an
  Production
  Average production increased five MBOED in 2025 compared with 2024, primarily due to new wells online and less downtime.

  Net cash used in investing activities (8,836) (11,150) (12,000)
  Cash flows from financing activities
  Issuance of debt — 5,591 3,787
  Repayment of debt (913) (4,981) (1,379)
> Issuance of company common stock (100) (78) (52)
  Repurchase of company common stock (5,018) (5,463) (5,400)
  Dividends paid (3,995) (3,646) (5,583)

  •Property Dispositions—When complete units of depreciable property are sold, the asset cost and related accumulated depreciation are eliminated, with any gain or loss reflected in the "Gain (loss) on dispositions" line o
  •Asset Retirement Obligations and Environmental Costs—The fair value of legal obligations to retire and remove long-lived assets are recorded in the period in which the obligation is incurred (typically when the asset is
  Environmental expenditures are expensed or capitalized, depending upon their future economic benefit. Expenditures relating to an existing condition caused by past operations, and those having no future economic benefit,
  ConocoPhillips 2025 10-K
> 78
  Notes to Consolidated Financial Statements
  Table of Contents
```

## H-2611-156  (generated)

**Q:** List UnitedHealth Group's stock-based compensation expense for FY2023 through FY2025.

**Expected outcome:** answer

- **UNH share_based_compensation FY2023** (period ending 2023-12-31): $1,059.0 million (1,059,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Purchases of redeemable noncontrolling interests (165) (280) (730) 115
  Loans to care providers - cyberattack — (9,033) — 9,033
  Originations and purchases of loans, net of repayments and maturities (2,815) (1,569) (1,051) (1,246)
  Customer funds administered — (1,560) (521) 1,560
> Other (341) (1,743) (1,059) 1,402
  Total uses of cash (24,913) (47,625) (33,421) 22,712
  Effect of exchange rate changes on cash and cash equivalents 40 (61) 97 101

  Net earnings $ 12,807 $ 15,242 $ 23,144
  Noncash items:
  Depreciation and amortization 4,361 4,099 3,972
  Deferred income taxes (1,752) (296) (245)
> Share-based compensation 971 1,018 1,059
  Loss on sale of subsidiary and subsidiaries held for sale 265 8,310 —
  Net gains on dispositions and other strategic transactions (910) (3,333) (489)

  Total fair value of restricted shares vested 553 690 803
  Employee Stock Purchase Plan
  Number of shares purchased 1 1 1
  Share-Based Compensation Items
> Share-based compensation expense, before tax $ 971 $ 1,018 $ 1,059
  Share-based compensation expense, net of tax effects 865 896 937
  Income tax benefit realized from share-based award exercises 130 216 231
```
- **UNH share_based_compensation FY2024** (period ending 2024-12-31): $1,018.0 million (1,018,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net earnings $ 12,807 $ 15,242 $ 23,144
  Noncash items:
  Depreciation and amortization 4,361 4,099 3,972
  Deferred income taxes (1,752) (296) (245)
> Share-based compensation 971 1,018 1,059
  Loss on sale of subsidiary and subsidiaries held for sale 265 8,310 —
  Net gains on dispositions and other strategic transactions (910) (3,333) (489)

  Total fair value of restricted shares vested 553 690 803
  Employee Stock Purchase Plan
  Number of shares purchased 1 1 1
  Share-Based Compensation Items
> Share-based compensation expense, before tax $ 971 $ 1,018 $ 1,059
  Share-based compensation expense, net of tax effects 865 896 937
  Income tax benefit realized from share-based award exercises 130 216 231
```
- **UNH share_based_compensation FY2025** (period ending 2025-12-31): $971.0 million (971,000,000)
  - filing: 10-K 0000731766-26-000062 -> https://www.sec.gov/Archives/edgar/data/731766/000073176626000062/
  - Metric: Stock-based compensation expense (cash flow, for the fiscal year)
  - Also called: stock-based compensation, share-based compensation, SBC, stock compensation
  - Not the same as: EmployeeBenefitsAndShareBasedCompensation (includes other employee benefits)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Net earnings $ 12,807 $ 15,242 $ 23,144
  Noncash items:
  Depreciation and amortization 4,361 4,099 3,972
  Deferred income taxes (1,752) (296) (245)
> Share-based compensation 971 1,018 1,059
  Loss on sale of subsidiary and subsidiaries held for sale 265 8,310 —
  Net gains on dispositions and other strategic transactions (910) (3,333) (489)

  $2,000 5.15%, Jul 2034 2,015 1,959
  $1,750 5.2%, Apr 2063 1,710 1,710
  $1,000 5.3%, June 2035 992 —
  $1,100 5.5%, Apr 2064 1,086 1,085
> $1,000 4.625%, Jul 2035 1,001 971
  $1,850 5.75%, Jul 2064 1,822 1,822
  Total short-term borrowings and long-term debt $ 77,681 $ 76,180

  Total fair value of restricted shares vested 553 690 803
  Employee Stock Purchase Plan
  Number of shares purchased 1 1 1
  Share-Based Compensation Items
> Share-based compensation expense, before tax $ 971 $ 1,018 $ 1,059
  Share-based compensation expense, net of tax effects 865 896 937
  Income tax benefit realized from share-based award exercises 130 216 231
```

## H-2611-157  (generated)

**Q:** What was Intuitive Surgical's total stockholders' equity at the end of each of fiscal 2023, 2024 and 2025?

**Expected outcome:** answer

- **ISRG stockholders_equity FY2023** (period ending 2023-12-31): $13,307.6 million (13,307,600,000)
  - filing: 10-K 0001035267-25-000017 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526725000017/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock, 600.0 shares authorized, $0.001 par value, 356.6 shares and 352.3 shares issued and outstanding as of December 31, 2024, and 2023, respectively 0.4 0.4
  Additional paid-in capital 9,681.3 8,576.4
  Retained earnings 6,803.3 4,743.0
  Accumulated other comprehensive loss (51.3) (12.2)
> Total Intuitive Surgical, Inc. stockholders' equity 16,433.7 13,307.6
  Noncontrolling interest in joint venture 95.9 89.7
  Total stockholders' equity 16,529.6 13,397.3

  Repurchase and retirement of common stock (1.7) — (18.7) (397.6) — (416.3) — (416.3)
  Net income attributable to Intuitive Surgical, Inc. — — — 1,798.0 — 1,798.0 — 1,798.0
  Other comprehensive income (loss) — — — — 150.3 150.3 (0.3) 150.0
  Net income attributable to noncontrolling interest in joint venture — — — — — — 19.3 19.3
> Balances as of December 31, 2023 352.3 $ 0.4 $ 8,576.4 $ 4,743.0 $ (12.2) $ 13,307.6 $ 89.7 $ 13,397.3
  Issuance of common stock through employee stock plans 5.0 — 429.4 — — 429.4 — 429.4
  Shares withheld related to net share settlement of equity awards (0.7) — (7.7) (262.3) — (270.0) — (270.0)
```
- **ISRG stockholders_equity FY2024** (period ending 2024-12-31): $16,433.7 million (16,433,700,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Common stock, 600.0 shares authorized, $0.001 par value, 355.1 shares and 356.6 shares issued and outstanding as of December 31, 2025, and 2024, respectively 0.4 0.4
  Additional paid-in capital 10,768.5 9,681.3
  Retained earnings 7,011.8 6,803.3
  Accumulated other comprehensive income (loss) 43.3 (51.3)
> Total Intuitive Surgical, Inc. stockholders' equity 17,824.0 16,433.7
  Noncontrolling interest in joint venture 117.7 95.9
  Total stockholders' equity 17,941.7 16,529.6

  Cash dividends declared and paid by joint venture — — — — — — (8.0) (8.0)
  Net income attributable to Intuitive Surgical, Inc. — — — 2,322.6 — 2,322.6 — 2,322.6
  Other comprehensive income (loss) — — — — (39.1) (39.1) (0.7) (39.8)
  Net income attributable to noncontrolling interest in joint venture — — — — — — 14.9 14.9
> Balances as of December 31, 2024 356.6 $ 0.4 $ 9,681.3 $ 6,803.3 $ (51.3) $ 16,433.7 $ 95.9 $ 16,529.6
  Issuance of common stock — — 12.3 — — 12.3 — 12.3
  Issuance of common stock through employee stock plans 4.0 — 350.3 — — 350.3 — 350.3
```
- **ISRG stockholders_equity FY2025** (period ending 2025-12-31): $17,824.0 million (17,824,000,000)
  - filing: 10-K 0001035267-26-000010 -> https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/
  - Metric: Total stockholders' equity (balance sheet, at fiscal year end)
  - Also called: stockholders equity, shareholders equity, total equity, book value, net assets
  - Not the same as: LiabilitiesAndStockholdersEquity (includes liabilities)
  - Not the same as: CommonStockValue (par value of common stock only)
  - Must be the consolidated total for the whole company.
  - value not found printed in the filing text (a sum, a table split by the conversion, or a wrong value): check the statement in the filing

## H-2611-158  (generated)

**Q:** List Eli Lilly's basic earnings per share for FY2023 through FY2025.

**Expected outcome:** answer

- **LLY eps_basic FY2023** (period ending 2023-12-31): 5.82 USD/shares
  - filing: 10-K 0000059478-26-000013 -> https://www.sec.gov/Archives/edgar/data/59478/000005947826000013/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income taxes 25,731 12,680 6,554
  Income taxes 5,091 2,090 1,314
  Net income $ 20,640 $ 10,590 $ 5,240
  Earnings per share:
> Basic $ 23.00 $ 11.76 $ 5.82
  Diluted $ 22.95 $ 11.71 $ 5.80
  Shares used in calculation of earnings per share:
```
- **LLY eps_basic FY2024** (period ending 2024-12-31): 11.76 USD/shares
  - filing: 10-K 0000059478-26-000013 -> https://www.sec.gov/Archives/edgar/data/59478/000005947826000013/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income taxes 25,731 12,680 6,554
  Income taxes 5,091 2,090 1,314
  Net income $ 20,640 $ 10,590 $ 5,240
  Earnings per share:
> Basic $ 23.00 $ 11.76 $ 5.82
  Diluted $ 22.95 $ 11.71 $ 5.80
  Shares used in calculation of earnings per share:
```
- **LLY eps_basic FY2025** (period ending 2025-12-31): 23 USD/shares
  - filing: 10-K 0000059478-26-000013 -> https://www.sec.gov/Archives/edgar/data/59478/000005947826000013/
  - Metric: Basic earnings per share (income statement, for the fiscal year)
  - Also called: basic EPS, basic earnings per share
  - Not the same as: EarningsPerShareDiluted (diluted)
  - Not the same as: IncomeLossFromContinuingOperationsPerBasicShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  Income before income taxes 25,731 12,680 6,554
  Income taxes 5,091 2,090 1,314
  Net income $ 20,640 $ 10,590 $ 5,240
  Earnings per share:
> Basic $ 23.00 $ 11.76 $ 5.82
  Diluted $ 22.95 $ 11.71 $ 5.80
  Shares used in calculation of earnings per share:
```

## H-2611-159  (generated)

**Q:** List ExxonMobil's diluted earnings per share for FY2023 through FY2025.

**Expected outcome:** answer

- **XOM eps_diluted FY2023** (period ending 2023-12-31): 8.89 USD/shares
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  FINANCIAL INFORMATION
  (millions of dollars, except where stated otherwise) 2025 2024 2023
  Sales and other operating revenue 323,905 339,247 334,697
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
> Earnings (loss) per common share (dollars) 6.70 7.84 8.89
  Earnings (loss) per common share – assuming dilution (dollars) 6.70 7.84 8.89
  Earnings (loss) to average ExxonMobil share of equity (percent) 11.0 14.4 18.0

  (millions of dollars, except where stated otherwise) 2025 2024 2023
  Sales and other operating revenue 323,905 339,247 334,697
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
  Earnings (loss) per common share (dollars) 6.70 7.84 8.89
> Earnings (loss) per common share – assuming dilution (dollars) 6.70 7.84 8.89
  Earnings (loss) to average ExxonMobil share of equity (percent) 11.0 14.4 18.0
  Working capital 11,052 21,683 31,293

  Net income (loss) including noncontrolling interests 29,764 35,063 37,354
  Net income (loss) attributable to noncontrolling interests 920 1,383 1,344
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
  Earnings (loss) per common share (dollars)
> 2 6.70 7.84 8.89
  Earnings (loss) per common share - assuming dilution (dollars)
  2 6.70 7.84 8.89
```
- **XOM eps_diluted FY2024** (period ending 2024-12-31): 7.84 USD/shares
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  FINANCIAL INFORMATION
  (millions of dollars, except where stated otherwise) 2025 2024 2023
  Sales and other operating revenue 323,905 339,247 334,697
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
> Earnings (loss) per common share (dollars) 6.70 7.84 8.89
  Earnings (loss) per common share – assuming dilution (dollars) 6.70 7.84 8.89
  Earnings (loss) to average ExxonMobil share of equity (percent) 11.0 14.4 18.0

  (millions of dollars, except where stated otherwise) 2025 2024 2023
  Sales and other operating revenue 323,905 339,247 334,697
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
  Earnings (loss) per common share (dollars) 6.70 7.84 8.89
> Earnings (loss) per common share – assuming dilution (dollars) 6.70 7.84 8.89
  Earnings (loss) to average ExxonMobil share of equity (percent) 11.0 14.4 18.0
  Working capital 11,052 21,683 31,293

  Net income (loss) including noncontrolling interests 29,764 35,063 37,354
  Net income (loss) attributable to noncontrolling interests 920 1,383 1,344
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
  Earnings (loss) per common share (dollars)
> 2 6.70 7.84 8.89
  Earnings (loss) per common share - assuming dilution (dollars)
  2 6.70 7.84 8.89
```
- **XOM eps_diluted FY2025** (period ending 2025-12-31): 6.7 USD/shares
  - filing: 10-K 0000034088-26-000045 -> https://www.sec.gov/Archives/edgar/data/34088/000003408826000045/
  - Metric: Diluted earnings per share (income statement, for the fiscal year)
  - Also called: diluted EPS, diluted earnings per share
  - Not the same as: EarningsPerShareBasic (basic)
  - Not the same as: IncomeLossFromContinuingOperationsPerDilutedShare (continuing operations only)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  FINANCIAL INFORMATION
  (millions of dollars, except where stated otherwise) 2025 2024 2023
  Sales and other operating revenue 323,905 339,247 334,697
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
> Earnings (loss) per common share (dollars) 6.70 7.84 8.89
  Earnings (loss) per common share – assuming dilution (dollars) 6.70 7.84 8.89
  Earnings (loss) to average ExxonMobil share of equity (percent) 11.0 14.4 18.0

  (millions of dollars, except where stated otherwise) 2025 2024 2023
  Sales and other operating revenue 323,905 339,247 334,697
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
  Earnings (loss) per common share (dollars) 6.70 7.84 8.89
> Earnings (loss) per common share – assuming dilution (dollars) 6.70 7.84 8.89
  Earnings (loss) to average ExxonMobil share of equity (percent) 11.0 14.4 18.0
  Working capital 11,052 21,683 31,293

  Net income (loss) including noncontrolling interests 29,764 35,063 37,354
  Net income (loss) attributable to noncontrolling interests 920 1,383 1,344
  Net income (loss) attributable to ExxonMobil 28,844 33,680 36,010
  Earnings (loss) per common share (dollars)
> 2 6.70 7.84 8.89
  Earnings (loss) per common share - assuming dilution (dollars)
  2 6.70 7.84 8.89
```

## H-2611-160  (generated)

**Q:** List Danaher's cost of revenue for FY2023 through FY2025.

**Expected outcome:** answer

- **DHR cost_of_revenue FY2023** (period ending 2023-12-31): $9,856.0 million (9,856,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2025 2024 2023
  Sales $ 24,568 $ 23,875 $ 23,890
> Cost of sales (10,045) (9,669) (9,856)
  Gross profit $ 14,523 $ 14,206 $ 14,034
  Gross profit margin 59.1 % 59.5 % 58.7 %

  ($ and shares in millions, except per share amounts)
  Year Ended December 31
  2025 2024 2023
  Sales $ 24,568 $ 23,875 $ 23,890
> Cost of sales (10,045) (9,669) (9,856)
  Gross profit 14,523 14,206 14,034
  Operating costs:
```
- **DHR cost_of_revenue FY2024** (period ending 2024-12-31): $9,669.0 million (9,669,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2025 2024 2023
  Sales $ 24,568 $ 23,875 $ 23,890
> Cost of sales (10,045) (9,669) (9,856)
  Gross profit $ 14,523 $ 14,206 $ 14,034
  Gross profit margin 59.1 % 59.5 % 58.7 %

  ($ and shares in millions, except per share amounts)
  Year Ended December 31
  2025 2024 2023
  Sales $ 24,568 $ 23,875 $ 23,890
> Cost of sales (10,045) (9,669) (9,856)
  Gross profit 14,523 14,206 14,034
  Operating costs:
```
- **DHR cost_of_revenue FY2025** (period ending 2025-12-31): $10,045.0 million (10,045,000,000)
  - filing: 10-K 0000313616-26-000062 -> https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/
  - Metric: Cost of revenue (income statement, for the fiscal year)
  - Also called: cost of revenue, cost of sales, cost of goods sold, COGS, cost of products and services
  - Not the same as: CostsAndExpenses (total costs and expenses)
  - Not the same as: OperatingExpenses (operating expenses)
  - Must be the consolidated total for the whole company.
  - where the value is printed:
```
  COST OF SALES AND GROSS PROFIT
  Year Ended December 31
  ($ in millions) 2025 2024 2023
  Sales $ 24,568 $ 23,875 $ 23,890
> Cost of sales (10,045) (9,669) (9,856)
  Gross profit $ 14,523 $ 14,206 $ 14,034
  Gross profit margin 59.1 % 59.5 % 58.7 %

  ($ and shares in millions, except per share amounts)
  Year Ended December 31
  2025 2024 2023
  Sales $ 24,568 $ 23,875 $ 23,890
> Cost of sales (10,045) (9,669) (9,856)
  Gross profit 14,523 14,206 14,034
  Operating costs:
```
