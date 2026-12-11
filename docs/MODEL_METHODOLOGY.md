# Integrated GOLF methodology - 2026-10-19

Intended user: buy-side investment committee; fund owns no position. Security: NYSE GOLF common equity, USD/share. Decision horizon: 3-5 years, monitored each quarter. No sector view is attributed to the student or senior analysts by this model.

## Date and evidence contract

Valuation/discount base **2025-12-31**; five full calendar forecasts 2026-2030 discounted at year ends t=1..5. Opening balance sheet is FY2025. Operating evidence cutoff **2026-08-06**, with research/implementation on **2026-10-19**. This is explicitly a hindsight-informed classroom valuation, not information available on 2025-12-31 and not a current recommendation. Both 2025 annual statements published February 2026 and August 2026 guidance are later than the opening date. A current decision needs an actual-to-date roll-forward and remaining-period cash flows; merely changing the document date is invalid.

Opening-date GOLF common-share Close is **$79.82**, independently agreeing across two secondary sources, researched 2026-10-19: [Quiver historical table](https://www.quiverquant.com/stock/GOLF/historical-prices/), 2025-12-31 row, Close (not adjusted Close $79.15); [Trading212 share instrument](https://www.trading212.com/trading-instruments/invest/GOLF.US), same date. Sources disagree on some intraday fields; only agreed close is used. These are assistant checks, not student verification or exchange-certified data. The saved $85.27/$85.29 September 10 observations remain in historical reports; neither replaces the opening-date price. New reverse DCF uses $79.82. Evidence dates and retrieval dates are distinct.

## Shared operating architecture

`financial_projection.py` retains its historical/classroom FCFE engine and inputs unchanged. `integrated_golf.py` calls its `project_golf` accounting engine using one shared assumption dictionary for statements, FCFF, scenarios, one-way tests, reverse DCF and workbench. `GOLF/valuation/dcf.py:integrated_model` exposes the integrated engine; historical `model()` remains reproducible. New results never overwrite the September/October historical reports.

2025 base net sales 2,558.730; gross profit 1,221.254; SG&A 833.419; R&D 76.506; intangible amortization 11.901; reported EBIT **299.428**. Source [2025 10-K](https://www.sec.gov/Archives/edgar/data/1672013/000167201326000057/golf-20251231.htm), filed 2026-02-27, statements of operations F-5. Historical cash flow from operations 194.370 (filing CF F-7; approximately 194.4 in MD&A) and physical capex 74.342. A source locator/number should be checked personally before submission.

Normalization: remove **13.687** VBR expense from SG&A (Note 24; no further material costs expected), giving normalized SG&A **819.732** and normalized EBIT **313.115**. Forecast SG&A/GP = 819.732/1,221.254. Preserve remaining VBR cash obligation **9.855** as a separate bridge claim rather than adding the expense back each year. Forecast statements keep the historical liability grouped flat; DCF deducts it once, conservatively without a tax benefit. This avoids assuming already accrued severance disappears. The forecast does not model its actual payment timing.

2025 Lionscore deconsolidation gain **20.9** was below EBIT (Note 8), so do not add/subtract it again from operating FCFF. Its remaining equity-method investment **13.0** is added separately to equity at book-value proxy; no equity-method income is forecast in operating EBIT. No 2026 tariff refund is forecast: use normalized gross-margin judgment rather than annualizing interim reported gross profit. The 2024 recast moved 2023 distribution costs 132.474 from SG&A into COGS with no EBIT effect; use comparable historical margins. Product-launch timing is handled by full-year 2026 guidance, not extrapolating Q2 club growth. See contamination catalog below.

Company-specific revenues: opening clubs **775.2**, balls **821.0**, other products **962.530** (derived residual), all millions, FY2025 10-K MD&A product sales. 2026 total **2,662.5** guidance midpoint (August 6 release, 2026 Outlook); category shares held at opening mix for lack of a defensible full-year split. Separate category growth applies **2027-2030**, not 2026. Category economics share company-level margins: no claim of product-specific profit or cash-conversion knowledge.

Receivables less payables net operating funding **217.480 - 156.984 = 60.496**, or **2.3643% of base sales**, replaces the uncalibrated 0.8% classroom rule. Incremental funding uses that ratio times revenue change; inventory is separately COGS x ending days/365. Grouped other assets absorb net receivable/payable movement while other liabilities stay flat. This is a net presentation, not a detailed AR/AP forecast. Prepayments other than ERP, operating accruals, tax/FX/OCI and lease roll-forwards remain simplified. A detailed gross-account forecast may change cash requirements; articulation alone does not validate the simplification.

## FCFF and cash-flow classifications

FCFF = EBIT x (1-tax) + PP&E depreciation + intangible amortization + cloud amortization + impairment - physical capex - capitalized ERP - change in operating working capital.

Physical capex grows PP&E; depreciation reduces it. ERP grows cloud assets within other assets; cloud amortization reduces them and is already embedded in SG&A. Add cloud amortization back once; do not separately deduct it from EBIT a second time. Reverse embedded historical PP&E depreciation from gross-profit/expense ratios before the explicit PP&E depreciation charge. Intangible amortization is separately expensed and added back. Debt-cost amortization is financing, excluded from operating FCFF; it remains in NI/CFO reconciliation. Forecast income tax on positive pretax earnings; FCFF taxes on EBIT, with no interest tax shield in FCFF. All saved case pretax profits remain positive; distress tax-loss carryforwards are not modeled.

The statement cash-flow presentation classifies cloud implementation spending in operating cash flow, consistent with the filing policy; physical capex is investing; borrowing, repayments, dividends and repurchases are financing. FCFF treats cloud costs as operating capital investment regardless of statement classification. Thus ERP is deducted only once in FCFF. CFO + CFI + CFF ties to cash change.

Operating leases remain operating expenses; do not add lease liabilities to DCF debt without removing lease expense and rebuilding cash flows. Finance-lease interest/principal is in the debt schedule and full principal is in the bridge. No new finance-lease investment is forecast. Stock compensation remains an economic expense embedded in operating costs, with no FCFF addback, economically approximating cash replacement. No issuance credit is added to equity. This deliberately avoids free cash-flow value from ignoring compensation, but share issuance and future dilution still need monitoring. Holding other liabilities and operating lease assets flat is a simplification, not a filed outlook.

## WACC and terminal convention

WACC components are explicitly **scenario judgments**, not a completed dated CAPM: risk-free 4.0%, beta 1.10, ERP 5.0%, cost of equity 9.5%, debt weight 20%, equity weight 80%, tax 23%. Debt cost 5.625% is the 2025 notes coupon (10-K Note 11), used as a proxy, not a current marginal debt yield. WACC = .80 x .095 + .20 x .05625 x (1-.23) = **8.46625%**. Risk-free/beta/ERP/target weights lack independently sourced market calibration; do not describe them as observed market estimates. The historical 8% FCFE discount rate is a different investor-return convention. Sensitivity WACC 7.5%-10.5% illustrates model risk, not an empirical confidence interval.

Terminal end-2030 value = FCFF2031/(WACC-g). Terminal NOPAT = 2030 NOPAT x (1+g); terminal net reinvestment = NOPAT2031 x g/ROIC. Base g **2.5%**, ROIC **12%**, so 20.833% of terminal NOPAT is reinvested. This replaces extrapolating arbitrary ERP dollars and depreciation forever. ROIC is judgment, not reported company ROIC; it aggregates net physical, intangible and operating-WC investment. The transition from explicit asset schedules to steady-state economics is abrupt and must be challenged. WACC > g, ROIC > g, finite positive shares are enforced. g-grid increases value in the tested range where ROIC exceeds WACC; it is not a universal law for growth at any return.

## Opening enterprise-equity bridge

Reported debt carrying value **942.910** = short-term 16.005 + current LT 0.661 + LT 926.244. Add **7.374** unamortized note issuance costs and **0.550** current finance leases classified in accrued liabilities = principal/finance-lease claim **950.834**. Independently, notes 500 + local facilities 16.005 + other term 2.095 + finance leases 1.433 + revolver 431.301 = 950.834. In the statement engine debt 512.159 plus revolver 431.301 includes the current-lease reclassification; other liabilities **613.903** exclude it.

EV minus debt 950.834 plus unrestricted cash **48.7** minus pension/postretirement net claim **74.370** minus redeemable minority **1.770** minus VBR obligation **9.855** plus nonoperating investment **13.0** = common equity. Pension 62.858 + 11.512 includes current and long-term balances, net of pension asset 4.572 (Note 13); subtracting only the long-term 68.756 would miss current obligations. Parent shareholders' equity equals consolidated common equity at this opening date; other noncontrolling equity is zero. No 2026 VIE financing claim is retroactively imported into 2025; Lionscore deconsolidated January 2025, and new 2026 JV financing belongs to a refreshed valuation. Deferred taxes not separately added to equity; forecast tax is a normalized cash-tax approximation. Remaining contingencies, tax claims and minority fair values are not fully measured.

Opening total cash **50.088** includes restricted balances; **48.7** is rounded unrestricted cash. Restricted residual **1.388** stays in grouped assets and is not added as freely distributable cash. All unrestricted cash is added to value with the operating-cash floor funded in the forecast; this convention is optimistic if the opening cash itself is permanently indispensable. As a check, excluding all opening unrestricted cash reduces value by about $0.83/share.

Shares: year-end issued common **58.371822m** plus historical FY2025 treasury-method incremental RSUs **0.171866m** and PSUs **0.097041m** = **58.640729m** diluted proxy. This is not the annual diluted weighted-average **60.568052m** and not a measured end-date fully diluted count. No future share-count reduction for fixed buyback dollars; prudently avoid assuming a repurchase price. 2026 known distributions use later information and affect statement financing only. Review option/award dilution and buyback mechanics before making an actionable price target.

## Cases, controls and interpretation

Named downside: **Launch reversal, tariff squeeze and ERP overrun**. Clubs -2%, balls +1%, other 0% in 2027-2030; gross margin 44.5%; ending inventory 185 days; future capex 4% sales; ERP 1.5x. Base: 6%/4.5%/2.5%, margin47.7%, days170 in2026 then166, capex3.5%, ERP1x. Upside:9%/6%/4%, margin49.5%, days160, capex3.5%, ERP1x. 2026 revenue and physical capex guidance remain fixed across cases; all costs, inventory and financing recompute.

Workbench stress bounds: clubs -2%-12% (launch-cycle contraction to above historical average); balls0%-9% (stable demand through strong pricing/mix); margin44%-50% (tariff stress to recovery versus 2023-25 roughly47%-48%); inventory155-190 days (roughly166-178 historical, plus stress); physical capex2.5%-4.5% after2026 (versus2025 2.9% and2026 guidance3.6%); ERP0.5x-2x (execution risk). These are defended analyst stress choices, not historical extrema or probabilities. Other-product growth is locked to the case; terminal inputs have bounded numeric controls and an explicit incoherent-input failure link.

Sensitivity grids hold explicit forecasts fixed. Operating one-way tests change one driver and propagate statements/financing. Driver-ranking comparisons use each stated range; widen or shrink a range and its ranking can change. Reverse DCF changes uniform2027-30 category growth while holding 2026 revenue, margins, funding rules, WACC, g, ROIC, bridge and shares fixed. Capex dollars and inventory scale endogenously. It solves one conditional expectation, not a unique market belief.

A causal case span, a WACC/g sensitivity span and the CROX reference calculations are different objects; none is a statistical probability interval. Do not average the saved FCFE, old condensed FCFF, new integrated FCFF or single-company sales multiples. Their dates, definitions and economic assumptions differ.

## Contamination catalog

| Item | Risk | Treatment / unresolved issue |
|---|---|---|
| 2023 distribution-cost reclassification | Incomparable GP/SG&A ratios | Use recast2023; EBIT unchanged |
| FY2025 VBR expense13.687 / liability9.855 | Normalize profit but omit future cash | Remove charge from future ratio; deduct liability once in bridge |
| FY2025 deconsolidation gain20.9 | Inflate recurring earnings | Below EBIT; excluded from operating forecast |
| FY2026 interim tariff refund44.5 | Annualize nonrecurring GP | No separate recurring refund in normalized margin |
| Accelerated2026 club launch | Extrapolate Q2 | Full-year guidance2026; causal later growth cases |
| Physical capex versus ERP | Omit or double investment | Separate asset/cash/amortization schedules |
| Basic, annual diluted and date-specific shares | Inconsistent equity denominator | Explicit fixed diluted proxy; limitation stated |
| September prices with December discount base | False current valuation | Opening-date close; later quote saved only as history |
| Book debt versus principal | Understate creditor claims | Reconcile issuance costs and current leases |
| Capital returns / later guidance | Hindsight | Explicit2026-08-06 cutoff; opening classroom valuation |
