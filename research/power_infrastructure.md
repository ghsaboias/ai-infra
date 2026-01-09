# AI Datacenter Power Infrastructure Research

## 1. Power Requirements

### GPU Power Consumption

**Current Generation (2024):**
- **NVIDIA H100**: 700W TDP per GPU
- **NVIDIA H200**: 700-750W TDP per GPU
- **NVIDIA B200 (Blackwell)**: 1,000W TDP per GPU
- **NVIDIA GB200 NVL72**: 1,200W per GPU in 72-GPU rack configuration

**Historical Context:**
- V100 (2017): 250-300W
- A100 (2020): 300-400W
- H100 (2023): 700W
- B200 (2024): 1,000W
- Trend: Power consumption has more than tripled in 7 years

**Future Projections:**
- 2025-2026: Next-generation chips expected at 1,400W+ per chip
- 2027: NVIDIA "Kyber" system with 576 GPUs requiring 600 kW per rack
- 2028: NVIDIA Rubin Ultra projected to break 1 MW barrier per rack

### Rack Density Trends

**Traditional vs AI Infrastructure:**
- Traditional CPU racks: 10-17 kW per rack
- Current AI GPU racks: 50-100 kW per rack
- Average today: ~15 kW/rack
- AI workload requirement: 60-120 kW/rack

**Specific Examples:**
- NVIDIA GB300 NVL72: 142 kW per rack (72 GPUs)
- Future NVIDIA Kyber (2027): 600 kW per rack (576 GPUs) - equivalent to power for 500 US homes
- Blackwell Ultra/Rubin (2026-2028): 250-900 kW per rack

### Power Requirements per 10,000 GPUs

**Based on Current Generation:**
- **H100 GPUs (700W each):** ~7 MW critical IT power for 10,000 GPUs
- **B200 GPUs (1,000W each):** ~10 MW critical IT power for 10,000 GPUs
- **Next-gen (1,400W each):** ~14 MW critical IT power for 10,000 GPUs

**Real-World Example:**
- 20,480 GPUs at 1,389W each = 28.4 MW critical IT power
- Scales to approximately **14 MW per 10,000 GPUs** for high-end configurations

**Large Deployments:**
- CoreWeave Plano, Texas facility: 30,000-40,000 GPUs with 50 MW critical IT power
- Google/Microsoft/OpenAI: Plans for **gigawatt-class training clusters** (1,000+ MW)

**Training Power Examples:**
- NVIDIA: 2,000 Grace Blackwell chips training large model = 4 MW for 90 days
- Previous gen equivalent: 8,000 chips = 15 MW for same workload
- Efficiency improving, but absolute scale increasing dramatically

## 2. Cooling Systems

### Air vs Liquid Cooling Comparison

**Power Usage Effectiveness (PUE):**
- **Air cooling**: PUE 1.4-1.6 (typical)
- **Liquid cooling**: PUE <1.2 (consistently below)
- **Best-in-class liquid**: PUE 1.1 (Lenovo ThinkSystem SR780a with Neptune liquid cooling)
- **Efficiency gain**: Up to 45% improvement with liquid cooling

**Infrastructure Costs:**
- **Air cooling**: $1.5-2M per MW infrastructure
- **Liquid cooling**: $3-4M per MW infrastructure
- **Key tradeoff**: Liquid uses 60% less floor space despite higher upfront cost

**Operational Costs:**
- Energy savings: 10-21% with liquid cooling
- Cooling cost reduction: 40%
- Reliability improvement: 8x better
- Annual energy savings: $3-7M per 10 MW facility (at $0.10/kWh)
- Total energy consumption reduction: Up to 30%

### Market Transition

**Current State (2024):**
- Liquid cooling held **46% of market share** in 2024
- Legacy air cooling still common in existing facilities
- New AI builds defaulting to liquid beyond 40 kW/rack
- **Mandatory** for racks >140 kW

**Market Growth:**
- 2024 market: $4.9 billion
- 2030 projection: $21.3 billion
- CAGR: 27.6%
- By 2027: >50% of new hyperscale capacity will be liquid cooled
- By 2028: 15 GW of additional liquid-cooled capacity globally for AI workloads

