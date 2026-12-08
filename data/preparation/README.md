# Data provenance and reconstruction

This document records the preparation of the principal monthly dataset (January 2000–December 2025, ten countries, 3,120 country-month records). The existing analysis starts from the assembled CSV in `data/raw/`; the instructions below describe the earlier Excel/Power Query stage. They do not replace the original dataset or change the modelling methodology.

## 1. Sovereign bond yields

Source: LSEG Datastream, accessed through CEDIF at the University of Lausanne, as identified by the author. The original workbook `EU10 10Y.xlsx` (not added to this repository) contains a sheet named `Table Data`, a Date column, and ten series columns with field `BID_YIELD`. Its second row labels each series `Close`. The workbook contains 312 monthly dates. These are monthly closing bid yields in percent, not arithmetic monthly averages; the exact vendor sampling settings beyond the export labels have not been recovered. Use the same field, monthly frequency, and January 2000–December 2025 sample with authorised access. Retain original dates until the Power Query normalisation step.

| Country | Code | Series |
|---|---|---|
| Germany | DE | DE10YT=RR |
| France | FR | FR10YT=RR |
| Belgium | BE | BE10YT=RR |
| Italy | IT | IT10YT=RR |
| Spain | ES | ES10YT=RR |
| Portugal | PT | PT10YT=RR |
| Netherlands | NL | NL10YT=RR |
| Austria | AT | AT10YT=RR |
| Ireland | IE | IE10YT=RR |
| Greece | GR | GR10YT=RR |

## 2. Eurostat fundamentals

