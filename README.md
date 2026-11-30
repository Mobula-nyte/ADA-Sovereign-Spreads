# Forecasting European Sovereign Bond Yields and Spreads

**Advanced Data Analytics · MSc Economics · HEC Lausanne (University of Lausanne) · Autumn 2026**  
**Author:** Lorenzo Conti

## Research question

Can lagged macroeconomic fundamentals and financial stress indicators improve forecasts of European 10-year government bond yields and sovereign spreads relative to Germany, compared with a simple persistence benchmark? What do the results imply for France?

The project studies **ten European countries** (Austria, Belgium, France, Germany, Greece, Ireland, Italy, the Netherlands, Portugal and Spain) using a monthly panel from **January 2000 to December 2025**. Germany is the benchmark for sovereign spreads, so the spread models cover nine countries.

## Methods and main finding

Forecasts are produced at **one-month and twelve-month horizons**. Three approaches are compared on chronologically separated observations: persistence (the current yield or spread as the forecast), pooled ordinary least squares (OLS), and scikit-learn's standard Gradient Boosting regressor. Hyperparameters are chosen using validation data; the principal test period is **2022–2025**. Accuracy is assessed using MAE and RMSE.

| Target / horizon | Persistence MAE | OLS MAE | Gradient Boosting MAE |
|---|---:|---:|---:|
| 10-year yields, 1 month | **0.2274** | 0.2346 | 0.2544 |
| Sovereign spreads, 1 month | **0.0620** | 0.0847 | 0.0691 |
| 10-year yields, 12 months | **0.9379** | 1.0907 | 1.1649 |
| Sovereign spreads, 12 months | **0.2564** | 0.7789 | 0.5846 |

**Main finding:** Persistence outperforms the two fitted models in all four principal test comparisons. The additional lag-robustness and pandemic-input counterfactual analyses are exploratory, not replacements for these original test results. In particular, substituting Q2 2019 values for selected pandemic-era macroeconomic inputs changes the twelve-month spread forecasts sharply; this demonstrates model sensitivity, **not a causal effect or a realistic alternative history**.

## Data and provenance

The source panel contains **3,120 country-month records**. Government yields are monthly averages; the target variables and persistence forecasts are expressed in percentage points. Quarterly fundamentals are repeated across their three calendar months and lagged to approximate information availability. Historical statistical revisions may remain in the downloaded series.

| Input | Provider and reference | Original frequency / units |
|---|---|---|
| 10-year government bond yields | **CEDIF**, university financial data station | Monthly averages, percent |
| Real GDP growth | Eurostat `namq_10_gdp` | Quarterly, quarter-on-quarter real growth, seasonally/calendar adjusted, percent |
| General government debt | Eurostat `gov_10q_ggdebt` | Quarterly, percent of GDP |
| Current-account balance | Eurostat `bop_gdp6_q` | Quarterly, percent of GDP, unadjusted |
| Government interest expenditure | Eurostat `gov_10q_ggnfa` | Quarterly, percent of GDP, unadjusted |
| Fiscal balance / net lending or borrowing | Eurostat `gov_10q_ggnfa` | Quarterly, percent of GDP, unadjusted |
| HICP (all items) | Eurostat `prc_hicp_minr` | Monthly rate of change, percent |
| Unemployment (total) | Eurostat `une_rt_m` | Monthly, percent of labour force, seasonally adjusted |
| Composite Indicator of Systemic Stress (CISS) | **ECB Data Portal** | Original ECB series identifier not recorded; monthly values used in modelling |
| VIX | **FRED `VIXCLS`** (Cboe Volatility Index) | Daily index; monthly values used in modelling |

**Data licence/access:** Some CEDIF-sourced market data may be licensed. Before keeping market-derived CSVs in this **public** repository, verify that redistribution is permitted. If it is not, remove the restricted raw and derived observations and provide an authorised retrieval procedure, necessary access instructions and licence statement instead (course requirement 4.15). Eurostat, ECB and FRED attribution does not by itself establish the redistribution rights for every underlying series.

## Repository structure

