# ENSO Project — Global Climate & Food Security Analytics

A single consolidated document covering the project idea, value proposition, dashboard plan, repository structure, how to run the data collection, the current workflow and status, data sources (with their actual coverage), the FAOSTAT specification, technical notes, and team structure.

> **Revision note:** this version reflects the datasets already collected (ONI/Niño 3.4 events file, Niño indices, FAO Food Price Index, GPCP precipitation extract, FAOSTAT bulk files) and the decisions taken on countries, crops and method. All of them except the HDX events file (downloaded by hand from HDX) can be re-created automatically with `data/collect_data.py` (Section 4.2), which now writes **CSV files only** (no Excel).
>
> **Workflow (current):** Python collects the raw files as CSV → Jupyter notebooks explore them → `load_staging_Incremental.py` loads the CSVs as-is (text) into the `staging` schema of **SQL Server** (`ENSO_DB`) → **dbt** builds `bronze` → `silver` → `gold` in SQL → Power BI reads the gold layer (Sections 4.3–4.5). Cleaning, data types and all analysis are SQL; Python is used only to collect, explore and load.

---

## 1. Project Idea

**Project name:** ENSO — Global Climate & Food Security Analytics

**What it is:** A professional data analytics project studying the El Niño–Southern Oscillation (ENSO) phenomenon and its downstream effects on regional rainfall, crop yields and global food commodity prices, built as a set of interactive dashboards backed by real NOAA and FAO data.

**ENSO = El Niño–Southern Oscillation**, a natural climate cycle driven by:
- Sea surface temperature changes in the tropical Pacific
- Atmospheric pressure shifts (the "Southern Oscillation")
- Resulting changes in wind, rainfall, and temperature patterns worldwide

**Three phases:**
| Phase | Description |
|---|---|
| El Niño | Unusual warming of Pacific sea surface temperatures |
| La Niña | Unusual cooling of Pacific sea surface temperatures |
| Neutral | Neither phase is active |

**Classification rule (used everywhere in the project):**
- ONI ≥ +0.5 for 5 consecutive overlapping 3-month seasons → El Niño
- ONI ≤ −0.5 for 5 consecutive overlapping 3-month seasons → La Niña
- Otherwise → Neutral
- Intensity (peak ONI of the event): Weak 0.5–0.9 · Moderate 1.0–1.4 · Strong 1.5–1.9 · Very strong ≥ 2.0

**Core research question:**
> How does ENSO influence regional rainfall, crop yields and global food prices, and which countries and crops are most exposed?

**Flow of the project:**
```
ENSO Event → Rainfall Anomaly → Crop Yield Anomaly → Food Price Response → Insights
```

---

## 2. Value Proposition

- **Real-world relevance**: ENSO affects agriculture, fisheries, energy markets, and global food commodity prices — this isn't an abstract academic exercise.
- **Free, credible data**: Everything comes from official sources (NOAA, FAO), not scraped or unverified data.
- **Broad skill demonstration**: time series analysis, data cleaning (wide-to-long reshaping, NetCDF handling), statistical analysis (correlation, lag analysis, anomaly detection, detrending), and dashboard/BI design.
- **Strong narrative**: "when ENSO shifts, here's what happens to rainfall, then yields, then prices, in these specific countries."
- **A live case study**: the data currently shows a strong El Niño developing in 2026 (ONI = +1.8 for JJA 2026; Niño 3.4 anomaly +2.52 °C and Niño 1+2 anomaly +4.08 °C in Aug 2026). The Trend & Early Warning and Food Security Impact pages are therefore not purely historical — it tracks an event in progress.
- **Honest statistics**: the project reports weak or mixed relationships as such (see Section 7), instead of forcing a causal story.

---

## 3. Dashboards (Power BI report, 5 pages)

The dashboards are one Power BI file, `dashboards/ENSO_Dashboards.pbix`. It connects in **Import** mode to the `gold` schema of `ENSO_DB` on SQL Server (`localhost\SQLEXPRESS`) and never reads raw files. The model loads the 24 gold tables (12 dimensions + 12 facts), a `Measures` table with 32 DAX measures, and a custom theme in the ENSO colours. Every page is 1280 × 720 with slicers on top, four KPI cards under them, and charts below.

The earlier plan had four dashboards. The built report keeps the same content but arranges it in five pages: Regional Climate Impact and Regional Deep Dive share one page, the risk map got its own page, and Trend & Food-Security Insights is split in two (Trend & Early Warning, Food Security Impact).

### Page 1 — ENSO Overview
General view of the phenomenon over time.
- Slicers: ENSO Phase, Intensity Threshold, Observation Year
- KPI cards: Total Historical Events, Avg Event Duration, Niño SST Anomaly (°C), Production Volatility
- Monthly SST anomaly timeline (1982–2026)
- Events by ENSO phase (donut) and average duration by phase (bar)

