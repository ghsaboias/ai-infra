# AI Infrastructure Intelligence Repository

This repository tracks the global AI industry's physical infrastructure—training clusters, chips, power, and interconnects. The goal is pristine primary data that can support downstream analysis.

## Core Principles

We operate on **truth**, **curiosity**, and **beauty**.

**Truth** — Store cold hard data. Raw numbers first, analytical frameworks second.

1. **Verified baselines over estimates.** Every data point should be sourced. Mark unverified data explicitly.

2. **Raw data over derived metrics.** Store actual GPU counts, not just H100-equivalents. Equivalents are analytical overlays with caveats, not ground truth.

3. **Separate facts from forecasts.** Current state is distinct from projections. Date-stamp everything.

4. **Primary sources preferred.** Company announcements, SEC filings, and technical papers over news articles. When using secondary sources, note the original source if known.

5. **Explicit uncertainty.** Use `verified: true/false` flags. Note discrepancies between sources.

6. **Source hierarchy.** When sources conflict: SEC filings > Company announcements > Technical papers > Analyst reports > News articles.

7. **Conflict resolution.** When sources disagree, record both with dates. Most recent official source wins for baseline. Note discrepancy in `verification_notes`.

**Curiosity** — Dig deeper, question assumptions, find the real numbers.

8. **Power as primary constraint.** In 2026, power (GW/MW) is often the binding constraint, not compute. Track power alongside accelerator counts.

9. **Chip generation matters.** H100, H200, B200, GB200 have different performance profiles. Trainium2, TPU v7 have different architectures entirely.

10. **Economics inform strategy.** Training costs, inference costs, TCO, depreciation—these drive decisions.

11. **Update discipline.** When new data arrives, update baselines and note the change in `verification_notes`.

**Beauty** — Clean data, clear structure, useful outputs.

12. **Monthly granularity for forecasts.** Rolling 36-month forecasts where available.

13. **Analytical frameworks are tools, not truth.** H100-equivalents, scaling laws, cost models—use them but note their assumptions and limitations.

---

## Taxonomy

### 1. Training Clusters

Entities that train frontier models. Track:

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Cluster identifier (e.g., "xAI Colossus") |
| `operator` | string | Company running the cluster |
| `location` | string | Physical location(s) |
| `baseline_date` | date | When baseline was captured |
| `current_gpu_count` | int | Current accelerator count |
| `current_gpu_count_verified` | bool | Whether count is confirmed |
| `accelerator_type` | string | H100, B200, Trainium2, TPU v7, etc. |
| `current_power_mw` | int | Current power draw (MW) |
| `current_power_gw` | float | Current power draw (GW) for large clusters |
| `investment_usd_billions` | float | Total investment committed |
| `forecast_gpu_count_YYYY_MM` | int | Projected count at date |
| `forecast_power_mw_YYYY_MM` | int | Projected power at date |
| `verification_notes` | string | Source discrepancies, corrections |

**Current tracked clusters:**
- xAI Colossus (Memphis)
- AWS Project Rainier (Indiana)
- Microsoft/OpenAI Stargate (Texas)
- Meta AI Training (Louisiana, multiple)
- Google TPU Clusters (distributed)

### 2. Chips / Accelerators

AI training and inference silicon. Track:

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Chip name (H100, B200, TPU v7) |
| `vendor` | string | NVIDIA, AMD, Google, AWS, etc. |
| `architecture` | string | Hopper, Blackwell, Trillium, etc. |
| `process_node` | string | TSMC 4N, 3nm, etc. |
| `tdp_watts` | int | Thermal design power |
| `memory_gb` | int | HBM capacity |
| `memory_bandwidth_tb_s` | float | Memory bandwidth |
| `fp8_tflops` | int | FP8 tensor performance |
| `interconnect` | string | NVLink gen, ICI, etc. |
| `release_date` | date | General availability |
| `price_estimate_usd` | int | Per-unit cost estimate |

**Current tracked chips:**
- NVIDIA: H100, H200, B200, GB200
- AWS: Trainium2
- Google: TPU v6e (Trillium), TPU v7 (Ironwood)
- AMD: MI300X

### 3. Chip Manufacturing

Foundries and packaging. Track:

| Field | Type | Description |
|-------|------|-------------|
| `foundry` | string | TSMC, Samsung, Intel |
| `process_node` | string | N3, N4, N2, etc. |
| `capacity_wafers_per_month` | int | Monthly wafer starts |
| `ai_chip_allocation_percent` | float | % allocated to AI |
| `cowos_capacity` | int | Advanced packaging capacity |
| `hbm_supplier` | string | SK Hynix, Micron, Samsung |
| `lead_time_months` | int | Order-to-delivery time |

**Key bottlenecks:**
- CoWoS advanced packaging (TSMC)
- HBM3e supply (SK Hynix dominant)
- N3/N2 process capacity

### 4. Chip Economics

Cost structure and TCO. Track:

| Field | Type | Description |
|-------|------|-------------|
| `chip` | string | Chip name |
| `unit_price_usd` | int | List/street price |
| `gross_margin_percent` | float | NVIDIA at 73-76% |
| `depreciation_years` | float | Useful life (1-5 years) |
| `power_cost_per_mwh` | float | Regional electricity cost |
| `tco_per_gpu_year` | int | Total cost of ownership |
| `rental_rate_per_hour` | float | Cloud hourly rate |

**Key metrics:**
- NVIDIA gross margin: 73-76%
- H100 list price: ~$30k
- B200 expected: ~$30-40k
- Depreciation debate: 1 year (aggressive) to 5 years (conservative)

