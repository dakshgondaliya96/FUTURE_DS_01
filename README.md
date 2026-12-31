# FUTURE_DS_01: Superstore Sales Analysis
<br>
## Contents
- data/superstore_cleaned.csv: cleaned data
- dashboard/Superstore_Dashboard.xlsx: Excel dashboard with formulas and charts
- report/Superstore_Report.pdf: insights and recommendations
- scripts/clean.py: cleaning steps
<br>
## Cleaning
Parsed dates, trimmed text, stored postal codes as 5-digit text, added Year and Month columns, and removed 1 row that repeated another apart from Row ID (assumed to be a duplicate). 9,993 rows remain.
<br>
## Key findings
- Sales $2,296,919, profit $286,409, margin 12.5%
- Technology leads; Furniture margin is only 2.5%
- Discounts above 20% lost $135,364
<br>
## Tools
Python (pandas, matplotlib, reportlab, openpyxl) and Excel