**Data used:** ONI events + Niño indices (+ FAOSTAT for the volatility card)

---

### Page 2 — Regional Climate & Deep Dive
ENSO's effect on **rainfall**, with a country selector.
- Slicers: Country Focus, ENSO Phase
- KPI cards: Observed Rainfall, Normal Baseline, Peak Drought Deficit, Rainfall Sensitivity (r)
- Historical precipitation anomaly trend (2000–2026)
- Precipitation anomaly, El Niño vs La Niña, by country (mm/day)
- Standardized rainfall z-score, El Niño vs La Niña, by country

**Data used:** ONI + GPCP

---

### Page 3 — Regional Climate (Map)
Which countries carry the most climate and food risk.
- Slicers: Country Focus, Crop Commodity
- Ranked table: Composite Food Security Risk Score, production-weighted yield volatility, mean yield anomaly in El Niño and La Niña
- Filled world map coloured by the risk score, with the same numbers in the tooltip

**Data used:** GPCP (rain sensitivity) + FAOSTAT QCL (yield sensitivity)

---

### Page 4 — Trend & Early Warning
Reading the near future. No machine learning: trend and history only. It is a **trend view, not a forecast**.
- Slicers: Niño Region, Intensity Threshold, Crop Commodity
- KPI cards: Niño SST Anomaly, Rainfall Sensitivity, Production Volatility, Historical Analogs (event count)
- Multi-region SST anomaly timeline
- Mean crop yield anomaly by crop, in El Niño years and in La Niña years

**Data used:** Niño indices + ONI events + GPCP + FAOSTAT QCL

---

### Page 5 — Food Security Impact
Food prices and yields.
- Slicers: Food Price Index, ENSO Phase, Country Focus, Crop Commodity
- KPI cards: Food Security Risk, Food Price Index (nominal), Food Inflation YoY (%), Peak Real Food Index
- FAO Food Price Index YoY inflation trend (1990–2026)
- Food inflation YoY by price category, El Niño vs La Niña
- Crop yield anomaly by crop, El Niño vs La Niña

**Data used:** FAO Food Price Index + FAOSTAT QCL + ONI

> FAO price indices are **global**, not per country. The country risk score therefore uses rainfall and yield, and price enters as a global layer.

---

## 4. Summary Table

| # | Page | Focus | Data Sources |
|---|---|---|---|
| 1 | ENSO Overview | Phenomenon classification | ONI + Niño indices |
| 2 | Regional Climate & Deep Dive | Rainfall by country | ONI + GPCP |
| 3 | Regional Climate (Map) | Country risk ranking | GPCP + FAOSTAT QCL |
| 4 | Trend & Early Warning | Current event and yield response | Niño indices + ONI + GPCP + FAOSTAT QCL |
| 5 | Food Security Impact | Food prices and yields | FFPI + FAOSTAT QCL + ONI |

**Architectural note:** ENSO phase and the Niño regions are the backbone across the pages, so every chart can be read against the same climate signal.

### 3.1 How the report is built

- **Source:** the 24 `gold` tables of `ENSO_DB`, loaded in Import mode from SQL Server.
- **Model:** a star schema. Dimensions: `dim_date`, `dim_year`, `dim_area`, `dim_item`, `dim_element`, `dim_flag`, `dim_enso_phase`, `dim_enso_event`, `dim_intensity`, `dim_nino_region`, `dim_food_index`, `dim_location`. Facts: `fact_enso_monthly`, `fact_enso_year`, `fact_nino_region_sst`, `fact_precipitation`, `fact_precip_anomaly`, `fact_crop_production`, `fact_yield_anomaly`, `fact_yield_sensitivity`, `fact_food_security_risk`, `fact_food_price_monthly`, `fact_food_price_annual`, `fact_food_price_yoy`.
- **Measures (DAX):** event counts and durations, SST and precipitation anomalies, El Niño / La Niña yield anomaly, production-weighted yield volatility, rain sensitivity, composite risk score and risk level, headline and sub-index FFPI (nominal, real, YoY), and colour helpers for phases and risk levels.
- **Interaction:** slicers on every page; each page's slicers filter its own charts.

### 4.1 Repository Structure