```text
ADA-Sovereign-Spreads/
├── README.md
├── requirements.txt          # Add before submission
├── data/
│   ├── raw/                  # Original Eurostat, ECB, FRED and market exports
│   └── processed/
│       ├── sovereign_spreads_clean.csv
│       ├── sovereign_spreads_extended.csv
│       ├── sovereign_spreads_lagged.csv
│       ├── sovereign_spreads_model.csv
│       └── forecast_predictions_2022_2025.csv
├── notebooks/
│   ├── 01_data_acquisition.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_1_exploration_real_data.ipynb
│   ├── 03_exploration_testing_smalldata.ipynb
│   ├── 04_1_modelling_real_data.ipynb
│   ├── 04_2_modelling_hicp_lag1m.ipynb
│   ├── 04_3_modelling_hicp1m_unemployment2m.ipynb
│   ├── 04_modelling_testing_smalldata.ipynb
│   ├── 05_results.ipynb
│   └── 06_pandemic_counterfactual.ipynb
└── figures/
    ├── yield_forecast_1m.pdf
    ├── yield_forecast_12m.pdf
    ├── spread_forecast_1m.pdf
    └── spread_forecast_12m.pdf
```

The two `*_testing_smalldata.ipynb` notebooks document early development checks and are **not** the principal empirical results. Notebook `04_1` is the original specification; `04_2` and `04_3` are post-hoc lag robustness exercises. Notebook `05_results` creates forecast visualisations, while `06_pandemic_counterfactual` studies sensitivity to pandemic-era inputs.

The final repository must also contain the **SIAM-formatted research paper PDF** and a **roughly 15-minute recorded presentation (or a working link)**. These are separate course deliverables and are not shown in the repository listing above.

## Reproducing the analysis

**Environment:** Python 3, Jupyter, pandas, NumPy, scikit-learn, Matplotlib and the Excel-reading packages required by the acquisition/cleaning notebooks. Use the committed `requirements.txt` to install exact dependencies once that file has been added.

**Suggested execution order, from the repository root:**

1. Obtain the required `data/raw/` sources with the permissions described above, or use authorised existing data files.
2. Run `notebooks/01_data_acquisition.ipynb` and `notebooks/02_data_cleaning.ipynb` to prepare the modelling inputs. Confirm their documented input/output paths.
3. Run `notebooks/03_1_exploration_real_data.ipynb` for descriptive analyses.
4. Run `notebooks/04_1_modelling_real_data.ipynb` for the **principal** models, tables and test metrics.
5. Run `notebooks/05_results.ipynb` to regenerate the forecast visualisations; it may read `data/processed/forecast_predictions_2022_2025.csv` exported by the modelling notebook.
6. Run `notebooks/04_2_modelling_hicp_lag1m.ipynb`, `notebooks/04_3_modelling_hicp1m_unemployment2m.ipynb` and `notebooks/06_pandemic_counterfactual.ipynb` for secondary diagnostics.

**Reproducibility checks still required:** Each notebook must run **top to bottom from a fresh kernel**, using only declared input files and reusable imported modules where code is shared. Confirm that **every figure and table appearing in the paper is regenerated by repository code**, including the descriptive statistics, ablation results, country-level errors, partial dependence and counterfactual. Check that notebooks do not rely on variables left by another notebook's kernel. A clean-clone test has not yet been established.

**Approximate full running time:** **To be measured and entered before submission** on the actual course workspace.  
**Additional computing resources:** None known to be essential; verify this during the clean reproduction test.

## Research limitations and attribution

The exercise uses approximate publication lags and historically revised macroeconomic series rather than complete real-time vintages. The one- and twelve-month tests span a particular macro-financial regime; aggregate plots can mask country-specific errors. Exploratory ablations, alternative lags and counterfactual input replacements are **post-hoc diagnostics**, not independent test confirmations or causal estimates.

ChatGPT was used to support code development/debugging, methodological discussion, analysis interpretation, and drafting/editing documentation. The paper's appendix must state the use of generative AI tools and the provenance of reused code, as required by the course. The author is responsible for verifying and explaining every result and every line of submitted code.

## Course submission

This repository is the course submission only once it is **public**, contains the final SIAM PDF, reproducible code/data (or lawful retrieval instructions), dependency list, and a presentation recording/link. The GitHub account's **profile name must display the author's full registered name**. Submission is by **20 December 2026, 23:59 (Zurich time)**. An email with subject `ADA 2026 submission — Conti Lorenzo` must be sent to the teaching assistant containing the repository URL and the **full 40-character SHA of the submitted commit**. Do not rewrite or remove that commit before grading is complete.