### 5. Power Infrastructure

Datacenter power and cooling. Track:

| Field | Type | Description |
|-------|------|-------------|
| `facility` | string | Datacenter name |
| `location` | string | Geographic location |
| `total_power_mw` | int | Total IT power capacity |
| `cooling_type` | string | air, liquid, hybrid |
| `pue` | float | Power Usage Effectiveness |
| `grid_provider` | string | Utility company |
| `power_source` | string | nuclear, gas, renewable, mix |
| `interconnection_status` | string | approved, pending, delayed |
| `interconnection_delay_years` | float | Queue wait time |

**Key trends:**
- Liquid cooling mandatory >40 kW/rack
- PUE target: <1.2 (vs 1.4-1.6 air)
- Grid interconnection queue: 7-year delays in Virginia
- Nuclear PPAs: Microsoft-Constellation (835 MW), Amazon-X-energy, Google-Kairos

### 6. Interconnects / Networking

GPU-to-GPU and rack-to-rack networking. Track:

| Field | Type | Description |
|-------|------|-------------|
| `technology` | string | NVLink, InfiniBand, ICI, EFA |
| `generation` | string | NVLink 5.0, NDR400, etc. |
| `bandwidth_per_port_gbps` | int | Port bandwidth |
| `bandwidth_per_gpu_tb_s` | float | Per-GPU bandwidth |
| `max_gpus_per_fabric` | int | Single-fabric scale limit |
| `latency_us` | float | End-to-end latency |
| `topology` | string | fat-tree, torus, all-to-all |

**Key limits:**
- NVLink + NVSwitch: 256 GPU ceiling (until NVL72)
- InfiniBand NDR: 400 Gbps, <1.5 μs
- Google ICI: 9,216 chips per pod, 1.2 TB/s per chip
- Optical (CPO): 1.6-3.2 Tb/s, arriving 2025-2026

### 7. AI Labs / Companies

Organizations building and deploying AI. Track:

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Company name |
| `type` | string | lab, cloud, enterprise, startup |
| `compute_strategy` | string | owned, rented, hybrid |
| `primary_hardware` | string | NVIDIA, TPU, Trainium, etc. |
| `estimated_gpu_count` | int | Total accelerators |
| `capex_annual_usd_billions` | float | Infrastructure spend |
| `key_clusters` | array | Names of training clusters |
| `partnerships` | array | Strategic compute partners |

**Current tracked:**
- Frontier labs: OpenAI, Anthropic, Google DeepMind, Meta AI, xAI
- Cloud providers: AWS, Azure, GCP
- Chip vendors: NVIDIA, AMD, Intel

### 8. Scaling Laws / Training Economics

Model training parameters and costs. Track:

| Field | Type | Description |
|-------|------|-------------|
| `model` | string | Model name |
| `parameters` | string | Parameter count |
| `training_tokens` | string | Token count |
| `tokens_per_param` | float | Chinchilla ratio |
| `training_flops` | string | Total FLOPs |
| `training_cost_usd_millions` | float | Estimated training cost |
| `training_duration_days` | int | Wall-clock time |
| `gpu_type` | string | Hardware used |
| `gpu_count` | int | GPUs used |
| `post_training_cost_millions` | float | RLHF/alignment cost |

**Key benchmarks:**
- Chinchilla optimal: 20 tokens/parameter
- Modern practice: 100-200 tokens/parameter (overtrained)
- GPT-4: ~$78-100M training cost, 25k A100s, 90-100 days
- DeepSeek V3+R1: ~$6M total (extreme efficiency)

---

## Directory Structure

```
/home/guilhermesaboia/ai/
├── CLAUDE.md                    # This file
├── training_clusters.json       # Cluster baseline data
├── current_status.html          # Visualization dashboard
├── data/
│   ├── chips.json               # Raw accelerator specs (H100, B200, TPU, etc.)
│   └── manufacturing.json       # CoWoS capacity, HBM supply
├── scripts/
│   ├── sec_fetcher.py           # SEC EDGAR XBRL data fetcher
│   └── epoch_fetcher.py         # Epoch AI training compute fetcher
├── research/
│   └── sources.md               # Data sources, analysts, research methods
└── TODO.md                      # Task backlog
```

---

## Data Updates

When updating data:

1. Search for primary source confirmation
2. Update baseline values with new date
3. Add entry to `verification_notes` explaining change
4. If discrepancy exists between sources, document both

---

## Key Numbers (Jan 2026 Baseline)

| Cluster | Accelerators | Type | Power |
|---------|--------------|------|-------|
| xAI Colossus | 555k | H100/B200 | 2.0 GW |
| AWS Rainier | 500k | Trainium2 | 2.2 GW |
| Stargate (Phase 1) | 100k | H100 | 200 MW |
| Meta | 500k | H100 | 1.0 GW |
| Google TPU | 1.5M | TPU v6e/v7 | 1.5 GW |

**Global AI datacenter power 2028 forecast:** 100+ GW
**Hyperscaler capex 2026:** ~$600B
**Inference:training compute ratio 2028:** 3:1

---

## Sources

Primary sources for this repository:

- SemiAnalysis newsletter (infrastructure deep dives)
- Epoch AI (training compute estimates)
- Company investor calls and SEC filings
- Technical papers (Chinchilla, GPT-4 architecture leaks)
- NVIDIA/Google/AWS product announcements
- Datacenter industry reports (McKinsey, Goldman Sachs, IEA)

---

**Last updated:** 2026-01-09
**Baseline verification status:** Verified (Jan 2026)