```
NHA-5-112/
├── README.md
├── requirements.txt                  # Python packages for data collection / notebooks
├── .gitignore
├── dashboards/                       # Power BI files
├── data/
│   ├── collect_data.py               # re-creates the raw files below, except the HDX file (Section 4.2)
│   ├── el-nino-southern-oscillation-enso-el-nino-and-la-nina-events.csv   # downloaded by hand from HDX
│   ├── ENSO_NINO_data.csv            # yr,mon,nino12,nino12_anom,...,nino34_anom
│   ├── ffpi_monthly.csv              # month_date,ffpi,meat,...,sugar,ffpi_real,...,sugar_real
│   ├── gpcp_monthly_precipitation.csv
│   └── Production_Crops_Livestock_E_All_Data_(Normalized)/   # git-ignored, ~515 MB
│       ├── Production_Crops_Livestock_E_All_Data_(Normalized).csv
│       ├── Production_Crops_Livestock_E_AreaCodes.csv
│       ├── Production_Crops_Livestock_E_Elements.csv
│       ├── Production_Crops_Livestock_E_Flags.csv
│       └── Production_Crops_Livestock_E_ItemCodes.csv
├── docs/
├── notebooks/                        # Jupyter: exploration of each raw file (enso_events, nino_indices, ffpi, gpcp, fao)
└── dbt/ENSO Data Modeling/ENSO Data Modeling/
    ├── ENSO SQL DB Creation and Staging Layer/   # T-SQL: create ENSO_DB + the `staging` tables (text columns)
    └── ENSO DBT/
        ├── load_staging_Incremental.py           # CSV -> SQL Server `staging` (incremental, Section 4.4)
        ├── Requirements.txt                      # dbt-sqlserver, pyodbc, sqlalchemy, pandas ...
        └── ENSO/                                 # the dbt project (models/bronze, silver, gold; seeds; tests)
```

The FAOSTAT folder is listed in `.gitignore`: the main file is far above GitHub's 100 MB limit, so it is downloaded by the script on each machine instead of being committed. `dbt/**/target/`, `dbt/**/logs/` and `dbt/**/dbt_packages/` are ignored too.

### 4.2 Running the Data Collection

Create a virtual environment once (Python 3.12 recommended; the versions in `requirements.txt` were tested on it):

```powershell
# Windows PowerShell, from the repository root
python -m venv .venv
.venv\Scripts\Activate.ps1        # if blocked: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install --upgrade pip
pip install -r requirements.txt
```

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The prompt shows `(.venv)` while the environment is active; leave it with `deactivate`. Then run:

```bash
python data/collect_data.py                     # everything
python data/collect_data.py --only nino gpcp    # selected sources: nino, ffpi, gpcp, faostat
python data/collect_data.py --force             # ignore the freshness checks
python data/collect_data.py --only ffpi --ffpi-file path/to/file.xlsx   # convert an FFPI workbook you downloaded by hand
```

The script writes the files into the `data/` folder, with the names shown in 4.1 (it can be started from any folder). A failure in one source does not stop the others; a summary is printed at the end.

| Source | File written | Downloaded from | Refreshed |
|---|---|---|---|
| `nino` | `ENSO_NINO_data.csv` | NOAA CPC `sstoi.indices` | every run |
| `ffpi` | `ffpi_monthly.csv` (the downloaded workbook is converted to CSV) | FAO Food Price Index page (link is found automatically) | if older than 1 day |
| `gpcp` | `gpcp_monthly_precipitation.csv` | NOAA PSL GPCP v2.3 NetCDF | every run |
| `faostat` | `Production_Crops_Livestock_E_All_Data_(Normalized)/` | FAOSTAT bulk zip, unpacked as is | if older than 90 days |

Notes:
- The HDX events file is **not** produced by the script; download it from HDX when it needs updating (link in Section 5.1).
- The GPCP file keeps the current layout: 10 countries, 2000-01 onward, the same reference points and country names (`USA_Midwest`, `South_Africa`, `Vietnam`). To change the points or the start date, edit `GPCP_POINTS` and `GPCP_START` at the top of the script.
- `ffpi_monthly.csv` keeps the workbook's dates exactly as they are: 7 months are stamped on day 2 or 3 (e.g. 2018-05-03), so normalize them to the first of the month in the silver layer before joining.
- `ENSO_NINO_data.csv` and `ffpi_monthly.csv` keep a fixed column format (lower-case names, nominal + `_real` series side by side) because the staging loader and the dbt models depend on it.
- NOAA revises recent values, so a new run can differ slightly from the committed files in the latest months.

### 4.3 Exploration Notebooks

Jupyter notebooks (`notebooks/`) have **one job**: look at a raw source and record what is in it. One notebook per source: `enso_events`, `nino_indices`, `ffpi`, `gpcp`, `fao`.

**A notebook does:**
- Load the raw file and inspect it: shape, columns, dtypes as read, null counts, distinct values, value ranges, duplicates.
- Record what it finds (odd values, codes to keep, name mismatches, flags, date quirks) as short notes. These notes become rules in the dbt models and tests; they are not applied in the notebook.

**A notebook does not:** clean, cast data types, rename columns, normalize, join sources, or run analysis (anomalies, correlation, lags, analogs, final charts). All of that is SQL in dbt (Section 4.4).

Parquet copies were used during exploration to keep the big FAOSTAT file manageable, but Parquet is **not** part of the live pipeline: the staging loader reads the CSV files directly.

### 4.4 Loading and Transformations (SQL Server + dbt)

