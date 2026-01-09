# AI Infrastructure Intelligence

Tracking the physical infrastructure powering the AI industry: training clusters, chips, power, and interconnects.

## What's Here

**SQLite database** (`data/ai_infra.db`) containing:

| Table | Records | Description |
|-------|---------|-------------|
| `cluster_snapshots` | 221 | Training & inference cluster timeline (2020-2028) |
| `clusters` | 9 | xAI Colossus, AWS Rainier, Stargate, Meta, Google TPU |
| `chips` | 9 | H100, H200, B200, GB200, Trainium2, TPU v6e/v7, MI300X |
| `financials` | 29 | Hyperscaler CapEx & revenue (2020-2025) |
| `power_purchase_agreements` | 3 | Nuclear PPAs (Microsoft-Constellation, Amazon-X-energy, Google-Kairos) |
| `us_power_generation` | 9 | US grid by fuel type (2024) |
| `cowos_capacity` | 3 | TSMC advanced packaging capacity |
| `hbm_market_share` | 9 | SK Hynix, Samsung, Micron |
| `bottlenecks` | 3 | CoWoS, HBM3e, N3/N2 process |

**Interactive dashboard** (`dashboard.html`) - runs in browser via sql.js, no backend needed.

**Research notes** (`research/`) - deep dives on chip economics, scaling laws, interconnects, power infrastructure.

## Key Numbers (Jan 2026)

| Cluster | Accelerators | Type | Power |
|---------|--------------|------|-------|
| xAI Colossus | 555k | H100/B200 | 2.0 GW |
| AWS Rainier | 500k | Trainium2 | 2.2 GW |
| Google TPU | 1.5M | TPU v6e/v7 | 1.5 GW |
| Meta | 500k | H100 | 1.0 GW |
| Stargate (Phase 1) | 100k | H100 | 200 MW |

## Quick Start

**View the dashboard:**
```bash
python3 -m http.server 8080
# Open http://localhost:8080/dashboard.html
```

**Query the database:**
```bash
sqlite3 data/ai_infra.db

# Training cluster timeline
SELECT name, date, data_type, accelerator_count
FROM v_training_full
ORDER BY name, date;

# Chip specs
SELECT name, tdp_watts, memory_gb, fp8_tflops
FROM chips;

# Nuclear PPAs
SELECT * FROM v_ppa_summary;
```

## Data Principles

1. **Verified baselines over estimates** - every data point sourced, unverified marked explicitly
2. **Raw data over derived metrics** - actual GPU counts, not just H100-equivalents
3. **Facts separated from forecasts** - `data_type` column distinguishes actual/forecast/estimate
4. **Source hierarchy** - SEC filings > Company announcements > Technical papers > Analyst reports

## Sources

- SemiAnalysis newsletter
- Epoch AI training compute estimates
- SEC EDGAR filings (10-K, 8-K)
- EIA electricity data
- Company investor calls and announcements
- Technical papers

See `research/sources.md` for full list.

## Structure

```
├── data/
│   └── ai_infra.db          # SQLite database
├── research/
│   ├── chip_economics.md
│   ├── chip_manufacturing.md
│   ├── interconnects_networking.md
│   ├── power_infrastructure.md
│   ├── scaling_laws.md
│   └── sources.md
├── scripts/
│   ├── eia_fetcher.py       # EIA power data
│   ├── epoch_fetcher.py     # Epoch AI compute
│   ├── sec_fetcher.py       # SEC EDGAR
│   └── restructure_db.py    # DB migration
├── dashboard.html           # Interactive visualization
├── CLAUDE.md                # Data model spec
└── TODO.md                  # Roadmap
```

## Contributing

Data corrections and additions welcome. Please include sources.

## License

Data compiled from public sources. See individual sources for their terms.
