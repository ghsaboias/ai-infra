# TODO

## Research
1. [ ] Map paper authors & publication networks
2. [ ] Track analyst prediction accuracy
3. [ ] Build interconnects taxonomy
4. [x] Document power PPA deals (in `power_purchase_agreements` table)
5. [x] Historical trends (verified past: GPU counts, power, capex evolution)

## Data Gaps
6. [ ] Inference cluster GPU counts (all NULL - proprietary/confidential)
7. [ ] Google TPU training counts (3 actuals missing)
8. [ ] Chip pricing: Trainium2, TPU v6e, TPU v7, MI325X
9. [ ] CapEx: NVIDIA FY2024/FY2025, Amazon FY2023/FY2024
10. [ ] GeoJSON for datacenter locations (map visualization)

## Data (Completed)
- [x] inference_clusters.json → SQLite
- [x] financials.json (SEC normalized) → SQLite
- [x] power_grid.json (EIA) → SQLite
- [x] Migrate JSON files to SQLite
- [x] Restructure DB (merged time-series, cleaned junk drawers)

## Tooling
11. [x] EIA fetcher script
12. [ ] Analyst report scraper
13. [ ] SEC 8-K alert system

## Dashboard
14. [x] Dynamic (reads SQLite via sql.js)
15. [x] Monthly forecast charts (2020-2028 training timeline)
16. [ ] Power growth viz
17. [ ] Mobile webapp