**Step 1 — create the database (once).** Run the two scripts in `ENSO SQL DB Creation and Staging Layer/` on the server: `Create database and Staging Schema.sql` (database `ENSO_DB`, schema `staging`) and `Create staging layer.sql` (the nine staging tables: `fao_production`, `fao_areas`, `fao_items`, `fao_elements`, `fao_flags`, `enso_events`, `nino_regions`, `gpcp_precipitation`, `ffpi_monthly`). Every column is text.

**Step 2 — load the CSV files.** `load_staging_Incremental.py` reads the files in `data/` (the folder is found automatically; override with `--data-dir` or `ENSO_DATA_DIR`) and appends **only new rows**, using each table's business key. Nothing is truncated. Audit columns `_loaded_at` and `_source_file` are added.

```powershell
cd "dbt/ENSO Data Modeling/ENSO Data Modeling/ENSO DBT"
python load_staging_Incremental.py --check      # packages, environment variables, connection
python load_staging_Incremental.py --dry-run    # validate files, preview new rows, no database writes
python load_staging_Incremental.py              # incremental load
```

Connection settings come from environment variables (`DBT_SQLSERVER_HOST_001`, `DBT_SQLSERVER_USER_001`, `DBT_SQLSERVER_PASSWORD_001`, optional `DBT_SQLSERVER_DATABASE`, default `ENSO_DB`), never from the repository.

**Step 3 — dbt.** The dbt project is `ENSO DBT/ENSO/` (adapter: `dbt-sqlserver`):

| Layer | Schema | What happens there |
|---|---|---|
| `staging` (source) | `staging` | The raw text tables loaded in Step 2 (`models/staging/_sources.yml`) |
| `bronze` (`brz_*`) | `bronze` | Incremental models, one per staging table: types the columns, keeps the raw values and the audit columns |
| `silver` (`slv_*`) | `silver` | Cleaned, normalized tables: `slv_area`, `slv_item`, `slv_element`, `slv_flag`, `slv_crop_production`, `slv_enso_monthly`, `slv_oni_centered` (ONI placed on the centre month), `slv_nino_region_sst`, `slv_precipitation`, `slv_food_price_monthly`, `slv_food_price_annual`, `slv_series_quality` |
| `gold` | `gold` | 24 analysis tables (12 dimensions + 12 facts) read by Power BI |

Seeds (`seeds/`) hold the small parameter tables: `analysis_parameters` (analysis years 1982–2024, minimum years per group, sensitivity threshold −3%, quality limits), `gpcp_locations`, `item_classification`. Tests (`tests/` and `schema.yml` files) check row counts against staging, unique keys, null rules (e.g. a value may be NULL only when the flag is `M`), contiguous ENSO months and seed codes.

Rules of the workflow:
- Every transformation after the staging load is a SQL model under version control; nothing is fixed by hand on the server.
- Credentials live in environment variables and `~/.dbt/profiles.yml`, never in the repository.
- Typical commands, from `ENSO DBT/ENSO/`: `dbt debug` (check the connection), `dbt seed`, `dbt build` (run models + tests), `dbt build --select +slv_crop_production` (one model and its parents), `dbt docs generate` (lineage and column docs).

### 4.5 Project Status

| Phase / area | Owner(s) | Status |
|---|---|---|
| Research on sources and datasets | Ahmed Mostafa, Julia Ayman, Arsany Safwat | Done: ONI/events, Niño indices, GPCP, FFPI, FAOSTAT QCL selected and documented (Section 5) |
| Data collection script (`collect_data.py`) | Ahmed Mostafa, Julia Ayman, Arsany Safwat | Done: writes CSV files; Niño and FFPI converted from Excel to a fixed CSV format |
| Exploration notebooks | Ahmed Mostafa, Julia Ayman | Done: one per raw file (`notebooks/`) |
| Business questions | Julia Ayman | Prepared: 30 questions, all answerable from the data already in the project, with the dashboard each one feeds |
| Data model (ERD v3) | Ahmed Mostafa (design), Arsany Safwat (implementation) | Prepared: star schema matched to the real files; core tables loaded 1:1 from the raw data, derived tables computed from them. To be added to `docs/` |
| SQL Server staging + incremental loader | Arsany Safwat | Done: `staging` schema and `load_staging_Incremental.py` |
| dbt bronze, silver and gold layers | Arsany Safwat | Built: 9 bronze models, 12 silver models, 3 seeds, 24 gold tables, 10 SQL tests |
| Answering Business Questions | Kareem Ehab | Not started |
| Power BI report, 5 pages (`ENSO_Dashboards.pbix`) | Abdelrahman Tarek, Youssef Zaki | Built (first version): connected to the gold layer; see Section 3 and the open items |

## 5. Data Sources

### 5.1 Datasets collected so far (actual coverage)

