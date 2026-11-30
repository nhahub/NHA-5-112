# User Manual

## What the system does
ENSO Global Climate & Food Security Analytics provides four Power BI dashboard views over curated climate, precipitation, crop and food-price data. It is intended for exploration and historical decision support, not deterministic prediction or causal attribution.

## Dashboard navigation (four-dashboard target)
1. **ENSO Overview** — inspect ONI history, event phases and intensity.
2. **Regional Climate Impact** — compare precipitation behaviour across ENSO phases and regions.
3. **Regional Deep Dive** — select a country and inspect monthly precipitation, climatology and lag relationships.
4. **Trend & Food-Security Insights** — review current ENSO indicators, historical analogs and available crop-yield / global food-price context.

*The repository README contains an older five-dashboard plan. The fourth title above is a proposed consolidation of Trend & Early Warning and Climate & Food Security Impact to match the team's stated four-dashboard scope. Replace these labels with the exact titles in the final PBIX before submission.*

## How to use
- Open the Power BI report and select one of the four report pages.
- Use slicers/dropdowns to select the available country, ENSO phase, crop or date range.
- Hover over charts for exact values; use tooltips and cross-filtering where configured.
- Compare monthly datasets only with monthly datasets; crop yield observations are annual.
- Interpret food-price indicators as global FAO indices, not country-level prices.

## Interpretation notes
- El Niño and La Niña classifications follow the ONI threshold rule documented in the project.
- Trend/analogue indicators are not forecasts.
- Correlation and lag association do not prove causation.
- Precipitation reference points may not represent each country's main agricultural region; check the dashboard's geographic notes.

## Refresh and support
The data pipeline is maintained by the project team. Dashboard users should not manually edit source CSVs or database tables. For a refresh, the maintainer runs the documented collection, loader and dbt steps, validates tests, then refreshes Power BI.
