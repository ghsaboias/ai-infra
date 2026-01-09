# Data Sources & Research Methods

Verified access methods for AI infrastructure data. Last tested: 2026-01-09.

---

## Time Granularity

| Source | Granularity | Update Frequency | Best For |
|--------|-------------|------------------|----------|
| SEC 8-K | Same-day | Event-driven | Material events, acquisitions |
| SEC Form 4 | Same-day | Daily | Insider trading signals |
| Epoch AI | Daily | As models release | Model launch tracking |
| TrendForce | Event-driven | Weekly | Manufacturing news |
| SEC 10-Q | Quarterly | 4x/year | Financial snapshots |
| EIA Monthly | Monthly | ~3 week lag | Power generation |
| SEC 10-K | Annual | 1x/year | Full financials, depreciation |
| EIA Annual | Annual | ~10 month lag | Capacity planning |

---

## Access Method Summary

| Source | Direct Fetch | Script | WebSearch | Reliability | Best For |
|--------|--------------|--------|-----------|-------------|----------|
| SEC EDGAR | ❌ 403 | ✅ API | ✅ Works | High | Capex, revenue, depreciation |
| Epoch AI | ✅ CSV | ✅ Script | ✅ Works | Medium | Training compute estimates |
| Company IR | ❌ 403 | ✅ via SEC | ✅ Works | High | Earnings, guidance, GPU counts |
| EIA | ✅ Works | 🔧 TODO | ✅ Works | High | Power grid, generation data |
| TrendForce | ❌ Paywall | ❌ | ✅ Summaries | Medium | Manufacturing capacity |
| SemiAnalysis | ❌ Paywall | ❌ | ✅ Summaries | High | Deep technical analysis |

## Scripts

Reusable scripts in `./scripts/`:

### sec_fetcher.py

Fetches structured XBRL financial data from SEC EDGAR API.

```bash
# List recent filings
python scripts/sec_fetcher.py NVDA

# Get 10-K filings only
python scripts/sec_fetcher.py META 10-K

# Extract key financials (revenue, capex, margins)
python scripts/sec_fetcher.py NVDA financials
python scripts/sec_fetcher.py GOOGL financials
```

**Supported tickers:** NVDA, AMD, INTC, META, GOOGL, MSFT, AMZN, ORCL, TSM

**Output example (NVIDIA FY2025):**
- Revenue: $130.50B
- Gross Profit: $97.86B (75% margin)
- Operating Income: $81.45B
- CapEx: extracted from PP&E changes
- Cash: $8.59B

### epoch_fetcher.py

Fetches AI model training compute data from Epoch AI's public CSV datasets.

```bash
# List recent notable models
python scripts/epoch_fetcher.py

# Top N by training compute
python scripts/epoch_fetcher.py top 15

# Search by model name
python scripts/epoch_fetcher.py search GPT

# Filter by organization
python scripts/epoch_fetcher.py org OpenAI
python scripts/epoch_fetcher.py org Anthropic

# Filter by year
python scripts/epoch_fetcher.py year 2024

# Dataset statistics
python scripts/epoch_fetcher.py stats

# Use different dataset (all, notable, frontier, large_scale)
python scripts/epoch_fetcher.py frontier top 10
```

**Output example (top 5 by compute):**
1. Grok 4 (xAI) - 500e24 FLOP, 3T params
2. GPT-4.5 (OpenAI) - 380e24 FLOP
3. Grok 3 (xAI) - 350e24 FLOP, 3T params
4. GPT-5 (OpenAI) - 66e24 FLOP
5. Llama 4 Behemoth (Meta) - 51.8e24 FLOP, 2T params

---

## 1. SEC Filings (EDGAR)

**Access:** Use `sec_fetcher.py` for structured XBRL data, or WebSearch for filing links

**API endpoint:** `https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json`

**Script usage:**
```bash
python scripts/sec_fetcher.py NVDA financials
```

**Manual search:**
```
[Company] 10-K [year] SEC filing [topic]
[Company] 10-Q [quarter] data center revenue
```

**Extractable fields:**
- Total revenue, segment revenue (Data Center, Gaming, etc.)
- Capex and depreciation schedules
- Useful life of assets (depreciation policy)
- Risk disclosures (supply chain, customer concentration)

**Reliability:** High - audited financials

**Gotchas:**
- PDF binary not parseable via WebFetch
- Numbers often aggregated ("infrastructure" not "AI compute")
- Fiscal year != calendar year (NVIDIA FY ends January)

**Companies with useful 10-Ks:**
- NVIDIA (CIK 1045810)
- AMD (CIK 2488)
- Microsoft (CIK 789019)
- Alphabet/Google (CIK 1652044)
- Meta (CIK 1326801)
- Amazon (CIK 1018724)

---

## 2. Epoch AI

