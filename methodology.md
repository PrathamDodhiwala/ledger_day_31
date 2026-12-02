# LEDGER | Financial methodology

All monetary amounts are INR lakh. FY2024 means year ended 31 March 2024; FY2023 opening is 31 March 2023. Synthetic fictional manufacturer; standalone, annual accrual basis. Expenses, capex and dividends are positive inputs; cash flow outflows are negative.

## Three-statement sequence
1. Gross profit = revenue − COGS; EBITDA = gross profit − cash operating expenses; EBIT = EBITDA − depreciation; PBT = EBIT − interest; PAT = PBT − tax. FY2026: 2400−1630=770; 770−480=290; 290−80=210; 210−60=150; 150−37.5=112.5.
2. Net PPE = opening net PPE + capex − depreciation. Equity = share capital + retained earnings; retained earnings = opening retained earnings + PAT − dividends; capital = opening capital + equity issuance. Debt = short + long debt. Current assets = cash + AR + inventory; current liabilities = AP + short debt. Assets = current assets + PPE; liabilities = CL + long debt.
3. Direct cash receipts = revenue + opening AR − closing AR; supplier payments = COGS + closing inventory − opening inventory − closing AP + opening AP. Closing cash = opening cash + receipts − supplier payments − cash opex − tax − capex + financing cash flow.
4. Indirect CFO = PAT + depreciation + opening AR − closing AR + opening inventory − closing inventory + closing AP − opening AP + interest. CFI = −capex. CFF = closing debt − opening debt + equity issuance − dividends − interest. Net cash change = CFO + CFI + CFF; closing cash = opening cash + change. FCF = CFO − capex (before financing interest; not FCFF valuation metric).
5. FY2026 CFO = 112.5+80−100−120+40+60=72.5; CFI=−200; CFF=130−35−60=35; closing cash=126.5+72.5−200+35=34. Balance sheet: 34+380+460+870=1744; 250+180+470+400+444=1744.

## Ratio catalogue
Avg = arithmetic mean of opening and closing annual balances; purchases = COGS + closing inventory − opening inventory. All sales and purchases treated as credit for turnover proxies. Debt includes interest-bearing short and long debt, excludes AP. CA/CL = current assets/liabilities; AR/AP = trade receivables/payables. A nonpositive denominator returns N/M (JSON null with reason); negative numerator is permitted. First year revenue growth unavailable. Use 365 days convention, not actual days. Do not round intermediate values.

| Metric | Formula | FY2026 calculation result | Unit | Interpretation |
|---|---|---:|---|---|
| Gross margin | GP / revenue | 32.08 | % | Production profitability |
| EBITDA margin | EBITDA / revenue | 12.08 | % | Operating earnings before D&A |
| EBIT margin | EBIT / revenue | 8.75 | % | Operating profitability |
| Net margin | PAT / revenue | 4.69 | % | After-tax profitability |
| Current ratio | CA / CL | 2.03 | x | Current asset coverage |
| Quick ratio | (cash + AR) / CL | 0.96 | x | Liquid asset coverage |
| Cash ratio | cash / CL | 0.08 | x | Immediate cash coverage |
| Debt / equity | debt / equity | 0.77 | x | Financial leverage |
| Debt / assets | debt / assets | 0.37 | x | Debt share of assets |
| Interest coverage | EBIT / interest | 3.50 | x | Operating interest coverage |
| ROA | PAT / avg assets | 6.94 | % | Asset profitability |
| ROE | PAT / avg equity | 13.97 | % | Shareholder return |
| Asset turnover | revenue / avg assets | 1.48 | x | Revenue per asset |
| Inventory turnover | COGS / avg inventory | 4.08 | x | Inventory cycling |
| Receivable turnover | revenue / avg AR | 7.27 | x | Receivable cycling |
| Payable turnover | purchases / avg AP | 7.61 | x | Supplier cycling |
| DSO days | 365 * avg AR / revenue | 50.19 | days | Collection days |
| DIO days | 365 * avg inventory / COGS | 89.57 | days | Inventory holding days |
| DPO days | 365 * avg AP / purchases | 47.97 | days | Supplier payment days |
| Cash conversion cycle | DSO + DIO - DPO | 91.79 | days | Working capital funding duration |
| CFO / PAT | CFO / PAT | 0.64 | x | Cash conversion of profit |
| CFO margin | CFO / revenue | 3.02 | % | Operating cash per sales |
| FCF margin | FCF / revenue | -5.31 | % | Cash after capex per sales |
| Revenue growth | revenue / prior revenue - 1 | 14.29 | % | Sales expansion |
| DuPont ROE | net margin * asset turnover * avg assets / avg equity | 13.97 | % | Drivers of shareholder return |
| ROCE | EBIT / avg (assets - CL) | 16.93 | % | Operating return on capital employed |
| Net debt / EBITDA | (debt - cash) / EBITDA | 2.12 | x | Net leverage proxy |

Excel formulas are visible in Ratios!B2:D28; mapping is row order above. For example FY2026 current ratio = 874/430 = 2.03256; ROE = 112.5 / ((766.5+844)/2) = 13.9708%; DSO = 365*(280+380)/2/2400 = 50.1875 days. Horizontal growth = current/prior−1; vertical income statement denominator is revenue and balance sheet denominator assets. Analysis sheet contains selected common-size and growth measures.

## Alternatives and constraints
Use averages rather than closing balances for flow/stock ratios; monthly averages are preferable for seasonal businesses if available. DPO uses purchases, not COGS; use COGS only as explicitly labelled fallback. ROCE uses assets less current liabilities (including short debt); alternative equity plus interest-bearing debt yields a different denominator. Direct CFO is an independent cash bridge, indirect CFO is the reporting prototype. No universal risk cutoffs: compare trend, sector and company history. No peer benchmark data included.