**GPU-Specific Requirements:**
- NVIDIA H100 SXM5 (700W): Requires liquid cooling for optimal performance
- NVIDIA H200: Same 700W envelope, liquid cooling standard
- B200 and beyond: Liquid cooling mandatory

### Regulatory Drivers

**Regional Requirements:**
- **European Union**: PUE <1.3 required by 2030
- **Singapore**: New datacenters must achieve PUE <1.2
- **California**: Title 24 efficiency standards beginning 2025

## 3. Grid Constraints and Interconnection Queues

### Demand Growth Projections

**US Market:**
- 2024: 50.5 GW datacenter grid demand
- 2025: 61.8 GW (22% increase)
- 2026: 75.8 GW
- 2028: 108 GW
- 2030: 134.4 GW (nearly triple 2025 levels)
- Global 2030: 156 GW (McKinsey estimate, 3.5x growth from 2025)

### Interconnection Queue Crisis

**Scale of Backlog:**
- **Texas (CenterPoint Energy)**: 700% increase in large load requests (1 GW → 8 GW from late 2023 to late 2024)
- **AEP (American Electric Power)**: 24 GW customer commitments by 2030, including 18 GW from datacenters
  - Raw interconnection queue: 190 GW
  - Would be **5x their current system size**
- **Ohio Power**: 36 sites requesting 13 GW (down from 30 GW after new tariff requirements)
- **ComEd, PPL, Oncor**: Datacenter applications exceed their historical maximum peak demand

**Regional Hotspots:**
- **Northern Virginia**: 12.1 GW projected for 2025 (up from 9.3 GW in 2024)
- **Texas**: 9.7 GW projected for 2025 (up from <8 GW in 2024)

### Timeline Delays

**Interconnection Wait Times:**
- Northern Virginia: **7-year delays** reported for some developers
- Most severe through 2028-2029, when supply begins catching up
- PJM fast-tracking shows most new gas capacity won't be online before 2029

### Grid Curtailment Crisis

**2024 Records:**
- Four of seven ISOs set annual curtailment records: CAISO, ERCOT, PJM, SPP
- SPP wind curtailment: **Sixfold increase from 2020 to 2024**

### Regulatory Response

**Federal Actions:**
- **October 23, 2025**: DOE directed FERC to "rapidly accelerate interconnection of large loads"
- **FERC Order 2023** (2023, affirmed 2024): Replaced serial queue with "first-ready, first-served" cluster model
  - Stricter site control requirements
  - Higher deposits
  - Withdrawal penalties

**State Actions:**
- **Texas (PUCT, May 2025)**: Approved updated Large Load Interconnection Study (LLIS) with specific requirements
- **Ohio**: New tariffs require datacenter customers responsible for 85% of subscribed energy use

### Infrastructure Investment Response

**Transmission & Distribution:**
- Planned US transmission projects: **25% increase from 2024**
- Utility combined capex 2025: **$84.9 billion**
- **ERCOT**: Development pipeline quintupled in 13 months to 2,400+ miles
  - 197 GW of wind/solar/battery in development
  - 28 GW natural gas to support renewables

## 4. Nuclear and Renewable Energy Deals

### Microsoft-Constellation Energy Deal

**Deal Structure:**
- **Announced**: September 2024
- **Duration**: 20-year power purchase agreement
- **Capacity**: 835 MW
- **Facility**: Three Mile Island Unit 1 reactor restart (renamed Crane Clean Energy Center)
- **Timeline**: Expected online by **2028**
- **Cost**: $1.6 billion for reactor restart (Constellation seeking federal loan guarantee)
- **Status**: First open hearing with Nuclear Regulatory Commission completed; 3-year timeline to commercial operation proposed

### Amazon-Talen Energy Deal

**Initial Deal:**
- **Announced**: March 2024
- **Capacity**: 1.9 GW through 2042
- **Facility**: Susquehanna nuclear plant, Pennsylvania
- **Purpose**: Power new and existing datacenters
- **Status**: **REJECTED** - FERC denied grid interconnection permit twice in November 2024, creating major regulatory uncertainty