**Access:** Use `epoch_fetcher.py` for direct CSV download

**CSV endpoints:**
- `https://epoch.ai/data/notable_ai_models.csv` (969 models)
- `https://epoch.ai/data/frontier_ai_models.csv`
- `https://epoch.ai/data/large_scale_ai_models.csv`
- `https://epoch.ai/data/all_ai_models.csv`

**Script usage:**
```bash
python scripts/epoch_fetcher.py top 15
python scripts/epoch_fetcher.py org OpenAI
python scripts/epoch_fetcher.py year 2024
```

**Available fields:**
- `Model` - model name
- `Organization` - lab attribution
- `Publication date` - release date
- `Training compute (FLOP)` - primary metric
- `Parameters` - parameter count
- `Domain` - Language, Vision, Games, etc.
- `Training hardware`, `Hardware quantity`, `Training time (hours)`
- `Training compute cost (2023 USD)` - estimated cost

**Reliability:** Medium - estimates based on paper analysis, not verified by labs

**Gotchas:**
- Estimates, not ground truth
- Older models better documented than frontier
- Inference compute not tracked
- Some fields sparse for recent models

---

## 3. Company Investor Relations

**Access:** WebSearch (direct fetch 403s on most company sites)

**What to search:**
```
[Company] earnings [quarter] [year] data center revenue
[Company] capex guidance [year] AI infrastructure
[Company] GPU count AI training cluster
```

**Key IR sources by company:**

| Company | Key Metrics | Fiscal Year |
|---------|-------------|-------------|
| NVIDIA | Data Center revenue, gross margin | Feb-Jan |
| Meta | Capex, GPU counts, power targets | Jan-Dec |
| Microsoft | Intelligent Cloud revenue | Jul-Jun |
| Google | Cloud revenue, TPU mentions | Jan-Dec |
| Amazon | AWS revenue, capex | Jan-Dec |

**Extractable fields:**
- Revenue by segment
- Capex guidance and actuals
- GPU/accelerator counts (rare, Meta most transparent)
- Power capacity targets

**Reliability:** High for financials, Medium for forward guidance

**Gotchas:**
- Earnings call transcripts have color commentary
- Guidance often given as ranges
- GPU counts rarely disclosed precisely

---

## 4. EIA (US Energy Information Administration)

**Access:** API v2 at `https://api.eia.gov/v2/`. DEMO_KEY works, register for production.

**Script:** `eia_fetcher.py`

```bash
python scripts/eia_fetcher.py                # Show routes
python scripts/eia_fetcher.py generation     # US generation by fuel (annual)
python scripts/eia_fetcher.py nuclear        # Nuclear trends
python scripts/eia_fetcher.py capacity       # Generator capacity
python scripts/eia_fetcher.py state TX       # Texas by fuel
```

**Key routes:**
- `/electricity/electric-power-operational-data` — generation by fuel, state, sector
- `/electricity/operating-generator-capacity` — plant-level capacity
- `/electricity/rto` — hourly/daily by balancing authority

**Output example (2024):**
- US total: 4,309 TWh
- Natural gas: 1,870 TWh (43%)
- Nuclear: 782 TWh (18%)
- Wind: 452 TWh (10%)
- Solar: 304 TWh (7%)

**Reliability:** High — official government data

**Gotchas:**
- Datacenter load not broken out (aggregated in commercial/industrial)
- Monthly data ~3 week lag
- 5,000 row limit per request (use pagination)

---

## 5. TSMC / Manufacturing Data

**Access:** WebSearch for TrendForce, analyst reports

**What to search:**
```
TSMC CoWoS capacity [year] wafers per month
TSMC [process node] capacity utilization
HBM3e supply SK Hynix Samsung [year]
```

**Key metrics (Jan 2026 verified):**
- CoWoS 2024: ~35,000 wafers/month
- CoWoS 2025: ~75,000-80,000 wafers/month
- CoWoS 2026 target: 120,000-130,000 wafers/month
- NVIDIA books 50%+ of CoWoS capacity

**Reliability:** Medium - analyst estimates, not TSMC official

**Sources:**
- TrendForce (paywall, summaries via search)
- SemiAnalysis (paywall, summaries via search)
- DigiTimes (Taiwan industry news)

---

## 6. SemiAnalysis

**Access:** Paywall ($1000/year), summaries via WebSearch

**What to search:**
```
SemiAnalysis [topic] [year]
site:semianalysis.com [topic]
```

**Best for:**
- Chip manufacturing deep dives
- Datacenter architecture analysis
- Supply chain bottleneck tracking
- Power and cooling analysis

**Reliability:** High - industry expert analysis

**Gotchas:**
- Full articles paywalled
- Search results give headlines/summaries only
- Data often months ahead of mainstream coverage

---

## 7. Hyperscaler Announcements

**Access:** WebSearch for press releases