| Dataset | File | Coverage | Frequency | Notes |
|---|---|---|---|---|
| ONI / Niño 3.4 events | `el-nino-southern-oscillation-enso-el-nino-and-la-nina-events(HDX).csv` | 1950-01 → 2026-06 | Monthly | Long format: Niño 3.4 SST, climatology and anomaly, plus a 3-month mean, rounded value and two phase columns (`phase_trimester`, `phase_event`). The 3-month mean is **forward-looking**: a month's row holds the mean of that month and the next two (the January row is JFM). The last two months have no 3-month mean and are labelled `neutral`. |
| Niño indices (1+2, 3, 4, 3.4) | `ENSO_NINO_data.csv` | 1982-01 → 2026-10 | Monthly | SST and anomaly for each region; no missing values. |
| FAO Food Price Index | `ffpi_monthly.csv` (converted from the FAO workbook) | 1990-01 → 2026-09 | Monthly | Sub-indices: Meat, Dairy, Cereals, Oils, Sugar (2014–2016 = 100). Nominal and **Real** (`_real`) columns side by side. |
| GPCP precipitation | `gpcp_monthly_precipitation.csv` | 2000-01 → 2026-06 | Monthly | 10 countries × 318 months, mm/day, nearest 2.5° grid point. |
| FAOSTAT QCL | `Production_Crops_Livestock_E_All_Data_(Normalized)/` (5 CSVs) | 1961 → latest year in the file; the project uses 1982 → | **Annual** | Full bulk file, not filtered. See Section 6. |

**Common analysis windows**
- Monthly analysis (rainfall, prices, lags): **2000-01 → 2026-06**
- Annual analysis (yields): **1982 → latest QCL year**; rainfall-linked annual analysis from 2000 (or from 1982 if GPCP is extended — see 5.2)

**Original source links**

| Dataset | Source | Link |
|---|---|---|
| ONI | NOAA CPC | https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/ |
| ONI (alternate copy) | NOAA PSL | https://psl.noaa.gov/data/correlation/oni.data |
| ONI / Niño 3.4 events file (the committed copy, downloaded by hand) | HDX | https://data.humdata.org/dataset/el-nino-southern-oscillation-enso-el-nino-and-la-nina-events |
| Niño indices | NOAA CPC | https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices |
| GPCP Monthly Precipitation | NOAA/NCEI | https://www.ncei.noaa.gov/data/global-precipitation-climatology-project-gpcp-monthly/access/ |
| GPCP v2.3 as one NetCDF file (the script downloads this) | NOAA PSL | https://psl.noaa.gov/thredds/fileServer/Datasets/gpcp/precip.mon.mean.nc |
| FAO Food Price Index | FAO | https://www.fao.org/worldfoodsituation/foodpricesindex |
| FAOSTAT Crops & Livestock (QCL) | FAO | https://www.fao.org/faostat/en/#data/QCL |
| FAOSTAT QCL bulk file (the script downloads this) | FAO | https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip |

**Reliability note:** treat CPC as authoritative for ONI; if the PSL copy is used, spot-check the latest values against CPC.

**ONI vs RONI:** NOAA CPC has introduced the Relative ONI (RONI) as its operational index in 2026. This project keeps the traditional ONI-style classification because the rule in Section 1 is defined on it and it matches the literature. RONI can differ materially from ONI when the whole tropical ocean is warming, so the two must never be mixed in one analysis. Mention RONI in the final report as a limitation.

### 5.2 Precipitation (GPCP) — decisions and technical notes

- The extract currently covers 10 countries, one grid point each, located at the **country centroid**. Centroids are often not where crops grow, so reference points are revised as follows:

| Country | Current point | Issue | Recommended reference |
|---|---|---|---|
| Egypt | 26.8, 30.8 | Desert, mean 0.026 mm/day — no usable ENSO rainfall signal | Treat Egypt as an **import-exposure** case; use Blue Nile / Ethiopian highlands rainfall (~11°N, 37°E) as its climate driver |
| Australia | −25.3, 133.8 | Interior desert | Wheat belt: SW (~−32, 117) and SE (~−34, 147), averaged |
| Brazil | −14.2, −51.9 | Not the main crop zone | Average of southern (~−28, −53) and central-west soy/maize belt (~−15, −55) |
| South Africa | −30.6, 22.9 | Karoo, not the maize belt | Free State / Mpumalanga (~−28, 27) |
| USA_Midwest | 41.9, −87.6 | Chicago | Corn belt, Iowa (~42, −93) |
| India, Indonesia, Kenya, Peru, Vietnam | centroid | Acceptable; Peru additionally sensitive to coastal Niño 1+2 | Keep; optionally average a small box |