**Additional Amazon Nuclear Investments:**
- **X-energy SMR**: $500 million investment in 320-MW SMR project in Washington state
- **Energy Northwest**: Partnership with utility consortium, early 2030s target
- **Virginia (Dominion Energy)**: Exploring SMR project
- **Pennsylvania (with Talen)**: Planning small modular reactors

### Google Nuclear Investments

**Kairos Power Agreement:**
- **Announced**: October 2024
- **Capacity**: 500 MW from small modular reactors (SMRs)
- **Timeline**: First delivery by **2030**, full deployment 2030-2035
- **Scale**: 6-7 SMR units

**Elementl Power Investment:**
- **Announced**: May 2025
- **Commitment**: Early-stage capital for 3 US reactor sites
- **Capacity**: **1.8 GW total**

### Meta's Nuclear Plans

Details not specified in search results, but confirmed as active participant in nuclear datacenter power strategy.

### Why Nuclear for Datacenters?

**Key Drivers:**
1. **Grid strain**: Electricity infrastructure can't keep pace with AI workload growth
2. **Carbon neutrality**: Tech giants need zero-carbon power to hit climate goals
3. **Baseload power**: Nuclear provides 24/7 reliability unlike intermittent renewables
4. **Scale**: Single reactors provide hundreds of MW continuously

