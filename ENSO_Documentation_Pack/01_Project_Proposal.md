# Project Proposal — ENSO: Global Climate & Food Security Analytics

## Objective
Build an end-to-end analytics solution that investigates how El Niño–Southern Oscillation (ENSO) phases relate to regional precipitation, crop-yield anomalies, and global food-price movements, and highlights countries and crops that may be exposed.

## Description
The project integrates monthly climate indicators and precipitation observations with annual FAOSTAT crop statistics and the FAO Food Price Index. The workflow collects source data, explores raw datasets, loads them into SQL Server, transforms them through dbt staging/bronze/silver/gold layers, and presents the resulting analytical views through four Power BI dashboards.

Research question: **How does ENSO influence regional rainfall, crop yields and global food prices, and which countries and crops are most exposed?**

The project reports association and historical patterns, not causal proof. The early-warning view is a trend and historical-analogue view, not a forecast.

## Tools & Design
- Python data collection and incremental CSV-to-SQL Server loading.
- Jupyter notebooks for raw-data inspection only.
- SQL Server database `ENSO_DB`, with `staging`, `bronze`, `silver`, and `gold` schemas.
- dbt (`dbt-sqlserver`) for version-controlled transformations and tests.
- Power BI connected to curated gold-layer data.
- Four dashboard pages/reports (the repository currently contains one PBIX artifact; confirm the final four report-page titles).

## Technologies to Use
Python 3.12, pandas, requests, openpyxl, xarray, netCDF4, SQL Server, SQLAlchemy, pyodbc, dbt-sqlserver, Jupyter, Power BI, GitHub.

## Team Members & Responsibilities
- Ahmed Mostafa — source research/data collection and exploration; ERD design.
- Julia Ayman — business questions, source research/data collection and exploration.
- Arsany Safwat — SQL Server staging, incremental loader, dbt warehouse implementation.
- Kareem Ehab — analysis and business-question answering / gold analytical models.
- Abdelrahman Tarek — Power BI visualization.
- Youssef Zaki — Power BI visualization.

## Four-week work plan (adapted to the four-week template)
### Week 1 — Scope and data research
- Confirm business questions and their dashboard mapping.
- Select authoritative NOAA and FAO datasets and document coverage.
- Define team responsibilities and data contracts.
Deliverables: proposal, business-question list, source register, initial project plan.

### Week 2 — Data collection and exploration
- Implement/review `data/collect_data.py`.
- Inspect each raw dataset in Jupyter and record quality issues.
- Fix file formats and agree column/date conventions.
Deliverables: reproducible CSV collection workflow, exploration notebooks, data-quality notes.

### Week 3 — Warehouse and transformations
- Create SQL Server `ENSO_DB` and staging tables.
- Load CSVs incrementally and build dbt bronze/silver/gold models.
- Add schema and singular SQL tests; document the star schema.
Deliverables: loader, dbt project, ERD/schema, automated test suite.

### Week 4 — Analysis, dashboards and handover
- Complete analytical marts and answer the agreed business questions.
- Connect Power BI to the gold layer and finalize four dashboards.
- Validate results, prepare user/technical documentation and presentation.
Deliverables: four-dashboard Power BI deliverable, test report, user manual, technical documentation, presentation.

## Scope boundaries
Included: ONI/ENSO classification, Niño-region SST indices, GPCP precipitation, FAO Food Price Index, FAOSTAT crop production/yield data, historical associations, lag analysis, analog matching, and a country/crop risk view where supported by data.
Excluded or deferred: causal attribution, machine-learning forecasting, country-specific food prices (FFPI is global), monthly yield lag analysis (FAOSTAT is annual), and optional temperature/MEI/SOI sources.
