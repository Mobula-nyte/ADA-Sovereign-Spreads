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

The source panel contains **3,120 country-month records**. Government yields are monthly closing bid yields (the original export labels the field `BID_YIELD` and observation type `Close`); the target variables and persistence forecasts are expressed in percentage points. Quarterly fundamentals are repeated across their three calendar months and lagged to approximate information availability. Historical statistical revisions may remain in the downloaded series.

| Input | Provider and reference | Original frequency / units |
|---|---|---|
| 10-year government bond yields | LSEG Datastream, accessed through CEDIF at UNIL; see [series identifiers](data/preparation/README.md#1-sovereign-bond-yields) | Monthly closing bid yields, percent |
| Real GDP growth | Eurostat `namq_10_gdp` | Quarterly, quarter-on-quarter real growth, seasonally/calendar adjusted, percent |
| General government debt | Eurostat `gov_10q_ggdebt` | Quarterly, percent of GDP |
| Current-account balance | Eurostat `bop_gdp6_q` | Quarterly, percent of GDP, unadjusted |
| Government interest expenditure | Eurostat `gov_10q_ggnfa` | Quarterly, percent of GDP, unadjusted |
| Fiscal balance / net lending or borrowing | Eurostat `gov_10q_ggnfa` | Quarterly, percent of GDP, unadjusted |
| HICP (all items) | Eurostat `prc_hicp_minr` | Monthly rate of change, percent |
| Unemployment (total) | Eurostat `une_rt_m` | Monthly, percent of labour force, seasonally adjusted |
| Composite Indicator of Systemic Stress (CISS) | ECB Data Portal `CISS.D.U2.Z0Z.4F.EC.SS_CIN.IDX` | Daily index; arithmetic monthly mean of available observations |
| VIX | **FRED `VIXCLS`** (Cboe Volatility Index) | Daily closing index; arithmetic monthly mean of available observations |


See [data preparation and provenance](data/preparation/README.md) for all ten Datastream identifiers, original extraction metadata, Power Query merge instructions, Excel spread construction, and CISS/VIX aggregation. Redistribution permission remains unconfirmed, especially for Datastream-derived data and Cboe VIX data accessed through FRED.

## Repository structure

```text
ADA-Sovereign-Spreads/
├── README.md
├── requirements.txt          
├── data/
│   ├── raw/                  # Eurostat exports and assembled monthly inputs
│   ├── preparation/          # Source register and reconstruction instructions
│   │   ├── README.md
│   │   └── monthly_panel.pq
│   └── processed/
│       ├── sovereign_spreads_clean.csv
│       ├── sovereign_spreads_extended.csv
│       ├── sovereign_spreads_lagged.csv
│       ├── sovereign_spreads_model.csv
│       ├── forecast_predictions_2022_2025.csv
│       ├── forecast_predictions_hicp_lag1m.csv
│       ├── forecast_predictions_hicp1m_unemployment2m.csv
│       └── forecast_predictions_pandemic_diagnostic.csv
├── notebooks/
│   ├── 01_data_acquisition.ipynb
│   ├── 02_data_cleaning.ipynb  # Legacy annual experiment
│   ├── 02_monthly_data_cleaning.ipynb
│   ├── helpers.py
│   ├── 03_1_exploration_real_data.ipynb
│   ├── 03_exploration_testing_smalldata.ipynb
│   ├── 04_1_modelling_real_data.ipynb
│   ├── 04_2_modelling_hicp_lag1m.ipynb
│   ├── 04_3_modelling_hicp1m_unemployment2m.ipynb
│   ├── 04_modelling_testing_smalldata.ipynb
│   ├── 05_results.ipynb
│   └── 06_pandemic_counterfactual.ipynb
├── figures/                  # Generated figures
└── tables/                   # Generated CSV and LaTeX tables
```

The two `*_testing_smalldata.ipynb` notebooks document early development checks and are **not** the principal empirical results. Notebook `04_1` is the original specification; `04_2` and `04_3` are post-hoc lag robustness exercises. Notebook `05_results` creates forecast visualisations, while `06_pandemic_counterfactual` studies sensitivity to pandemic-era inputs.

## Reproducing the analysis

Use Python 3 and a Jupyter environment. From the repository root, install dependencies:

```bash
pip install -r requirements.txt
jupyter lab
```

Open each notebook in a fresh Python kernel and run all cells, in this order:

1. `notebooks/01_data_acquisition.ipynb` — verify the committed inputs.
2. `notebooks/02_monthly_data_cleaning.ipynb` — merge the existing country-month master panel with monthly CISS and VIX; create the original publication-lag features and write the extended and lagged datasets.
3. `notebooks/03_1_exploration_real_data.ipynb` — descriptive exploration (does not overwrite the modelling inputs).
4. `notebooks/04_1_modelling_real_data.ipynb` — estimate the principal models and export `data/processed/forecast_predictions_2022_2025.csv`.
5. `notebooks/05_results.ipynb` — regenerate the paper tables and figures, including the four-panel forecast plot, using the principal predictions.
6. Optional detailed diagnostics: `04_2_modelling_hicp_lag1m.ipynb`, `04_3_modelling_hicp1m_unemployment2m.ipynb`, and `06_pandemic_counterfactual.ipynb` in the notebooks directory. Each writes its own predictions file rather than replacing the principal predictions.

The older annual experiment is separate: run `02_data_cleaning.ipynb`, `03_exploration_testing_smalldata.ipynb`, and `04_modelling_testing_smalldata.ipynb` only if reproducing that preliminary experiment.

The starting monthly master CSV, `data/raw/sovereign_spread_quarterly.csv`, was assembled in Excel using Power Query, with German-relative spreads calculated in Excel. See [reconstruction instructions](data/preparation/README.md) and the [recovered monthly merging query](data/preparation/monthly_panel.pq). The seven upstream Power Query scripts and exact extraction filters have not all been recovered, and the reconstruction from original exports has not been rerun. The CISS and VIX files are already monthly; their daily-to-monthly aggregation is documented but is not automated in the notebooks. Redistribution permissions remain unconfirmed; existing files are not proof of permission.

**Approximate full running time:** 6 minutes 28 seconds (388.344 s wall-clock time), measured by the author on 8 December 2026 for the eight notebooks listed above, executed sequentially using Jupyter nbconvert with the explicitly registered `ada` Python kernel. CPU user time: 6m6.470s; system time: 5.970s. Dependency installation and initial data acquisition from external providers are excluded.

**Benchmark environment:** GitHub Codespaces, 2 logical CPUs (Intel Xeon Platinum 8370C @ 2.80 GHz), 7.8 GiB total RAM, Python 3.14.2. No GPU or specialised accelerator is required. These are the benchmark machine specifications, not measured minimum hardware requirements. Runtime will vary with hardware, package versions and system load. Fresh-clone execution on a separate course workspace has not been independently verified.

## Research limitations and attribution

The exercise uses approximate publication lags and historically revised macroeconomic series rather than complete real-time vintages. The one- and twelve-month tests span a particular macro-financial regime; aggregate plots can mask country-specific errors. Exploratory ablations, alternative lags and counterfactual input replacements are **post-hoc diagnostics**, not independent test confirmations or causal estimates.

ChatGPT was used to support code development/debugging, methodological discussion, analysis interpretation, and drafting/editing documentation.

ChatGPT also assisted with the December 2026 reproducibility refactor: shared functions, explicit hyperparameter-grid passing, portable paths, separate monthly preparation, distinct diagnostic outputs, the unemployment partial-dependence correction, and four-panel figure generation. Existing model specifications and committed data/results were retained. The author subsequently ran the eight principal and diagnostic notebooks in Codespaces and reported that the principal results matched. A subsequent timed command-line execution of the eight notebooks was reported by the author (see benchmark above); a separate fresh-clone execution has not been verified. ChatGPT also assisted in documenting the data sources, recovered Power Query workflow and Excel spread calculation; the original merging code was supplied by the author.
