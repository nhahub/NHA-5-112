# Technical Documentation

## Architecture overview
NOAA / FAO / HDX source data → Python collector (CSV) → Jupyter raw-data exploration → Python incremental loader → SQL Server `ENSO_DB.staging` → dbt `bronze` → dbt `silver` → dbt `gold` → Power BI (four dashboards).

## Components
- `data/collect_data.py`: collects Niño indices, GPCP, FAO Food Price Index and FAOSTAT QCL. HDX events file is refreshed manually.
- `notebooks/`: inspect source shape, columns, missing values, flags and date quirks; cleaning and analysis are not performed here.
- `load_staging_Incremental.py`: reads CSVs and inserts only new business-key rows into SQL Server staging; adds `_loaded_at` and `_source_file`.
- SQL Server: database `ENSO_DB`; schemas `staging`, `bronze`, `silver`, `gold`.
- dbt-sqlserver: typed bronze models, normalized silver models and analytical gold dimensions/facts.
- Power BI: reads curated gold models/views, not raw source files.

## Data sources and documented coverage
| Source | Frequency | Coverage in repository README | Notes |
|---|---|---|---|
| HDX ENSO events / ONI-style classification | Monthly | 1950-01 to 2026-06 | Manually downloaded; 3-month mean is forward-labelled in source |
| NOAA Niño indices | Monthly | 1982-01 to 2026-10 | Niño 1+2, 3, 4 and 3.4 SST/anomalies |
| FAO Food Price Index | Monthly | 1990-01 to 2026-09 | Global; nominal and real series |
| GPCP v2.3 | Monthly | 2000-01 to 2026-06 | 10 reference points; mm/day |
| FAOSTAT QCL | Annual | 1961 onward in bulk; analysis from 1982 | Country/crop/element statistics |

## Database design
### Staging tables
`fao_production`, `fao_areas`, `fao_items`, `fao_elements`, `fao_flags`, `enso_events`, `nino_regions`, `gpcp_precipitation`, `ffpi_monthly`.

### Silver models
`slv_area`, `slv_item`, `slv_element`, `slv_flag`, `slv_crop_production`, `slv_enso_monthly`, `slv_oni_centered`, `slv_nino_region_sst`, `slv_precipitation`, `slv_food_price_monthly`, `slv_food_price_annual`, `slv_series_quality`.

### Gold models (from repository tree)
Dimensions: `dim_intensity`, `dim_enso_phase`, `dim_area`, `dim_flag`, `dim_element`, `dim_food_index`, `dim_item`, `dim_location`, `dim_nino_region`, `dim_year`, `dim_date`, `dim_enso_event`.
Facts: `fact_enso_monthly`, `fact_crop_production`, `fact_precipitation`, `fact_food_price_monthly`, `fact_food_price_annual`, `fact_nino_region_sst`, `fact_yield_anomaly`, `fact_enso_year`, `fact_yield_sensitivity`, `fact_precip_anomaly`, `fact_food_price_yoy`, `fact_food_security_risk`.
The repository includes these gold model files and a gold schema test file. Runtime build/availability of every model must still be confirmed with a dated `dbt build` result.

## Logical schema and key relationships
- Date dimension links to monthly ENSO, precipitation, Niño SST and monthly food-price facts; year dimension links to annual crop and annual price facts.
- ENSO phase and intensity dimensions classify monthly/yearly ENSO records and events.
- Area/item/element/flag dimensions describe FAOSTAT crop production records.
- Location dimension identifies precipitation reference points and maps to an FAOSTAT area where applicable.
- Food-index dimension identifies global FFPI categories.
- `fact_yield_anomaly` and `fact_yield_sensitivity` are derived from annual crop yield observations; their exact calculation definitions are in their SQL models.

## Environment and execution
Python runtime documented as 3.12. Collection requirements are in root `requirements.txt`. Warehouse loading requires SQL Server, Microsoft ODBC Driver 18, SQLAlchemy/pyodbc dependencies and local credentials.

### Data collection
```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python data/collect_data.py
```

### SQL Server and dbt
1. Run the SQL scripts in `dbt/ENSO-Data-Modeling/ENSO-SQL-DB-Creation-and-Staging-Layer/`.
2. Configure `DBT_SQLSERVER_HOST_001`, `DBT_SQLSERVER_USER_001`, `DBT_SQLSERVER_PASSWORD_001`; optionally `DBT_SQLSERVER_DATABASE` (default `ENSO_DB`).
3. From the dbt project directory run:
```bash
python load_staging_Incremental.py --check
python load_staging_Incremental.py --dry-run
python load_staging_Incremental.py
dbt debug
dbt seed
dbt build
dbt docs generate
```

## Security and operations
- Never commit passwords, tokens, `profiles.yml`, or raw FAOSTAT bulk files.
- Keep `.env` / local credentials outside version control.
- Preserve fixed CSV column formats relied on by the loader and dbt.
- Reconcile NOAA revisions and source refresh dates before publishing.
- Power BI should consume gold-layer outputs only.