- New countries (Argentina, Thailand, Malaysia, Philippines) still need to be added to the GPCP extract (**not done yet**; the script currently re-creates the existing 10-country file).
- **Extend GPCP back to 1982** (the dataset starts in 1979) so rainfall and yields share the same 1982→ window (**not done yet**; change `GPCP_START` in `data/collect_data.py`).
- GPCP grids use 0–360 longitudes. Convert negative longitudes with `lon + 360` before `.sel(..., method='nearest')`. The script reads one NetCDF file from NOAA PSL and detects the dimension names itself (`lat`/`lon` or `latitude`/`longitude`); with the monthly NCEI files, combine them with `xr.open_mfdataset()`. Always `print(ds)` first.
- Use **v2.3 or later**; v2.2 is superseded.

### 5.3 Food data

| Dataset | Used for | Notes |
|---|---|---|
| FAO Food Price Index (monthly, **Real** sheet preferred) | Global price response, lag correlation with ONI | Global, not per country. Use the Real (inflation-adjusted) sheet for cross-period comparison. |
| FAOSTAT QCL | Yield, area harvested, production by country and crop | **Annual** only — see Section 6. |

### 5.4 Sources deliberately excluded

| Source | Reason |
|---|---|
| GPCC | Redundant with GPCP |
| MEI / SOI | Optional only — cross-validation of ONI |
| PSL Gridded Surface Tables | Content unclear |
| Coffee, cocoa, cotton (QCL) | No matching price series in the FFPI; add later only with another price source (e.g. World Bank Pink Sheet) |
| Fish / fishmeal (Peru) | Not covered by QCL |

---

## 6. FAOSTAT QCL Download Specification (one file)

`data/collect_data.py` downloads the full QCL bulk file and unpacks it into `data/Production_Crops_Livestock_E_All_Data_(Normalized)/`; filter it to the selections below in the dbt staging model (SQL), not in a notebook. To get a pre-filtered CSV instead, download **one** CSV from https://www.fao.org/faostat/en/#data/QCL with the same selections.

**Countries (14):**
Argentina, Australia, Brazil, Egypt, India, Indonesia, Kenya, Malaysia, Peru, Philippines, South Africa, Thailand, United States of America, Viet Nam

(The first 10 match the GPCP extract — USA appears as the whole country in FAOSTAT and is analysed through the Midwest/corn-belt rainfall point. Argentina, Malaysia, Thailand and the Philippines are the additions.)

**Items (crops):**

| FFPI group | Item | Approx. item code* | Main countries |
|---|---|---|---|
| Cereals | Wheat | 15 | Australia, India, USA, Argentina, Egypt |
| Cereals | Rice | 27 | India, Indonesia, Vietnam, Thailand, Philippines, Egypt |
| Cereals | Maize (corn) | 56 | USA, Brazil, Argentina, South Africa, Kenya |
| Oils | Soya beans | 236 | Brazil, USA, Argentina |
| Oils | Oil palm fruit (and/or Palm oil) | 254 / 257 | Indonesia, Malaysia |
| Sugar | Sugar cane | 156 | Brazil, India, Thailand, Australia |
| Meat / Dairy (optional) | Meat of cattle (867), Raw milk of cattle (882) | 867 / 882 | Australia, Brazil, USA, India |

\*Codes are from memory of the FAOSTAT scheme — verify them in the item selector before downloading.

**Elements:** Production, Area harvested, Yield

**Years:** 1982 → latest available (select all)

**Output:** CSV, long format, with codes and flags included.

**Method notes for this dataset**
1. Analyse **Yield**, not raw Production (production is confounded by area changes and technology).
2. **Detrend** each country-crop yield series with a **linear trend computed in SQL** (per-series least-squares slope and intercept from `SUM`/`AVG`/`COUNT` window formulas, since SQL Server has no `regr_slope`) and work with the anomaly (% deviation from trend). LOESS is not available in SQL, so it is dropped unless a notebook-only sensitivity check is added.
3. Map ENSO to the crop's growing season (e.g. OND–JFM mean ONI for southern-hemisphere summer crops) rather than to the calendar year.
4. With ~40 annual points per series, compare yield anomalies across **El Niño / La Niña / Neutral years** instead of relying on correlation alone.
5. QCL is annual: **no monthly lag analysis on yields.** Monthly lags are for rainfall and FAO price indices only.

---

## 7. Known Statistical Expectations

An exploratory first pass on the collected data (monthly, 1990–2026, year-over-year change of the Real FAO sub-indices vs. ONI lagged 0–12 months) shows **weak relationships** — absolute correlations below ~0.4. These numbers are exploratory; the final figures come from the dbt marts (Section 4.4):

| Sub-index | Strongest pattern |
|---|---|
| Oils | Rises with ONI lag: r ≈ +0.03 (0 m) → +0.18 (6 m) → **+0.38 (12 m)** — consistent with El Niño-driven palm yield losses appearing after ~1 year |
| Cereals | Slightly negative at short lags (≈ −0.29 at 0 m) |
| Sugar, Meat, Dairy | Weak or inconsistent |

The project should present these as "partial, lagged, commodity-specific" effects, not as ENSO driving all food prices.