**What to search:**
```
[Company] data center announcement [location] [year]
[Company] AI infrastructure investment [year]
[Company] [cluster name] GPU capacity
```

**Recent major announcements (2025-2026):**
- xAI Colossus (Memphis): 200k H100s → 1M+ GPUs
- Meta 2GW datacenter: 1.3M GPUs planned
- Microsoft Stargate: $100B project with OpenAI
- AWS Project Rainier: 500k Trainium2 chips

**Reliability:** Medium - press releases often aspirational

---

## 8. Technical Papers (arXiv)

**Access:** Direct fetch works for abstracts, PDFs need parsing

**What to search:**
```
[Model name] training details infrastructure
site:arxiv.org [model] compute requirements
```

**Extractable fields:**
- Hardware used (GPU type, count)
- Training duration
- FLOPs calculations
- Scaling law experiments

**Reliability:** Medium-High - peer-reviewed or company papers

**Gotchas:**
- Frontier labs often omit infra details
- Academic papers more detailed than industry
- May reference internal codenames

---

## Research Workflow

### For new data points:

1. **Start with WebSearch** - get recent headlines and sources
2. **Verify against SEC filings** - for public companies
3. **Cross-reference 2+ sources** - note discrepancies
4. **Mark confidence level:**
   - `verified: true` - official filings or company announcements
   - `verified: false` - analyst estimates or single source
5. **Record source URL and date** in `verification_notes`

### For updates:

1. **Search for "[topic] 2026"** - find recent coverage
2. **Compare to existing baseline** - note delta
3. **Update baseline_date** when changing values
4. **Add changelog entry** in verification_notes

---

## 9. Citrini Research

**Access:** Substack at [citriniresearch.com](https://www.citriniresearch.com/) — free + paid tiers

**Founder:** James van Geelen (Citrinitas Capital)

**Focus:**
- AI infrastructure, datacenter buildout, power systems
- Thematic equity + on-the-ground field research (site visits)
- Physical infrastructure over semiconductors

**Key thesis:** "Determinant variable through 2027 is power, not GPU availability"

**Notable work:**
- **Stargate Field Trip** — walked Abilene site, documented 8 buildings, "largest industrial investment since WW2"
- **Interconnects 101** — deep dive on AECs, AOCs, retimers, silicon photonics
- **Odd Lots podcast** (Bloomberg) — next phase of AI buildout

**Coverage evolution:**
- 2023: NVDA, SMCI, CLS (GPU servers)
- 2024: CRDO, CIENA (interconnects, optical)
- 2025: Power infrastructure, AMSC (superconductors)

**Reliability:** High - original field research, infrastructure-focused

---

## Top Analysts to Follow

Ranked analysts from Institutional Investor All-America Research Team (2024-2025).

### Semiconductors & Semi-Cap Equipment

| Analyst | Firm | Notes |
|---------|------|-------|
| **Stacy Rasgon** | Bernstein | #1 ranked multiple years. PhD MIT. Gold standard. |
| **Toshiya Hari** | Goldman Sachs | TipRanks #55 of 9,011. Top on INTC, MU. |
| **Mark Lipacis** | Evercore ISI | Recognized in 2025 survey. |
| **CJ Muse** | Cantor Fitzgerald | Former Evercore. AI/memory focus. |
| **Joseph Moore** | Morgan Stanley | 71% accuracy. |
| **Vivek Arya** | Bank of America | Covers NVDA, AMD. Frequently quoted. |

### AI Infrastructure & Datacenter

| Analyst/Source | Affiliation | Notes |
|----------------|-------------|-------|
| **Dylan Patel** | SemiAnalysis | Best independent coverage. $1k/yr. |
| **James van Geelen** | Citrini Research | Field research, power-focused. |
| **New Street Research** | — | Strong on hyperscaler capex. |

### Top Research Firms (II Survey Ranking)

1. **Evercore ISI** — #1 overall for 4 consecutive years
2. **Morgan Stanley**
3. **Goldman Sachs**
4. **Bernstein (AllianceBernstein)**
5. **Bank of America**

**Access notes:**
- Full II rankings require subscription (~$5k/yr)
- Individual analyst reports require Bloomberg Terminal or direct bank relationship
- SemiAnalysis: $1k/yr
- Citrini: Substack free/paid

---

## Source Hierarchy (Convention #11)

When sources conflict, prefer in this order:

1. SEC filings (10-K, 10-Q, 8-K)
2. Company earnings releases
3. Company press announcements
4. Technical papers
5. Analyst reports (SemiAnalysis, TrendForce)
6. News articles

---

## Conflict Resolution (Convention #12)

When sources disagree:

1. Record both values with dates and sources
2. Use most recent official source for baseline
3. Note the discrepancy in `verification_notes`
4. Flag for re-verification if delta is >20%
