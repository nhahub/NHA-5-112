# Requirements Specification

## Stakeholders
| Stakeholder | Need / interest |
|---|---|
| DEPI evaluator / lecturer | Evidence of planning, analysis, implementation, testing and final reporting |
| Project team | Reproducible data pipeline, clear ownership, stable data contracts |
| Data analyst / researcher | Trustworthy climate, crop and food-price data with transparent assumptions |
| Dashboard consumer / decision-support user | Understand ENSO phases and inspect historical regional/crop exposure |
| Data engineer / maintainer | Repeatable ingestion, typed transformations, tests, lineage and safe credentials |
| External data providers (NOAA, FAO) | Correct attribution and faithful use of published datasets |

## User stories
- As an analyst, I want to inspect ENSO phases over time so that I can identify historical El Niño and La Niña events.
- As an analyst, I want to compare precipitation anomalies across ENSO phases so that I can explore regional climate relationships.
- As a user, I want to select a country so that I can inspect its monthly rainfall history and lag relationships.
- As a user, I want to compare current ONI behaviour with historical analog years so that I can contextualize a developing event.
- As a food-security analyst, I want to compare detrended crop-yield anomalies by country and crop so that I can identify historical exposure.
- As a maintainer, I want repeatable data collection and incremental loading so that new data can be added without truncating existing records.
- As a maintainer, I want automated dbt tests so that data-quality regressions are detected before dashboard refresh.

## Use cases
1. Explore ENSO overview: choose period → view ONI and phase classification → inspect event intensity/duration.
2. Compare regional rainfall: choose ENSO phase/country → view precipitation anomalies → compare across phases.
3. Deep dive: select one country → inspect monthly precipitation vs climatology → view ONI correlation and 0/1/3/6-month lag analysis.
4. Review trend and food-security exposure: inspect latest ONI/region anomalies → compare historical analogs → inspect yield/price/risk indicators available in the curated model.
5. Refresh analytical data: run collection → inspect raw files → incremental load → run dbt build/tests → refresh Power BI.

## Functional requirements
- FR-01: Collect Niño indices from NOAA CPC.
- FR-02: Collect monthly GPCP precipitation and extract the configured geographic reference points.
- FR-03: Download/convert the FAO Food Price Index workbook into a stable monthly CSV format.
- FR-04: Download and unpack FAOSTAT QCL source data without committing the large bulk file.
- FR-05: Preserve the manually sourced HDX ENSO events dataset and document its separate refresh process.
- FR-06: Load source CSV data incrementally into SQL Server staging tables.
- FR-07: Transform staging data through dbt bronze and silver models.
- FR-08: Produce gold analytical dimensions/facts for ENSO, Niño regions, precipitation, crop production/yield, and food prices.
- FR-09: Run schema and singular SQL tests for key integrity, null rules, row counts, continuity and accepted values.
- FR-10: Present results in exactly four Power BI dashboards (final page titles to be confirmed by the team).
- FR-11: Document data coverage, refresh cadence, limitations and interpretation rules.

## Non-functional requirements
- NFR-01 Reliability: source failures should be reported without silently presenting incomplete refreshes as complete.
- NFR-02 Reproducibility: collection and transformation steps must be repeatable from documented commands.
- NFR-03 Data integrity: enforce uniqueness, non-null, relationships, accepted values and source-to-model row checks where applicable.
- NFR-04 Security: secrets must remain in environment variables / local dbt profiles and must not be committed.
- NFR-05 Maintainability: transformations are modular SQL models under version control.
- NFR-06 Performance: incremental loading and incremental dbt models should avoid unnecessary full reloads.
- NFR-07 Usability: dashboards should clearly label units, time coverage, phase definitions and limitations.
- NFR-08 Traceability: retain source filenames and `_loaded_at` audit metadata in staging/bronze.
- NFR-09 Accuracy: distinguish monthly from annual datasets and association from causation.
- NFR-10 Compatibility: Python 3.12 is the documented tested runtime; SQL Server and the configured dbt adapter are required for the warehouse pipeline.