**Context:**
- Datacenters consumed 1.5% of global electricity in 2024 (growing 12% annually)
- 2030 projection: **945 terawatt-hours** (equivalent to Japan's entire electricity consumption)

## 5. Geographic Hotspots

### Northern Virginia ("Data Center Valley")

**Scale:**
- **Global leader**: 13% of world's datacenter capacity
- **Current demand**: 4,140 MW electricity requirement (December 2024)
- **2024-2025 growth**: 523 MW added capacity
- **Leasing**: 521.9 MW net absorption (Q1 2024-Q1 2025)
- **Vacancy rate**: 0.76% (exceptionally low)
- **Economic impact**: $9.1B annually to state economy
- **Facilities**: 300+ datacenters

**Power Constraints:**
- 2024 grid power: 9.3 GW
- 2025 projected: **12.1 GW**
- Dominion Energy connected 15 datacenters (933 MW) in 2023, 15 more expected in 2024
- Developers facing **7-year delays**
- Dominion transmission upgrades expected to enhance capacity by 2026

**Market Response:**
- Expansion to nearby cities due to power shortages
- Exploring nuclear solutions and innovative energy approaches

### Texas

**Scale:**
- 2024 grid power: <8 GW
- 2025 projected: **9.7 GW**
- Led by crypto-mining and leased projects

**Key Markets:**
- **Dallas-Fort Worth**: Leading US in leasing activity (early 2025)
  - Strong demand
  - Affordable power
  - National frontrunner positioning

**Advantages:**
- ERCOT grid access
- Renewable energy dominance
- Vast land availability (especially rural regions)
- Central location

**Major Projects:**
- **CoreWeave, Plano**: $1.6B investment for 30,000-40,000 GPUs with 50 MW critical IT power

**Grid Development:**
- Interconnection requests: 700% increase (1 GW → 8 GW, late 2023 to late 2024)
- Development pipeline: Nearly quintupled in 13 months to 2,400+ miles
- 197 GW wind/solar/battery in development
- 28 GW natural gas support capacity

### Ohio

**Advantages:**
- Central location
- Reliable power grid
- Skilled workforce
- Favorable policies

**Key Developments:**
- **Amazon Web Services (AWS)**: Expansion in New Albany
- **Interconnection requests**: 36 sites totaling 13 GW (down from 30+ GW after new tariff requirements)

**Regulatory Framework:**
- New datacenter-specific tariffs
- Customers responsible for 85% of subscribed energy use
- Protects households from datacenter grid infrastructure costs

**Regional Coverage (AEP):**
- AEP serves Ohio, Virginia, Texas, Kentucky, Tennessee
- Service requests totaling **up to 15 GW**
- Datacenters major demand driver

### International Context

**Global Markets:**
- Total under-construction capacity (primary markets, H1 2025): **5,242.5 MW**
- Preleasing activity: 74.3% of under-construction capacity committed
- Cloud and AI providers driving demand

**Constraints:**
- As of June 2025: **36 projects representing $162 billion** in investment either blocked or significantly delayed
- Power availability primary constraint
- Equipment lead times secondary constraint
- Local opposition tertiary constraint

## 6. Build Timelines

### Overall Development Timeline

**Full Lifecycle (Site Selection → Operational):**
- **Mid-sized datacenters**: 18-30 months after permits
- **Hyperscale facilities**: 24-36 months after permits
- **Complex AI facilities**: 24-36+ months (potentially longer with grid constraints)

**Pre-Construction Can Add:**
- 1-2+ years for planning, permits, environmental review
- Total from site selection: **2.5-5 years** realistic for hyperscale

### Phase-by-Phase Breakdown

**1. Pre-Construction/Planning Phase: 6-24+ months**
- Site selection
- Design creation
- Land-use approvals
- Environmental assessments
- Interconnection studies (major bottleneck)
- Noise and generator reviews
- Community consultations
- Zoning amendments: Can take months
- Environmental review: Can stretch into second year
- Utility commitments: May delay if system upgrades required

**2. Permitting: 6-24 months**
- Varies significantly by jurisdiction
- Local regulations complexity major factor
- Utility approval processes

**3. Construction: 12-24 months**
- **Modular datacenters**: 6-12 months
- **Hyperscale datacenters**: 18-24 months
- **Complex AI facilities**: 24-36 months
- **Compressed schedules**: Some achieving 12-18 months (high risk)

**4. Commissioning: 2-6 months**
- Verify construction vs design
- Documentation (manuals, maintenance plans, as-built drawings)
- Operations staff training
- Formal handover

### Critical Component Lead Times

**Long-Lead Equipment (12-18+ months):**
- Massive generators
- Custom-built switchgear
- Large-capacity chillers
- Specialized UPS units

**Impact:**
- Not off-the-shelf items
- Must be ordered early in process
- Can extend overall timeline significantly

### 2024-2026 Market Context

**Construction Challenges:**
- **Labor constraints**: Construction demand at new highs in 2024
- **Emphasis**: Speedy and efficient construction
- **Solutions**:
  - Prefabrication
  - Sustainable building materials
  - Innovative cooling methods

**Project Management Requirements:**
- Experience in complex MEP coordination
- BIM (Building Information Modeling) expertise
- Infrastructure development background

**Delay Factors (Ranked by Impact):**
1. Permitting delays
2. Utility interconnection delays
3. Design changes
4. Equipment lead times
5. Labor availability

### Cost Context

**Investment Scale:**
- **Modular/edge facilities**: $5M-$25M
- **Hyperscale builds**: $200M-$500M
- **AI-optimized campuses**: >$1 billion
- **Per-megawatt cost**: $7M-$12M average
- **Hyperscale campuses**: Up to $20B total investment
- **Typical project range**: $500M-$2B

**2026 Market Scale:**
- Global hyperscale pipeline: **770 future facilities**
- Total hyperscale capacity expected to **double in just over 12 quarters**
- Largest operators (AWS, Microsoft, Google, Meta, Oracle, Alibaba) projected capex: **>$600 billion in 2026**

### Geographic Variation

**Faster Markets:**
- Rural Texas (ERCOT grid, renewable access, land availability)
- Locations with existing grid capacity

**Slower Markets:**
- Northern Virginia (7-year delays reported)
- Markets requiring significant grid upgrades
- Locations with limited renewable energy availability
- High local opposition areas

## Key Takeaways

1. **Power density is exploding**: From 700W (H100) to 1,000W (B200) to projected 1,400W+ per GPU, with entire racks approaching 1 MW by 2028.

2. **10K GPUs ≈ 10-14 MW**: Current generation AI clusters of 10,000 GPUs require approximately 10-14 MW of critical IT power, not including cooling overhead.

3. **Liquid cooling is now standard**: For AI workloads above 40 kW/rack, liquid cooling is economically superior despite 2x upfront costs, with 40% ongoing cooling cost savings and PUE <1.2 vs 1.4-1.6 for air.

4. **Grid is the bottleneck**: US datacenter demand growing from 61.8 GW (2025) to 134.4 GW (2030), but interconnection queues have 700% increases and 7-year delays in hot markets.

5. **Nuclear is back**: Microsoft (835 MW), Amazon (1.9 GW), and Google (2.3 GW) have committed billions to nuclear power, both restarts and new SMRs, with first deliveries 2028-2030.

6. **Virginia-Texas-Ohio dominate**: Northern Virginia (12.1 GW), Texas (9.7 GW), and Ohio (13 GW in requests) are US epicenters, but Virginia faces severe grid constraints.

7. **3-5 years to operational**: Realistic timeline from site selection to operational datacenter is 2.5-5 years for hyperscale, with 1-2 years in pre-construction/permitting and 1.5-3 years construction/commissioning.

8. **Gigawatt-scale training clusters coming**: Google and Microsoft have plans for >1,000 MW training clusters, requiring unprecedented power infrastructure.

---

## Sources

### Power Requirements
- [NVIDIA HGX Platform: Data Center Physical Requirements Guide | IntuitionLabs](https://intuitionlabs.ai/articles/nvidia-hgx-data-center-requirements)
- [Nvidia's B200 GPU Revealed: Power Consumption Reaches 1000W | FiberMall](https://www.fibermall.com/news/nvidia-b200-gpu-revealed.htm)
- [NVIDIA H100 Power Consumption Guide | TRG Datacenters](https://www.trgdatacenters.com/resource/nvidia-h100-power-consumption/)
- [How Much Power Would a Data Center with 30,000 GPUs Consume in a year? - Aterio](https://www.aterio.io/blog/how-much-power-would-a-data-center-with-30-000-gpus-consume-in-a-year)
- [Nvidia's H100 GPUs will consume more power than some countries | Tom's Hardware](https://www.tomshardware.com/tech-industry/nvidias-h100-gpus-will-consume-more-power-than-some-countries-each-gpu-consumes-700w-of-power-35-million-are-expected-to-be-sold-in-the-coming-year)

### Rack Density
- [As generative AI asks for more power, data centers seek more reliable, cleaner energy solutions | Deloitte](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2025/genai-power-consumption-creates-need-for-more-sustainable-data-centers.html)
- [What Are the Power Requirements for AI Data Centers? | Hanwha](https://www.hanwhadatacenters.com/blog/what-are-the-power-requirements-for-ai-data-centers/)
- [The 1 MW AI IT rack is coming, and it needs 800 VDC power - Schneider Electric](https://blog.se.com/datacenter/2025/10/16/the-1-mw-ai-it-rack-is-coming-and-it-needs-800-vdc-power/)
- [1,000 homes of power in a filing cabinet - rising power density disrupts AI infrastructure | Goldman Sachs](https://www.goldmansachs.com/insights/articles/rising-power-density-disrupts-ai-infrastructure)
- [AI Datacenter Energy Dilemma - Race for AI Datacenter Space | SemiAnalysis](https://newsletter.semianalysis.com/p/ai-datacenter-energy-dilemma-race)

### Cooling Systems
- [Why Liquid Cooling Is the New Standard for Data Centers in 2025 | DataCenters.com](https://www.datacenters.com/news/why-liquid-cooling-is-becoming-the-data-center-standard)
- [The data center cooling state of play (2025) | Tom's Hardware](https://www.tomshardware.com/pc-components/cooling/the-data-center-cooling-state-of-play-2025-liquid-cooling-is-on-the-rise-thermal-density-demands-skyrocket-in-ai-data-centers-and-tsmc-leads-with-direct-to-silicon-solutions)
- [Liquid vs Air Cooling: 50kW GPU Rack Guide 2025 | Introl](https://introl.com/blog/liquid-cooling-gpu-data-centers-50kw-thermal-limits-guide)
- [Liquid cooling: a cool approach for AI | HPE](https://www.hpe.com/us/en/newsroom/blog-post/2024/08/liquid-cooling-a-cool-approach-for-ai.html)
- [The cost impact of AI data center design, build and operations | Vertiv](https://www.vertiv.com/en-us/about/news-and-insights/articles/educational-articles/the-cost-impact-of-ai-data-center-design-build-and-operations/)

### Grid Constraints
- [Why Does It Take So Long to Connect a Data Center to the Grid? | Camus Energy](https://www.camus.energy/blog/why-does-it-take-so-long-to-connect-a-data-center-to-the-grid)
- [Grid congestion remains key issue as data center load growth stresses system | S&P Global](https://www.spglobal.com/market-intelligence/en/news-insights/research/2025/10/grid-congestion-remains-key-issue-as-data-center-load-growth-stresses-system)
- [Power-First Data Centers in 2025: How Grid Constraints Are Repricing Land, Leases, and Revenue | LandGate](https://www.landgate.com/news/power-first-data-centers-in-2025-how-grid-constraints-are-repricing-land-leases-and-revenue)
- [Data center grid-power demand to rise 22% in 2025, nearly triple by 2030 | S&P Global](https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/101425-data-center-grid-power-demand-to-rise-22-in-2025-nearly-triple-by-2030)
- [Part 4: How Interconnection Queues Are Stalling Data Center Growth | LandValues](https://landvalues.acres.com/part-4-interconnection-queues-stalling-data-center-growth)
- [DOE directs FERC to accelerate interconnection of data centers | White & Case](https://www.whitecase.com/insight-alert/doe-directs-ferc-accelerate-interconnection-data-centers)

### Nuclear/Renewable Deals
- [Amazon, Google, Meta and Microsoft go nuclear | Trellis](https://trellis.net/article/amazon-google-meta-and-microsoft-go-nuclear/)
- [Data center owners turn to nuclear as potential electricity source - EIA](https://www.eia.gov/todayinenergy/detail.php?id=63304)
- [Data Center Nuclear Power Update: Microsoft, Constellation, AWS, Talen, Meta | Data Center Frontier](https://www.datacenterfrontier.com/energy/article/55239739/data-center-nuclear-power-update-microsoft-constellation-aws-talen-meta)
- [Constellation Energy, Microsoft ink nuclear power pact for AI data center | Constellation Research](https://www.constellationr.com/blog-news/insights/constellation-energy-microsoft-ink-nuclear-power-pact-ai-data-center)
- [Big Tech is the nuclear industry's new best friend | Fortune](https://fortune.com/2024/11/21/tech-nuclear-energy-google-microsoft-amazon-ai/)
- [Feds deal blow to dream of data centers connected to nuclear plants | Canary Media](https://www.canarymedia.com/articles/nuclear/feds-deal-blow-to-dream-of-data-centers-connected-to-nuclear-plants)

### Geographic Hotspots
- [JLARC | Data Centers in Virginia](https://jlarc.virginia.gov/landing-2024-data-centers-in-virginia.asp)
- [Global Data Center Trends 2025 | CBRE](https://www.cbre.com/insights/reports/global-data-center-trends-2025)
- [Dominion connected 15 data centers totaling 933MW in Virginia in 2023 | DCD](https://www.datacenterdynamics.com/en/news/dominion-connected-15-data-centers-totaling-933mw-in-virginia-in-2023-15-more-expected-in-2024/)
- [Emerging Markets for Data Center Development in 2025 | LandValues](https://landvalues.acres.com/emerging-markets-for-data-center-development-in-2025)
- [North America Data Center Trends H1 2025 | CBRE](https://www.cbre.com/insights/reports/north-america-data-center-trends-h1-2025)

### Build Timelines
- [Data Center Construction: Costs, Timeline, and Delivery Steps | Mastt](https://www.mastt.com/guide/data-center-construction)
- [The Hidden Timeline of Data Center Builds | LVI Associates](https://www.lviassociates.com/en-us/industry-insights/hiring-advice/the-hidden-timeline-of-data-center-builds)
- [How Long Does It Take to Develop a Data Center? | Avisen Legal](https://www.avisenlegal.com/how-long-does-it-take-to-develop-a-data-center-a-step-by-step-timeline/)
- [From Permit to Power-On: How Data Centers Actually Get Built | Global Data Center Hub](https://www.globaldatacenterhub.com/p/from-permit-to-power-on-how-data)
- [Data Center Construction Scheduling | StruxHub](https://struxhub.com/blog/hyperscale-data-centers-optimizing-multi-tier-construction-scheduling-for-seamless-project-execution/)
- [2025's Biggest Data Center Construction Stories | Data Center Knowledge](https://www.datacenterknowledge.com/data-center-construction/2025-s-biggest-data-center-construction-stories-a-year-in-review)