The following mapping uses the existing project source register, raw file names and recovered merging query. The detailed original Eurostat extraction filters (including exact series dimensions where not specified), upstream M transformations and any manual corrections have not all been recovered. Obtain the corresponding exports from the [Eurostat Data Browser](https://ec.europa.eu/eurostat/databrowser/) or use the existing exports where permitted.

| Original file in data/raw/ | Dataset reference | Required Power Query name | Key | Output value |
|---|---|---|---|---|
| Real GDP growth.xlsx | namq_10_gdp | GDP_Growth | Country, Quarter | GDP_Growth |
| Gov Debt Ratio.xlsx | gov_10q_ggdebt | Debt_GDP | Country, Quarter | Debt_GDP |
| Current Account.xlsx | bop_gdp6_q | Current_Account | Country, Quarter | Current_Account |
| Interest Expenditure.xlsx | gov_10q_ggnfa | Interest_ex | Country, Quarter | Interest_ex |
| Surplus or defcit over GDP.xlsx | gov_10q_ggnfa | Fiscal_balance | Country, Quarter | Deficit_Surplus |
| HCPI monthly.xlsx | prc_hicp_minr | HCPI | Country, Date | HCPI_rate |
| Unemployment 2000-2008.xlsx; Unemployment 2009-2026.xlsx | une_rt_m | Unemployment | Country, Date | Unemployment_rate |

GDP growth is quarterly real quarter-on-quarter growth; debt, current account, interest expenditure and fiscal balance are quarterly percentages of GDP. HICP is the monthly rate of change and unemployment the monthly percentage of the labour force, as described in the project source register. Preserve the original units, adjustments, country coverage, missing values and extraction vintage. The original unemployment exports span two time ranges; combine the applicable months without duplicates. For each upstream query, reshape the selected source to long format with two-letter country codes (Greece GR; Germany DE), a numeric value, and either a text quarter such as `2000-Q1` or a date representing the first calendar day of the month. Ensure one row per country and time key. Do not interpolate missing values unless documented as part of the original preparation.

## 3. Excel and Power Query

The recovered [monthly_panel.pq](monthly_panel.pq) is the author's supplied monthly merging script with date normalisation before the final monthly joins. A second, earlier-looking version without date normalisation was also supplied but is not used here. The script is preserved as provided, including the initial HICP join that is subsequently removed and repeated using normalised dates. It depends on the seven upstream queries listed above and the Excel named table `MonthlyYields`. It is not a standalone executable or a verified exact reconstruction of the final CSV.

1. In Excel, create the named table `MonthlyYields` from the authorised Datastream export, keeping the exact column names and the `Close` metadata row after the headers.
2. Create the seven upstream queries with the schemas above. In the Power Query Advanced Editor, paste `monthly_panel.pq` into a new query.
3. The query removes the metadata row, unpivots yield columns, extracts country codes, converts yields to numeric values, and creates a quarter key from each date.
4. It left-joins GDP growth, government debt, current account, interest expenditure and fiscal balance by country and quarter. Each quarterly observation is thus associated with each of its three months.
5. It normalises dates to the first day of the month and left-joins monthly HICP and unemployment by country and date. All joins should retain the original yield panel; check that no duplicated keys multiply rows.
6. Load the resulting table into Excel. The author calculated sovereign spreads directly in Excel, outside Power Query: each country's yield minus the German yield for the same month, in percentage points. Germany's spread is zero. The original formula was not recovered. For example, if the loaded table is named `Panel`, an equivalent formula for a complete and unique panel is `=[@[10Y Yields]]-SUMIFS(Panel[10Y Yields],Panel[Country],"DE",Panel[Date],[@Date])`. Verify exactly one nonmissing German yield per date before using this formula.
7. Export a comma-separated file named `sovereign_spread_quarterly.csv` into `data/raw/`, matching the original column order and types. The existing CSV stores dates as Excel serial numbers (days from 1899-12-30); to reproduce the current Python input format, export dates in that numeric form (not formatted date strings).

Expected columns: `Date, Quarter, Country, 10Y Yields, GDP_Growth, Debt_GDP, Current_Account, Interest_ex, Deficit_Surplus, HCPI_rate, Unemployment_rate, 10Y_Spread`. Check 312 months per country, 3,120 rows, unique country-month keys, quarterly constancy of the quarterly fundamentals, and zero German spreads. Compare reconstructed values against the existing authorised snapshot before replacing anything. No reconstruction or replacement was performed for this documentation update.

## 4. Financial stress indicators

### CISS

- Source: ECB Data Portal, NEW CISS – Composite Indicator of Systemic Stress, euro area.
- Daily series: [CISS.D.U2.Z0Z.4F.EC.SS_CIN.IDX](https://data.ecb.europa.eu/data/datasets/CISS/CISS.D.U2.Z0Z.4F.EC.SS_CIN.IDX).
- Original workbook: `CISS.xlsx`, export worksheet dated 16 November 2026.
- Calculate the arithmetic mean of available numeric daily observations in each calendar month; do not treat missing observations as zero. Use the first calendar day as month key. The workbook's monthly sheet contains 323 months starting January 2000; the model uses January 2000–December 2025.
- Export `data/raw/CISS.csv` with columns `Month,CISS_Monthly` and dates formatted DD/MM/YYYY.

### VIX

- Original provider: Cboe; downloaded via Federal Reserve Economic Data (FRED).
- Daily closing index, not seasonally adjusted: [VIXCLS](https://fred.stlouisfed.org/series/VIXCLS).
- Original workbook: `VIXCLS.xlsx`, created 16 November 2026.
- Calculate the arithmetic mean of available numeric daily closing values for each month, omitting missing values. Use the first calendar day as month key. The workbook's monthly sheet contains 323 months starting January 2000; the model uses January 2000–December 2025.
- Export `data/raw/VIXCLS.csv` with columns `Month,VIX_monthly` and dates formatted DD/MM/YYYY.

The daily workbooks have not been added to the repository. These monthly aggregation instructions describe the original preparation; daily-to-monthly aggregation is not currently automated in the notebook pipeline.

## 5. Python stages

From the repository root, install `requirements.txt` and run `notebooks/01_data_acquisition.ipynb`, then `notebooks/02_monthly_data_cleaning.ipynb`. The latter joins CISS and VIX by calendar month, writes the extended panel, and constructs the original lagged variables. Continue with the main notebook order in the [repository README](../../README.md).

## 6. Redistribution and remaining limitations

Datastream access is subscription-based; CEDIF is the access point, not necessarily the rights holder. Permission to redistribute raw yields, spreads, merged/processed panels and derived forecasts publicly has not been confirmed. The FRED workbook explicitly warns that the data may be copyrighted; consult the [FRED terms](https://fred.stlouisfed.org/legal#fred-terms-faq) and applicable Cboe conditions. Check ECB and Eurostat reuse terms as well. No claim of permission is made here. Obtain confirmation before continuing public distribution; if permission is denied, consult the course instructor about an authorised alternative and removal of restricted content, including history where necessary. The existence of files in this repository is not proof of a licence.

The existing monthly master CSV is the starting input for the tested Python pipeline. Exact upstream Eurostat Power Query scripts, original extraction settings, the original Excel spread formula and a fresh end-to-end reconstruction from the primary exports remain unverified. The monthly merging script was supplied by the author, and ChatGPT assisted in documenting the provenance and providing the illustrative equivalent Excel formula. Neither the datasets nor the economic analysis were changed.
