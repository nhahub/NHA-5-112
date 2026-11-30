# Test Plan & Quality Assurance

## Scope
Validate collection outputs, incremental ingestion, dbt transformations and dashboard-facing data contracts. Existing dbt SQL tests are the automated test evidence; do not claim execution success unless a dated run log is attached.

## Test cases
| ID | Area | Scenario | Expected result | Evidence |
|---|---|---|---|---|
| TC-01 | Collection | Run collector for Niño source | Valid CSV with documented fixed columns | Run log + row/column check |
| TC-02 | Collection | Run collector for GPCP | Monthly precipitation CSV with country, date, point and mm/day value | Run log + schema check |
| TC-03 | Collection | FFPI conversion | Monthly CSV contains nominal and `_real` series | Schema/date validation |
| TC-04 | Collection | FAOSTAT download | Bulk ZIP extracts to expected directory; large file remains untracked | File check + git status |
| TC-05 | Loader | `--check` with missing credentials | Clear actionable configuration error; no database write | Console log |
| TC-06 | Loader | `--dry-run` | Validates files and previews new rows without inserting | Console log |
| TC-07 | Loader | Run twice with same input | Second run inserts no duplicate business-key rows | SQL row counts |
| TC-08 | dbt bronze | Cast malformed source values | Failed casts are detected by test / quality rules | dbt test output |
| TC-09 | dbt silver | ONI monthly continuity | Gaps/invalid date sequence are detected | `assert_enso_months_contiguous.sql` |
| TC-10 | dbt silver | Unknown phase only when 3-month mean absent | Phase handling matches source rule | `assert_enso_unknown_only_when_no_3m_mean.sql` |
| TC-11 | dbt gold | Dimension keys | Unique and not-null constraints hold | gold schema tests |
| TC-12 | dbt gold | Fact-to-dimension relationships | Foreign-key relationships resolve | gold schema tests |
| TC-13 | dbt gold | Food price monthly continuity | No unexpected missing months | `assert_gold_food_price_contiguous.sql` |
| TC-14 | Dashboard | Dashboard contains four approved pages | Four pages, approved titles and filters | PBIX review checklist |
| TC-15 | Dashboard | Validate totals and units | Values reconcile to gold models and source coverage | Screenshot + reconciliation sheet |

## Existing automated dbt tests identified in the repository
- `assert_bronze_item_codes.sql`
- `assert_bronze_no_failed_casts.sql`
- `assert_bronze_null_value_only_when_flag_m.sql`
- `assert_bronze_rowcounts_match_staging.sql`
- `assert_enso_months_contiguous.sql`
- `assert_enso_unknown_only_when_no_3m_mean.sql`
- `assert_gold_composite_keys_unique.sql`
- `assert_gold_crop_rows_match_silver.sql`
- `assert_gold_enso_year_months.sql`
- `assert_gold_event_counts.sql`
- `assert_gold_food_price_contiguous.sql`
- `assert_gold_precip_anomaly_mean_zero.sql`
- `assert_gold_stat_ranges.sql`
- `assert_seed_codes_exist.sql`
- `assert_silver_unpivot_counts.sql`
- `assert_slv_crop_rowcount.sql`
- `assert_slv_crop_unique_key.sql`

## Bug report template
| Bug ID | Date | Component | Steps to reproduce | Expected | Actual | Severity | Status / fix |
|---|---|---|---|---|---|---|---|
| BUG-001 | TBD | TBD | TBD | TBD | TBD | TBD | Open |

## Release exit criteria
- All critical data-quality tests pass or have documented waivers.
- No credentials or oversized FAOSTAT bulk files are committed.
- Gold models used by Power BI are built and validated.
- Exactly four dashboard pages are reviewed and reconciled.
- Known limitations and data freshness are visible to users.