---

## 8. Proposed Technical Architecture

```
DATA SOURCES (NOAA + FAO)
        ↓
  Raw download as CSV (Python: data/collect_data.py; NetCDF → CSV via xarray for GPCP;
  FFPI workbook → CSV)
        ↓
  Exploration (Jupyter, notebooks/ — no cleaning, no analysis)
        ↓
  load_staging_Incremental.py: CSV as text → SQL Server  ENSO_DB.staging   (new rows only)
        ↓
  dbt (SQL on the server)
   ├─ bronze : typed copy of each staging table (incremental)
   ├─ silver : cleaning, normalization, ONI centred on the month, series-quality flags
   └─ gold   : analysis tables / views (anomalies, correlations, lags, analogs, risk score)
        ↓
  Power BI Dashboards
```

**Toolchain, end to end:**
1. **Python** — downloads the raw sources and writes CSV (`collect_data.py`).
2. **Jupyter** — exploration of each raw file only (Section 4.3).
3. **Python loader + SQL Server** — `load_staging_Incremental.py` fills the `staging` schema.
4. **dbt + SQL** — bronze, silver and gold layers: types, cleaning, normalization and every analysis (Section 4.4).
5. **Power BI** — connects to the gold layer on the server; the dashboards never read files directly.

**Analysis in SQL** (SQL Server / T-SQL has no built-in `regr_slope`, `regr_intercept` or `corr`, so compute them from `SUM`/`AVG`/`COUNT` window formulas):

| Analysis | How it is done in SQL |
|---|---|
| ENSO phase classification | Window functions over the ONI series (5 consecutive seasons ≥ +0.5 / ≤ −0.5) |
| Detrending and yield anomaly | Per country-crop linear trend (least-squares slope and intercept from window sums) → % deviation from trend |
| Correlation | Pearson correlation from window sums between the ONI and the rainfall / price series |
| Lag analysis (monthly only) | Join the series to itself on a date shifted by 0–12 months (or `lag()`), then the correlation per lag |
| Analog matching (planned; not yet on a page) | RMSE between the current Jan–Aug ONI path and each past year (`sqrt(avg(power(a - b, 2)))`) |
| Risk score | Combination of the rainfall and yield anomalies in a mart model |

**Cleaning checklist** (each item is implemented in a dbt staging/intermediate model)
- **ONI file:** already long and monthly. The 3-month mean is labelled with the season's **first** month, so shift `date` by one month (or label it with the centre month) before joining with monthly rainfall or prices. Treat the last two rows (no 3-month mean) as unknown, not as `neutral`.
- **FFPI:** `ffpi_monthly.csv` already has one row per month (1990-01 → 2026-09), nominal and `_real` series side by side; 7 months are dated on day 2 or 3, so move them to the first of the month; use the `_real` columns for comparisons over time.
- **Niño:** combine `yr` + `mon` into a date; keep both raw SST and anomaly. The Niño anomalies use fixed monthly normals, the events file uses a moving climatology — do not mix them in one calculation.
- **GPCP:** unify country names with FAOSTAT (e.g. "Viet Nam" vs "Vietnam", "United States of America" vs "USA_Midwest").
- **QCL:** keep only element codes for Production/Area/Yield; drop flagged-as-imputed rows only if sensitivity tests show they matter.

**Key lessons carried into this architecture:**
1. NetCDF dimension names differ by source — always inspect the dataset before writing extraction code.
2. Longitude convention (0–360 vs. −180–180) must be normalised per source.
3. One dataset per data type to avoid redundant cleaning (GPCP only, not GPCP + GPCC).
4. Start with the simplest working version — a handful of countries and one solid dashboard — before scaling.
5. Never commit raw files above GitHub's 100 MB limit (the FAOSTAT main file is ~515 MB). Keep them in `.gitignore` and re-create them with `data/collect_data.py`; a push that contains such a file in any earlier commit is rejected.

---

## 9. Team Structure and Workflow

### 9.1 Task ownership

| # | Phase | Owner(s) | What it covers | Output |
|---|---|---|---|---|
| 1 | Finding business questions | Julia Ayman | The questions the project answers, each tied to the dashboard it feeds and to the data available | Business-questions list (Section 3 and `docs/`) |
| 2 | Researching and data collection | Ahmed Mostafa, Julia Ayman, Arsany Safwat | Choosing the sources, collecting the raw files, `collect_data.py` (CSV output) | `data/` files + the collection script |
| 3 | Data exploration | Ahmed Mostafa, Julia Ayman | One notebook per raw file; notes on quality issues that become dbt rules | `notebooks/` |
| 4 | Data warehousing building | Arsany Safwat | SQL Server `ENSO_DB`, `staging` schema, incremental loader, dbt bronze and silver layers | `dbt/` + `load_staging_Incremental.py` |
| 5 | Data analysis and answering business questions | Kareem Ehab | Anomalies, correlation, lag analysis, analogs, risk score in SQL (dbt gold layer) | Gold tables / views |
| 6 | Data visualization | Abdelrahman Tarek, Youssef Zaki | The Power BI report (5 pages) on top of the gold layer | `dashboards/` |

