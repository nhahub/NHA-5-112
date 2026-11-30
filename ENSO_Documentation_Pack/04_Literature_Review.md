# Literature Review, Feedback & Evaluation

## Evidence base currently documented in the repository
The project uses official NOAA and FAO datasets:
- NOAA CPC Niño SST indices (Niño 1+2, 3, 4 and 3.4).
- NOAA PSL GPCP v2.3 monthly precipitation.
- HDX copy of the ENSO / Niño 3.4 events dataset (manual download).
- FAO Food Price Index (global monthly nominal and real series).
- FAOSTAT Crops and Livestock (QCL), annual country/crop production, area and yield.

## Analytical framing and known limitations
- ENSO is classified using the project's documented ONI threshold rule: ONI ≥ +0.5 or ≤ −0.5 for five consecutive overlapping 3-month seasons.
- The project treats crop yields as annual and maps ENSO to growing seasons; monthly yield lag analysis is not supported by the source frequency.
- FAO food price indices are global, not country-specific.
- The current GPCP extraction uses ten country reference points and begins in 2000; some centroids are poor proxies for agricultural regions.
- Exploratory relationships reported in the README are weak or mixed (absolute correlations below approximately 0.4); results must not be presented as causal effects.
- NOAA introduced RONI operationally in 2026; the project retains its traditional ONI-style classification and should disclose that choice.

## Lecturer feedback and grading criteria
**Not present in the repository snapshot or supplied guideline.** Insert the lecturer's actual assessment and grading breakdown here; do not invent a score or quote.

## Suggested improvements
1. Replace unsuitable GPCP centroids with agricultural reference points and document the geographic rationale.
2. Extend GPCP coverage to 1982 only after rebuilding and validating the extract.
3. Complete and validate the gold analytical marts before treating Power BI outputs as final.
4. Validate the four-dashboard scope and map every dashboard to its approved business questions.
5. Add data freshness, source coverage, units and caveats to each dashboard.
6. Include sensitivity checks for crop growing-season mapping and FAOSTAT flags.
7. Compare traditional ONI and RONI only as separate indicators; never mix their values in one series.

## References / source register
- NOAA CPC ONI: https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/
- NOAA CPC Niño indices: https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices
- NOAA PSL GPCP v2.3: https://psl.noaa.gov/thredds/fileServer/Datasets/gpcp/precip.mon.mean.nc
- FAO Food Price Index: https://www.fao.org/worldfoodsituation/foodpricesindex
- FAOSTAT QCL: https://www.fao.org/faostat/en/#data/QCL
- HDX ENSO events dataset: https://data.humdata.org/dataset/el-nino-southern-oscillation-enso-el-nino-and-la-nina-events