### 9.2 Workflow and hand-offs

```
1 Business questions ──► 2 Research + collection ──► 3 Exploration ──► 4 Data warehouse ──► 5 Analysis ──► 6 Visualization
   (Julia)                (Ahmed, Julia, Arsany)      (Ahmed, Julia)     (Arsany)             (Kareem)       (Abdelrahman, Youssef)
        │                          │                        │                  │                   │                  │
   question list           CSV files in data/       rules for the dbt     staging → bronze     gold tables       Power BI reads
   + target dashboard      (collect_data.py)        models and tests      → silver (tested)    answering Q's     the gold layer
```

| Hand-off | What is passed | Agreed contract |
|---|---|---|
| 1 → 2 | Which data each question needs | The five sources in Section 5; no question may need data outside the project |
| 2 → 3, 4 | CSV files in `data/` | Fixed column format for `ENSO_NINO_data.csv` and `ffpi_monthly.csv`; the loader and dbt models depend on it |
| 3 → 4 | Quality notes from the notebooks | Notes become dbt rules and tests (Section 4.3) |
| 4 → 5 | Typed, cleaned `silver` tables | Analysis reads silver only; credentials stay in environment variables, never in the repo |
| 5 → 6 | `gold` tables / views, one per dashboard need | Power BI reads gold only, never raw files; numbers are checked against the source data before publishing |

Working rules: every transformation after the staging load is a version-controlled SQL model; changes to a hand-off contract (column names, file format) are agreed with the next phase's owner before they are made.

---

## 10. Tools & Libraries

| Tool | Purpose |
|---|---|
| `xarray` | Reading and processing NetCDF climate files |
| `netCDF4` | Low-level NetCDF support (used internally by xarray) |
| `pandas` | Reading raw files in the notebooks and the staging loader (no cleaning or analysis) |
| `jupyter` | Exploration notebooks |
| `requests`, `openpyxl` | Downloading the sources, reading the FFPI Excel workbook |
| `sqlalchemy`, `pyodbc` | Staging loader → SQL Server (needs Microsoft ODBC Driver 18) |
| SQL Server (`ENSO_DB`) | Hosts the `staging`, `bronze`, `silver` and `gold` schemas |
| dbt (`dbt-sqlserver`) | Runs all cleaning, typing, normalization and analysis as versioned SQL models, with tests and docs |
| Power BI | Final dashboards, connected to the marts/views on the server |

**Final toolchain: Python (raw download as CSV) → Jupyter (exploration only) → incremental loader → SQL Server `staging` → dbt bronze / silver / gold → Power BI (dashboards).**

---

## 11. Open Items / Still To Confirm

- Add `sqlalchemy`, `pyodbc` and `jupyter` to the Python requirements used for collection and exploration, and keep the dbt packages in `ENSO DBT/Requirements.txt`.
- Re-save `ENSO DBT/Requirements.txt` as UTF-8 (it is currently UTF-16, which `pip` cannot read) and remove the duplicated package list inside it.
- Add the business-questions guide and the ERD v3 diagram and SQL to `docs/`.
- Add Argentina, Thailand, Malaysia, Philippines (and the revised reference points) to the GPCP extract; extend GPCP to 1982.
- Decide whether to add a temperature source (Berkeley Earth / ERA5) or leave the rainfall pages rainfall-only.
- Decide whether the optional Meat/Dairy items (cattle meat, raw milk) are included.
- Whether MEI/SOI get added as an optional cross-validation layer on the Overview page, time permitting.
- **Power BI fixes (first version):**
  - The "Niño SST Anomaly" card and the Overview timeline average all Niño regions; filter them to Niño 3.4 (or relabel them).
  - The "Historical Analogs" card shows the event count, not analogs; add the RMSE analog table from the gold layer.
  - Four one-to-one relationships filter in both directions (`dim_location`–`dim_area`, `fact_food_security_risk`–`dim_area`, `fact_enso_monthly`–`dim_date`, `fact_enso_year`–`dim_year`); make them dimension → fact, one direction.
  - Three relationships are inactive and unused (`fact_enso_year` and `fact_enso_monthly` to `dim_intensity`, `fact_food_security_risk` to `dim_location`); delete them or add `USERELATIONSHIP` measures.
  - Remove the blank-named duplicate measure and the unused `Lag Months Parameter`, or use it for a lag chart.
  - Country slicers list all areas although rainfall exists for 10–14; limit them to countries with data.
  - Show data quality (official-data share, strict series filter) on the pages.
  - Add page navigation buttons, short interpretation notes and a server-name parameter so teammates can refresh.
