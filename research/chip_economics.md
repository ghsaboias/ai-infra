# AI Chip Economics: A Comprehensive Analysis (2025-2026)

*Last updated: January 9, 2026*

---

## Table of Contents

1. [Chip Costs](#1-chip-costs)
2. [Gross Margins](#2-gross-margins)
3. [Supply/Demand Dynamics](#3-supplydemand-dynamics)
4. [TCO Breakdown](#4-tco-breakdown)
5. [Depreciation & Useful Life](#5-depreciation--useful-life)
6. [Cloud Pricing](#6-cloud-pricing)
7. [References](#references)

---

## 1. Chip Costs

### NVIDIA GPUs

#### H100 (Current Generation)
- **Unit cost**: $25,000-$30,000 per GPU
- **80GB PCIe variant**: $30,970.79
- **8×H100 server board**: $216,000
- **Secondary market pricing**: $30,000-$35,000 (premium PCIe units can exceed $40,000)
- **OEM bulk orders**: $22,000-$24,000 per unit (Dell, Supermicro contracts with 4+ GPUs)
- **Export restrictions**: Peak pricing reached $120,000 in restricted regions due to stockpiling and grey markets

**Sources**: [NVIDIA H100 Price Guide 2026](https://docs.jarvislabs.ai/blog/h100-price), [NVIDIA AI GPU Pricing Guide](https://intuitionlabs.ai/articles/nvidia-ai-gpu-pricing-guide), [CyFuture H100 Pricing](https://cyfuture.cloud/kb/gpu/nvidia-h100-price-per-gpu-2025-updated-cost-breakdown)

#### H200 (Enhanced Memory)
- **Unit cost**: $30,000-$40,000 per GPU (15-20% premium over H100)
- **4-GPU SXM board**: ~$175,000
- **8-GPU SXM board**: $308,000-$315,000
- **Performance improvement**: 192GB HBM3e (vs 80GB H100), 8TB/s memory bandwidth (2x Hopper)

**Sources**: [NVIDIA H200 Price Guide 2026](https://docs.jarvislabs.ai/blog/h200-price), [TRG H200 Guide](https://www.trgdatacenters.com/resource/nvidia-h200-price-guide/), [CyFuture H200](https://cyfuture.cloud/kb/gpu/nvidia-h200-price-guide-costs-specs-and-2025-updates)

#### B200 (Blackwell Architecture - 2025/2026)
- **8-GPU DGX system**: $400,000-$500,000
- **Performance**: 20 PFLOPS FP4 (5x H100 inference throughput), 192GB HBM3e
- **Pricing trend**: Each new generation commands 20-30% premium over predecessor

**Sources**: [Modal B200 Pricing](https://modal.com/blog/nvidia-b200-pricing)

#### Pricing Pressures
- **Memory costs**: DRAM/HBM prices doubled in 2025, putting inflationary pressure on all GPUs
- **AMD forecast**: 10% across-the-board GPU price hike in 2026 due to memory constraints
- **Medium-term projection**: H100 prices may drop 10-20% when B200 becomes widely available (2026)

**Sources**: [IntuitionLabs Pricing Guide](https://intuitionlabs.ai/articles/nvidia-ai-gpu-pricing-guide)

### AMD GPUs

#### MI300X
- **Unit cost**: $10,000-$15,000
  - Microsoft pays ~$10,000 per unit (volume contract)
  - Other customers pay ~$15,000
- **Cost advantage**: 2.5-4x cheaper than NVIDIA H100
- **Memory advantage**: 192GB HBM3 (2.4x H100's 80GB)
- **Performance**: Competitive for specific workloads (Llama3 405B, DeepSeekv3 670B), lags on H200 comparisons

**Sources**: [Tom's Hardware AMD vs NVIDIA](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-h100-ai-gpus-cost-up-to-four-times-more-than-amds-competing-mi300x-amds-chips-cost-dollar10-to-dollar15k-apiece-nvidias-h100-has-peaked-beyond-dollar40000), [MI300X vs H100 Comparison](https://www.clarifai.com/blog/mi300x-vs-h100)

### AWS Trainium2
- **Per-chip cost**: Not publicly disclosed
- **Cloud pricing**: Starting under $1.50/hour
- **Performance**: 4x first-generation Trainium
- **Cost advantage**: 30-40% better price-performance than GPU-based P5e/P5en instances
- **Architecture**: Dual compute chiplets + 4 HBM3e stacks, CoWoS packaging, 5nm process

**Note**: SemiAnalysis maintains private cost models covering compute chiplet, HBM stack, and packaging costs, but these are not publicly available.

**Sources**: [AWS Trainium](https://aws.amazon.com/ai/machine-learning/trainium/), [SemiAnalysis Trainium2](https://newsletter.semianalysis.com/p/amazons-ai-self-sufficiency-trainium2-architecture-networking), [Medium AWS Chips](https://medium.com/@cli_87015/aws-built-its-own-ai-chips-and-what-that-means-for-pricing-749ffcb3bf43)

### Google TPUs

#### Cloud Pricing (no public per-chip costs)
- **TPU v4**: $3.22/chip/hour
- **TPU v5e** (cost-efficient): $1.20/chip/hour
  - 8-chip configuration: ~$11/hour
  - Up to 393 trillion int8 ops/second
  - 2.5x throughput per dollar vs TPU v4
- **TPU v5p** (high-performance): $4.20/chip/hour
  - 459 teraFLOPS (bfloat16) or 918 teraOPS (Int8)
  - 95GB HBM3, 2.76TB/s memory bandwidth
  - 2.8x faster training than TPU v4 for large LLMs
  - 8,960-chip pods at 4,800 Gbps/chip interconnect

**Sources**: [Google TPU Pricing](https://cloud.google.com/tpu/pricing), [TPU v5p Blog](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer), [SemiAnalysis TPU v5e](https://newsletter.semianalysis.com/p/tpuv5e-the-new-benchmark-in-cost)

---

## 2. Gross Margins

### NVIDIA Data Center Margins

NVIDIA maintains **software-like gross margins** despite being a hardware vendor:

#### Recent Financial Performance
| Period | Revenue | Gross Margin (GAAP) | Gross Margin (Non-GAAP) | Data Center Revenue |
|--------|---------|---------------------|-------------------------|---------------------|
| **FY2024** (full year) | - | 72.7% | 73.8% | - |
| **Q1 FY2025** (Apr 2024) | $26.0B | - | - | $22.6B (↑427% YoY) |
| **Q3 FY2025** (Oct 2024) | $35.1B | - | - | $30.8B (↑112% YoY) |
| **Q2 FY2026** (Jul 2025) | $46.7B | 72.4% | 72.7% | Blackwell ↑17% QoQ |
| **Q3 FY2026** (Oct 2025) | $57.0B | 73.4% | 73.6% | - |
| **Q4 FY2026** (outlook) | $65.0B | 74.8% (expected) | 75.0% (expected) | - |

**Data center dominance**: 87% of total revenue in Q4 2024

**Sources**: [NVIDIA Q3 FY2026 Earnings](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2026), [NVIDIA Q2 FY2026 Earnings](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2026), [ElectroIQ Statistics](https://electroiq.com/stats/nvidia-statistics/)

### Why Are Margins So High?

#### 1. Premium Pricing Power (100-300% Premium)
- **Hopper chips**: $30,000-$40,000 vs competitors
- **Supply-demand imbalance**: Orders backlogged, "insane" demand (CEO Jensen Huang)
- **Laws of supply/demand**: Prices rise when demand >> supply

**Sources**: [VT Markets NVDA Analysis](https://www.vtmarkets.com/discover/nvidia-stock-price-2025-complete-nvda-analysis-chart-forecast/), [Motley Fool Analysis](https://www.fool.com/investing/2024/10/27/say-goodbye-nvidia-biggest-competitive-edge-2025/)

#### 2. CUDA Software Moat
- **20-year ecosystem**: De facto operating system for AI
- **Developer lock-in**:
  - 4+ million developers use CUDA (as of 2025)
  - 40+ million CUDA Toolkit downloads
  - Migration costs enormous (workflows, codebases, talent)
- **Software revenue**: AI Enterprise licensing at 80%+ margins

**Sources**: [Macronet NVIDIA Analysis](https://macronetservices.com/nvidia-strategic-analysis-ai-ecosystem-executives/), [Klover AI Strategy](https://www.klover.ai/nvidia-ai-strategy-analysis-sustained-dominance-ai/)

#### 3. Dominant Market Position
- **88% market share** in high-performance GPU
- **94% market share** in AI GPUs (Q2 2025)

**Sources**: [Mirantis GPU Utilization](https://www.mirantis.com/blog/improving-gpu-utilization-strategies-and-best-practices/)

#### 4. R&D Efficiency Across Verticals
- **Cross-market leverage**: Same R&D generates GPUs for data centers, AI, gaming, automotive
- **Premium pricing per vertical**: Extract value from each domain separately

**Sources**: [Hacker News Discussion](https://news.ycombinator.com/item?id=16274949)

### Competitor Comparison
- **NVIDIA**: 73-76% gross margin (FY2025-2026)
- **Intel**: ~35% gross margin
- **AMD**: ~49% gross margin

### Future Margin Outlook
- **Most analysts**: Expect moderation to 65-70% by 2027 as competition intensifies
- **Risk factors**:
  - Increased AI-GPU availability in 2025 reducing pricing power
  - Export controls ($4.5B H200 impairment in early 2025)
  - Competition from AMD, custom chips (AWS Trainium, Google TPU)

**Sources**: [GuruFocus NVDA Margins](https://www.gurufocus.com/term/gross-margin/NVDA), [Nasdaq Opinion](https://www.nasdaq.com/articles/opinion-say-goodbye-nvidias-biggest-competitive-edge-2025)

---

## 3. Supply/Demand Dynamics

### Lead Times & Allocation

#### 2023: Extreme Scarcity
- **Wait times**: 8-12 months
- **Secondary market**: Premium pricing, grey markets
- **Export controls**: Stockpiling in restricted regions

**Sources**: [IntuitionLabs Timeline](https://intuitionlabs.ai/articles/nvidia-ai-gpu-pricing-guide)

#### 2024-2025: Improving But Still Tight
- **Direct orders**: 4-8 month lead times (some cases)
- **Enterprise hardware**: Average 5-6 month lead time
- **Urgent deployment**: Cloud GPU instances with instant availability preferred
- **Current status**: Availability improved substantially, but demand remains high as AI adoption accelerates

**Sources**: [GMI Cloud H100](https://www.gmicloud.ai/blog/nvidia-h100-gpu-pricing-2025-rent-vs-buy-cost-analysis), [Jarvislabs H100 Guide](https://docs.jarvislabs.ai/blog/h100-price), [CyFuture H100 Availability](https://cyfuture.cloud/kb/gpu/nvidia-h100-gpu-specs-price-and-2025-market-availability)

### Secondary Market Dynamics

#### Pricing Trends
- **Used H100s**: $30,000-$40,000 (depending on warranty and condition)
- **Premium units**: Can exceed $40,000
- **Resale demand**: Strong due to scarcity and warranty considerations

#### Market Liquidity (2025)
- **CoreWeave CEO**: "Nvidia A100 chips (announced 2020) all fully booked"
- **H100 remarketing**: Batch became available after contract expiry, immediately rebooked at **95% of original price**
- **Infrastructure value retention**: All data points suggest GPUs retain value over time

**Sources**: [Silicon Data Market Analysis](https://www.silicondata.com/blog/h100-rental-price-over-time-2023-to-2025-a-complete-market-analysis), [CNBC Depreciation](https://www.cnbc.com/2025/11/14/ai-gpu-depreciation-coreweave-nvidia-michael-burry.html)

### Allocation Priorities
- **OEMs and cloud providers**: Prioritize large enterprise customers
- **Bulk contracts**: Better pricing and allocation for 4+ GPU orders
- **Tight supply**: Despite easing semiconductor shortages, AI workload demand keeps H100 in tight supply

**Sources**: [CyFuture H100 2025](https://cyfuture.cloud/kb/gpu/nvidia-h100-gpu-price-2025-update-with-availability-check)

---

## 4. TCO Breakdown

### Overall TCO Multiplier
**Total cost of ownership is 3-4x the initial purchase price over 3 years.**

Initial purchase typically accounts for only **~50% of total expenses** over system useful life.

**Sources**: [VerticalData TCO](https://verticaldata.io/the-hidden-economics-of-ai-hardware-total-cost-of-ownership-beyond-the-purchase-price/), [Ansys TCO](https://www.ansys.com/blog/understanding-total-cost-ownership-hpc-ai-systems)

### Component Breakdown

#### 1. Hardware & Infrastructure (40-60% of total AI project costs)
- **High-end GPUs**: $10,000-$100,000+ each
- **H100 example**: $25,000-$30,000 purchase + 20-40% for power/cooling/maintenance unless utilization stays high

**Sources**: [Xenoss Enterprise AI TCO](https://xenoss.io/blog/total-cost-of-ownership-for-enterprise-ai), [Exxact Deployment Costs](https://www.exxactcorp.com/blog/hpc/the-costs-of-deploying-ai-energy-cooling-management)

#### 2. Power Consumption

##### H100 Power Specifications
- **H100 SXM**: Up to 700W TDP (configurable)
- **H100 PCIe**: 350W TDP
- **DGX H100** (8 GPUs):
  - Maximum power: ~10,200W
  - Expected average power (EAP): ~10,200W
  - Per-GPU average: 1,275W (includes 700W TDP + overhead)

**Sources**: [TRG H100 Power](https://www.trgdatacenters.com/resource/nvidia-h100-power-consumption/), [NVIDIA DGX Specs](https://docs.nvidia.com/dgx-superpod/design-guides/dgx-superpod-data-center-design-h100/latest/electrical.html)

##### Electricity Costs
| Scale | Power Draw | Annual Cost | Notes |
|-------|------------|-------------|-------|
| **8×H100 server** | 10.2 kW | $648/month | Assumes $0.087/kWh at 80% utilization, PUE 1.25 |
| **100 GPUs** | - | $150,000/year | Power + cooling combined, before peak demand charges |
| **20,480 GPUs** | 28-29 MW | $20.7M/year | Assumes $0.083/kWh, 80% utilization, PUE 1.25 |
| **30,000 GPUs** | 35.2 MW | $25.35M/year | Energy = 30-40% of total operating costs, PUE 1.15 |

**Per-GPU annual consumption**: 3,740 kWh at 61% utilization

**Sources**: [Aterio 30K GPUs](https://www.aterio.io/blog/how-much-power-would-a-data-center-with-30-000-gpus-consume-in-a-year), [Clarifai H100](https://www.clarifai.com/blog/nvidia-h100), [BytePlus TCO Calculator](https://www.byteplus.com/en/topic/577656), [Massed Compute FAQ](https://massedcompute.com/faq-answers/?question=What+are+the+estimated+power+costs+associated+with+running+NVIDIA+H100+GPUs+in+a+data+center?)

##### Comparative Scale
- **2 million H100 GPUs**: 1.4 GW peak capacity, 8.76 TWh annual consumption
- **Context**: Equivalent to mid-size power station or entire countries like Georgia, Lithuania, Guatemala

**Sources**: [Tom's Hardware Power Analysis](https://www.tomshardware.com/tech-industry/nvidias-h100-gpus-will-consume-more-power-than-some-countries-each-gpu-consumes-700w-of-power-35-million-are-expected-to-be-sold-in-the-coming-year), [SemiAnalysis Energy](https://newsletter.semianalysis.com/p/ai-datacenter-energy-dilemma-race)

#### 3. Cooling Infrastructure

##### Technology Costs
- **Traditional air cooling**: Cannot handle modern AI heat density
- **Liquid cooling systems**: $50,000-$200,000 per rack
- **Immersion cooling**:
  - 10-year savings: $110,994,371 (39% TCO reduction for 10 MW data center vs air cooling)
  - Advantage: Liquids have higher heat capacity than air

**Sources**: [Introl AI Data Centers](https://www.introl.io/blog/why-ai-data-centers-look-nothing-like-they-did-two-years-ago), [Profile ITS Cooling TCO](https://www.profileits.com/understanding-the-total-cost-of-ownership-tco-for-a-10-mw-ai-data-center-air-cooling-vs-immersion-cooling/)

##### Operating Costs
- **8×H100 server cooling**: Adds $1,000-$2,000 per kW per year
- **100-GPU deployment**: Included in $150,000 annual power + cooling estimate

**Sources**: [Server Simply H100](https://www.serversimply.com/blog/h100-power-consumption-nvidias-latest-advancements-in-datacenter-technology)

#### 4. Networking

##### InfiniBand vs Ethernet
- **InfiniBand**:
  - Specialized, costly, but better performance at hyperscale
  - ~$2M networking cost matters for tier 2/3 companies
  - 24-week procurement cycles
  - Requires 50+ specialists on staff
- **Ethernet**:
  - Ubiquitous, cheaper, flexible
  - 80% cost savings with hybrid architectures (RoCE + InfiniBand)
  - Now leads AI backend deployments in 2025

**Sources**: [VitexTech InfiniBand vs Ethernet](https://vitextech.com/infiniband-vs-ethernet-for-ai-clusters-2025/), [RunPod InfiniBand Guide](https://www.runpod.io/articles/guides/infiniband-for-distributed-ai-training), [ArcCompute Network Fabrics](https://www.arccompute.io/arc-blog/infiniband-vs-ethernet-choosing-the-right-network-fabric-for-ai-clusters)

##### NVLink (Intra-Server)
- **Purpose**: Ultra-high-speed GPU-to-GPU within single server
- **NVLink 4 (Hopper)**: Up to 900 GB/s GPU-GPU bandwidth
- **Not used**: Between separate servers (only inside multi-GPU machines)

**Sources**: [NADDOD GPU Interconnects](https://www.naddod.com/blog/nvlink-infiniband-and-roce-in-ai-gpu-interconnect-technologies), [Jarvislabs NVLink FAQ](https://jarvislabs.ai/ai-faqs/what-is-the-difference-between-nvlink-and-infiniband)

#### 5. Real Estate & Colocation

##### Power Density Evolution
| Period | Power per Rack | Cooling Requirements |
|--------|----------------|----------------------|
| **Traditional** | 2-4 kW | Air cooling sufficient |
| **Legacy AI** | 20-40 kW | Enhanced air cooling |
| **Current AI (2025)** | 60+ kW average | Liquid cooling preferred |
| **High-density AI** | 100+ kW | Closed-loop liquid mandatory |
| **2026 projection** | 120-140 kW | Advanced liquid cooling |
| **2029 projection** | 1,000+ kW peak | Immersion/advanced solutions |

**Sources**: [Exxact AI Deployment](https://www.exxactcorp.com/blog/hpc/the-costs-of-deploying-ai-energy-cooling-management), [Deloitte GenAI Power](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2025/genai-power-consumption-creates-need-for-more-sustainable-data-centers.html), [HPC Wire GenAI Squeeze](https://www.hpcwire.com/2024/02/01/the-genai-data-center-squeeze-is-here/)

##### Colocation Costs
- **Premium data center space**: $200-$300 per kW per month
- **1 MW AI deployment**: $2.4M-$3.6M annually (space only)
- **H1 2025 pricing trends**:
  - 250-500 kW: ↑2.5% since H2 2024
  - 10 MW+: ↑19% (tight power supply, AI demand)
  - Northern Virginia 10 MW+: ↑13.8%
  - Silicon Valley 10 MW+: ↑19%

**Sources**: [Applied Digital TCO](https://go.applieddigital.com/hubfs/Applied%20Digital_TCO%20White%20Paper%20(1).pdf?_hsenc=p2ANqtz-8ponVrnH0VNp5V3sWSsSpn0UaElb3-XSl-oFKnRZwYf4_exGEKE-htw6L7Y25v4GfOxAt3b7cNWQWBIAA1eiHiVDPRrg&_hsmi=366616158), [CBRE Data Center Trends](https://www.cbre.com/insights/reports/north-america-data-center-trends-h1-2025)

##### Capital Expenditure
- **Standard data center**: ~$10M per MW
- **AI-driven data center**: >$20M per MW
- **Construction costs**: $600-$1,100 per sq ft (location/design dependent)
- **Computation-heavy AI**: Up to $40,000/kW total capex (>50% is GPUs)

**Sources**: [Lenovo On-Premise vs Cloud](https://lenovopress.lenovo.com/lp2225.pdf), [IoT Analytics DC Market](https://iot-analytics.com/data-center-infrastructure-market/)

##### Market Supply/Demand (H1 2025)
- **Primary market supply**: Record 8,155 MW (↑17.6% from H2 2024)
- **Vacancy rate**: Record-low 1.6% despite supply increase
- **Demand drivers**: Hyperscale and AI occupiers

**Sources**: [CBRE H1 2025](https://www.cbre.com/insights/reports/north-america-data-center-trends-h1-2025)

#### 6. Staffing

##### AI Infrastructure Talent
- **AI infrastructure engineers**: $150,000-$250,000 annually
- **Demand**: Extremely high, scarce talent pool
- **Responsibilities**: Deploy, optimize, maintain systems; network topology management; cooling/power delivery scaling

**Sources**: [Exxact Blog](https://www.exxactcorp.com/blog/hpc/the-costs-of-deploying-ai-energy-cooling-management)

### Strategic Outcomes

#### ROI Variance by Infrastructure Quality
- **Best-in-class**: 150-350% ROI (master power, thermal, partnerships)
- **Poor planning**:
  - 40-70% resource idle time
  - >80% project failure rate

**Sources**: [Introl AI Transformation](https://www.introl.io/blog/why-ai-data-centers-look-nothing-like-they-did-two-years-ago)

#### Enterprise Deployment Patterns (2025)
- **59%**: Use public clouds for AI training
- **60%**: Utilize colocation providers
- **49%**: Maintain on-premises infrastructure
- **Trend**: Hybrid approaches dominate

**Sources**: [Introl Blog](https://www.introl.io/blog/why-ai-data-centers-look-nothing-like-they-did-two-years-ago)

---

## 5. Depreciation & Useful Life

### The Depreciation Debate

**Central tension**: NVIDIA launches major GPU generations yearly (Hopper → Blackwell → Rubin → Rubin Ultra), while hyperscalers depreciate assets over 5-6 years. These assumptions appear irreconcilable.

**Sources**: [Deep Quarry GPU Lives](https://deepquarry.substack.com/p/depreciation-of-gpus-between-useful), [SiliconANGLE Resetting GPU Depreciation](https://siliconangle.com/2025/11/22/resetting-gpu-depreciation-ai-factories-bend-dont-break-useful-life-assumptions/)

### Historical Evolution of Depreciation Policies

#### Pre-2021: 3-4 Year Standard
Major cloud providers used 3-4 year server depreciation.

#### 2021-2022: Extension to 6 Years
**All three hyperscalers** (Amazon, Alphabet, Microsoft) extended to 6 years:
- **Microsoft**: 3 → 4 years (2021) → 6 years (2022)
  - Saved $3.7B in depreciation expense, increased operating income (2023 report)
- **Meta**: 3 → 4 years (2021) → 4.5 years (2022) → 5.5 years (2025)
  - Booked $2.9B reduction in depreciation expense

**Sources**: [Medium GPU Obsolescence](https://medium.com/@pilgreenj_94611/the-hidden-risk-in-the-ai-boom-gpu-obsolescence-vs-big-techs-accounting-26e931f9e8a7), [Level Headed Investing](https://www.levelheadedinvesting.com/p/are-ai-chips-useful-lives-creating-useless-earnings)

#### 2025: Amazon Reverses Course
**Effective January 1, 2025**, Amazon:
- Changed useful life from **6 years → 5 years** for subset of servers/networking
- **Reason**: "Increased pace of technology development, particularly in AI and machine learning"
- **Financial impact**:
  - $700M operating income hit
  - $920M accelerated depreciation charge (Q4 2024 early retirement)

**Sources**: [CNBC GPU Depreciation](https://www.cnbc.com/2025/11/14/ai-gpu-depreciation-coreweave-nvidia-michael-burry.html), [theCUBE Breaking Analysis](https://thecuberesearch.com/298-breaking-analysis-resetting-gpu-depreciation-why-ai-factories-bend-but-dont-break-useful-life-assumptions/)

### Current Depreciation Landscape (2025-2026)

| Company | Current Policy | Recent Changes |
|---------|---------------|----------------|
| **Amazon** | 5 years | Reduced from 6 years (Jan 2025) |
| **Microsoft** | 6 years | Extended from 3 years (2021-2022) |
| **Alphabet** | 6 years | Extended from 3-4 years |
| **Meta** | 5.5 years | Gradual extensions (2021-2025) |
| **CoreWeave** | 6 years | Since 2023 (GPU rental business) |
| **Lambda Labs** | 5 years | Neocloud conservative approach |
| **Nebius** | 4 years | Neocloud conservative approach |

**Sources**: [Deep Quarry](https://deepquarry.substack.com/p/depreciation-of-gpus-between-useful), [Nat'l Law Review](https://natlawreview.com/article/deep-quarry-useful-lives-gpus-key-considerations)

### The "Value Cascade" Theory

**Key argument**: A GPU's economic life extends beyond primary use:
1. **Year 1-2**: Most demanding tasks (frontier model training)
2. **Year 3-4**: Inference workloads (still highly profitable)
3. **Year 5-6**: Secondary inference, edge deployments

**Supporting evidence**:
- **NVIDIA A100** (2020): Still fully booked in 2025
- **H100 remarkets**: Immediately rebooked at 95% original price
- **CoreWeave CEO**: "All data points show infrastructure retains value"

**Sources**: [CNBC Article](https://www.cnbc.com/2025/11/14/ai-gpu-depreciation-coreweave-nvidia-michael-burry.html), [Stanley Laman](https://www.stanleylaman.com/signals-and-noise/gpus-how-long-do-they-really-last)

### The "Burry Critique"

**Michael Burry** (November 11, 2025 tweet):
- Accused hyperscalers of inflating AI-era earnings
- Estimate: **$176B understatement** of depreciation (2026-2028)
- Claims reported operating income >20% above economic reality at Oracle, Meta

**Sources**: [CNBC Burry](https://www.cnbc.com/2025/11/14/ai-gpu-depreciation-coreweave-nvidia-michael-burry.html)

### Industry Consensus Outlook

**Research conclusion**:
- Dynamic will likely hold: training infrastructure serves multiple future use cases
- **BUT**: Rapid NVIDIA innovation cycles will compress depreciation
- **Expected convergence**: From 6 years → **5 years** (more conservative)

**Quote**: "Even a small change of several months in depreciation policies can change earnings in a given quarter by billions."

**Sources**: [SiliconANGLE Analysis](https://siliconangle.com/2025/11/22/resetting-gpu-depreciation-ai-factories-bend-dont-break-useful-life-assumptions/), [Gaurav Ahuja Midlife Crisis](https://www.gaurav-ahuja.com/p/is-ai-forcing-a-midlife-crisis-on-cloud-hardware)

---

## 6. Cloud Pricing

### Cloud GPU Rental Economics

**Key trend**: H100 rental rates fell from **$8/hr (2023) → $2.85-$3.50/hr (2025)**

### Major Hyperscalers

| Provider | H100 Price/GPU-hr | Configuration | Notes |
|----------|-------------------|---------------|-------|
| **AWS** | ~$3.90 | P5 instances (8×H100 = $31.20/hr) | ↓44% price cut June 2025 (was ~$7/hr) |
| **Google Cloud** | ~$3.00 (on-demand) | A3-High instances | Spot: $2.25/hr |
| **Microsoft Azure** | $6.98-$10.00 | NC40 (varies by region) | East US cheapest ($6.98), some zones >$10 |

**Sources**: [IntuitionLabs H100 Rental](https://intuitionlabs.ai/articles/h100-rental-prices-cloud-comparison), [Verda Pricing Comparison](https://verda.com/blog/cloud-gpu-pricing-comparison), [Thunder Compute H100](https://www.thundercompute.com/blog/nvidia-h100-pricing)

### Specialized GPU Cloud Providers

| Provider | H100 Price/GPU-hr | Variants | Notes |
|----------|-------------------|----------|-------|
| **Lambda Labs** | $2.49 (PCIe) / $3.29 (SXM) | Multi-node: $2.69/hr | |
| **RunPod** | $1.99 (community) / $2.39 (secure) | Serverless available | Eliminates idle costs |
| **Vast.ai** | As low as $1.87 | Marketplace model | Variable pricing |
| **Hyperbolic** | $1.49 | SXM variant | 2.6x cheaper than AWS; H200: $2.15/hr |
| **GMI Cloud** | $2.10 | H200: $3.35/hr | |
| **DataCrunch** | $1.99 | B200: $3.99/hr | |
| **Northflank** | $2.74 | B200: $5.87/hr | |
| **CoreWeave** | ~$6.16 | With InfiniBand | Reserved: up to 60% discount |

**Pricing spread**: Specialized providers undercut hyperscalers by **40-90%**

**Sources**: [Lambda Pricing](https://lambda.ai/pricing), [Thunder Compute Cheapest](https://www.thundercompute.com/blog/cheapest-cloud-gpu-providers-in-2025), [Northflank Blog](https://northflank.com/blog/cheapest-cloud-gpu-providers), [Hyperbolic GPU Cloud](https://www.hyperbolic.ai/blog/gpu-cloud-pricing), [GMI Cloud 2025](https://www.gmicloud.ai/blog/2025-gpu-cloud-cost-comparison)

### Next-Generation Chips

| Chip | Provider | Price/GPU-hr |
|------|----------|--------------|
| **H200** | GMI Cloud | $3.35 |
| **H200** | Hyperbolic | $2.15 |
| **H200** | Multiple | $3.72-$10.60 range |
| **B200** | Modal | $6.25 (serverless) |
| **B200** | DataCrunch | $3.99 |
| **B200** | Northflank | $5.87 |

**Sources**: [Jarvislabs H200](https://docs.jarvislabs.ai/blog/h200-price), [Modal B200](https://modal.com/blog/nvidia-b200-pricing)

### Discount Mechanisms

#### 1. Spot/Preemptible Instances
- **Savings**: 60-90% vs on-demand
- **Example**: GCP A3-High spot at $2.25/hr (vs $3.00 on-demand)

#### 2. Reserved Capacity
- **1-3 year commitments**: 45-50% further discounts
- **CoreWeave**: Up to 60% discount on reserved

#### 3. Serverless
- **Modal B200**: $6.25/hr (most cost-effective for bursty workloads)
- **RunPod**: Serverless eliminates idle costs

**Sources**: [GMI Cloud Analysis](https://www.gmicloud.ai/blog/2025-gpu-cloud-cost-comparison), [Thunder Compute](https://www.thundercompute.com/blog/cheapest-cloud-gpu-providers-in-2025)

### Alternative Chips

#### AMD MI300X Cloud Pricing
- **RunPod Secure Cloud**: $4.89/GPU-hr (vs H100 SXM $4.69/hr)
- **Cost per token advantage**: Lower at small batches (1-4) and high batches (256-1024)
  - Small batch: $11.11-$22.22 per 1M tokens (vs H100 $14.06-$28.11)

**Sources**: [RunPod MI300X](https://www.runpod.io/blog/amd-mi300x-vs-nvidia-h100-sxm-performance-comparison), [Clarifai Comparison](https://www.clarifai.com/blog/mi300x-vs-h100)

#### Google TPU Cloud Pricing
- **TPU v5e**: $1.20/chip-hr (8 chips = ~$11/hr)
- **TPU v5p**: $4.20/chip-hr
- **TPU v4**: $3.22/chip-hr

**Sources**: [Google TPU Pricing](https://cloud.google.com/tpu/pricing)

#### AWS Trainium Cloud Pricing
- **Starting**: Under $1.50/hr
- **Trn2 instances**: 30-40% better price-performance than P5e/P5en GPU instances

**Sources**: [AWS Trainium](https://aws.amazon.com/ai/machine-learning/trainium/)

### Cloud vs On-Premise Economics

#### Rental Costs (Continuous Use)
- **H100 rental**: $0.58-$8.54/hr = $5,000-$75,000/year
- **H100 purchase**: $25,000-$30,000
- **Breakeven**: ~6-12 months continuous use (depending on cloud provider)

#### On-Premise Hidden Costs
- **Power, cooling, maintenance**: +20-40% ownership costs
- **Requires**: High utilization to justify vs cloud rental

**Sources**: [Lenovo On-Prem TCO](https://lenovopress.lenovo.com/lp2225.pdf)

### Hyperscaler Ecosystem Premium

**Hyperscalers charge 2-3x premium for**:
- Enterprise compliance
- Integration with cloud services
- SLAs and support
- Global availability

**Specialized platforms offer**:
- Pure compute at lower cost
- Less ecosystem lock-in
- Often marketplace models (Vast.ai)

**Sources**: [Digital Ocean Best Platforms](https://www.digitalocean.com/resources/articles/best-cloud-gpu-platforms), [GMI Cloud Cost Comparison](https://www.gmicloud.ai/blog/2025-gpu-cloud-cost-comparison)

---

## References

### Chip Costs
1. [NVIDIA H100 Price Guide 2026](https://docs.jarvislabs.ai/blog/h100-price) - Jarvislabs.ai
2. [NVIDIA AI GPU Pricing Guide](https://intuitionlabs.ai/articles/nvidia-ai-gpu-pricing-guide) - IntuitionLabs
3. [NVIDIA H200 Price Guide 2026](https://docs.jarvislabs.ai/blog/h200-price) - Jarvislabs.ai
4. [NVIDIA H200 GPU Price Guide](https://cyfuture.cloud/kb/gpu/nvidia-h200-price-guide-costs-specs-and-2025-updates) - CyFuture Cloud
5. [NVIDIA H100 Price per GPU 2025](https://cyfuture.cloud/kb/gpu/nvidia-h100-price-per-gpu-2025-updated-cost-breakdown) - CyFuture Cloud
6. [How much does it cost to run NVIDIA B200 GPUs in 2025?](https://modal.com/blog/nvidia-b200-pricing) - Modal
7. [TRG H200 Price Guide](https://www.trgdatacenters.com/resource/nvidia-h200-price-guide/) - TRG Datacenters
8. [Amazon's AI Self Sufficiency | Trainium2](https://newsletter.semianalysis.com/p/amazons-ai-self-sufficiency-trainium2-architecture-networking) - SemiAnalysis
9. [AWS Built Its Own AI Chips](https://medium.com/@cli_87015/aws-built-its-own-ai-chips-and-what-that-means-for-pricing-749ffcb3bf43) - Medium
10. [AWS Trainium](https://aws.amazon.com/ai/machine-learning/trainium/) - AWS
11. [TPU Pricing](https://cloud.google.com/tpu/pricing) - Google Cloud
12. [Introducing Cloud TPU v5p](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer) - Google Cloud Blog
13. [TPUv5e: The New Benchmark](https://newsletter.semianalysis.com/p/tpuv5e-the-new-benchmark-in-cost) - SemiAnalysis
14. [AMD vs NVIDIA GPU Costs](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-h100-ai-gpus-cost-up-to-four-times-more-than-amds-competing-mi300x-amds-chips-cost-dollar10-to-dollar15k-apiece-nvidias-h100-has-peaked-beyond-dollar40000) - Tom's Hardware
15. [MI300X vs H100](https://www.clarifai.com/blog/mi300x-vs-h100) - Clarifai

### Gross Margins
16. [NVIDIA Q3 FY2026 Earnings](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2026) - NVIDIA Newsroom
17. [NVIDIA Q2 FY2026 Earnings](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2026) - NVIDIA Newsroom
18. [NVIDIA Q3 FY2025 Earnings](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2025) - NVIDIA Newsroom
19. [Nvidia Statistics By Revenue](https://electroiq.com/stats/nvidia-statistics/) - ElectroIQ
20. [NVIDIA Gross Margin](https://www.gurufocus.com/term/gross-margin/NVDA) - GuruFocus
21. [NVIDIA Stock Price 2025](https://www.vtmarkets.com/discover/nvidia-stock-price-2025-complete-nvda-analysis-chart-forecast/) - VT Markets
22. [Say Goodbye to Nvidia's Biggest Competitive Edge](https://www.fool.com/investing/2024/10/27/say-goodbye-nvidia-biggest-competitive-edge-2025/) - The Motley Fool
23. [NVIDIA Corporation: A Strategic Analysis](https://macronetservices.com/nvidia-strategic-analysis-ai-ecosystem-executives/) - Macronet Services
24. [NVIDIA AI Strategy](https://www.klover.ai/nvidia-ai-strategy-analysis-sustained-dominance-ai/) - Klover.ai

### Supply/Demand Dynamics
25. [H100 Rental Price Over Time](https://www.silicondata.com/blog/h100-rental-price-over-time-2023-to-2025-a-complete-market-analysis) - Silicon Data
26. [The question everyone in AI is asking](https://www.cnbc.com/2025/11/14/ai-gpu-depreciation-coreweave-nvidia-michael-burry.html) - CNBC
27. [NVIDIA H100 GPU: Specs, Price, and 2025 Market Availability](https://cyfuture.cloud/kb/gpu/nvidia-h100-gpu-specs-price-and-2025-market-availability) - CyFuture Cloud
28. [NVIDIA H100 GPU Pricing: 2025 Rent vs. Buy](https://www.gmicloud.ai/blog/nvidia-h100-gpu-pricing-2025-rent-vs-buy-cost-analysis) - GMI Cloud

### TCO Breakdown
29. [Hidden Economics of AI Hardware: TCO Explained](https://verticaldata.io/the-hidden-economics-of-ai-hardware-total-cost-of-ownership-beyond-the-purchase-price/) - VerticalData
30. [Understanding the Total Cost of Ownership in HPC and AI](https://www.ansys.com/blog/understanding-total-cost-ownership-hpc-ai-systems) - Ansys
31. [The Costs of Deploying AI](https://www.exxactcorp.com/blog/hpc/the-costs-of-deploying-ai-energy-cooling-management) - Exxact
32. [Total cost of ownership for enterprise AI](https://xenoss.io/blog/total-cost-of-ownership-for-enterprise-ai) - Xenoss
33. [AI Data Centers Transform](https://www.introl.io/blog/why-ai-data-centers-look-nothing-like-they-did-two-years-ago) - Introl
34. [AI FACTORY TCO CASE STUDY](https://go.applieddigital.com/hubfs/Applied%20Digital_TCO%20White%20Paper%20(1).pdf?_hsenc=p2ANqtz-8ponVrnH0VNp5V3sWSsSpn0UaElb3-XSl-oFKnRZwYf4_exGEKE-htw6L7Y25v4GfOxAt3b7cNWQWBIAA1eiHiVDPRrg&_hsmi=366616158) - Applied Digital
35. [Understanding the TCO for a 10 MW AI Data Center](https://www.profileits.com/understanding-the-total-cost-of-ownership-tco-for-a-10-mw-ai-data-center-air-cooling-vs-immersion-cooling/) - Profile IT Solutions
36. [NVIDIA H100 Power Consumption](https://www.trgdatacenters.com/resource/nvidia-h100-power-consumption/) - TRG Datacenters
37. [How Much Power Would a Data Center with 30,000 GPUs Consume?](https://www.aterio.io/blog/how-much-power-would-a-data-center-with-30-000-gpus-consume-in-a-year) - Aterio
38. [Nvidia's H100 GPUs will consume more power than some countries](https://www.tomshardware.com/tech-industry/nvidias-h100-gpus-will-consume-more-power-than-some-countries-each-gpu-consumes-700w-of-power-35-million-are-expected-to-be-sold-in-the-coming-year) - Tom's Hardware
39. [TCO Calculator LLM H100](https://www.byteplus.com/en/topic/577656) - BytePlus
40. [AI Datacenter Energy Dilemma](https://newsletter.semianalysis.com/p/ai-datacenter-energy-dilemma-race) - SemiAnalysis
41. [NVIDIA DGX SuperPOD Electrical Specifications](https://docs.nvidia.com/dgx-superpod/design-guides/dgx-superpod-data-center-design-h100/latest/electrical.html) - NVIDIA
42. [InfiniBand vs Ethernet for AI Clusters](https://vitextech.com/infiniband-vs-ethernet-for-ai-clusters-2025/) - VitexTech
43. [NVLink, InfiniBand, and RoCE](https://www.naddod.com/blog/nvlink-infiniband-and-roce-in-ai-gpu-interconnect-technologies) - NADDOD
44. [Do I need InfiniBand for distributed AI training?](https://www.runpod.io/articles/guides/infiniband-for-distributed-ai-training) - RunPod
45. [Economic costs of data-centers](https://thundersaidenergy.com/downloads/data-centers-the-economics/) - Thunder Said Energy
46. [The cost impact of AI data center design](https://www.vertiv.com/en-us/about/news-and-insights/articles/educational-articles/the-cost-impact-of-ai-data-center-design-build-and-operations/) - Vertiv
47. [GenAI power consumption](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2025/genai-power-consumption-creates-need-for-more-sustainable-data-centers.html) - Deloitte
48. [North America Data Center Trends H1 2025](https://www.cbre.com/insights/reports/north-america-data-center-trends-h1-2025) - CBRE
49. [The cost of compute: A $7 trillion race](https://www.mckinsey.com/industries/technology-media-and-telecommunications/our-insights/the-cost-of-compute-a-7-trillion-dollar-race-to-scale-data-centers) - McKinsey
50. [Data Center infrastructure market](https://iot-analytics.com/data-center-infrastructure-market/) - IoT Analytics
51. [The GenAI Datacenter Squeeze](https://www.hpcwire.com/2024/02/01/the-genai-data-center-squeeze-is-here/) - HPC Wire
52. [On-Premise vs Cloud TCO](https://lenovopress.lenovo.com/lp2225.pdf) - Lenovo Press

### Depreciation
53. [Depreciation of GPUs: useful lives versus useful myths](https://deepquarry.substack.com/p/depreciation-of-gpus-between-useful) - Deep Quarry
54. [Resetting GPU depreciation](https://siliconangle.com/2025/11/22/resetting-gpu-depreciation-ai-factories-bend-dont-break-useful-life-assumptions/) - SiliconANGLE
55. [Breaking Analysis: GPU Depreciation](https://thecuberesearch.com/298-breaking-analysis-resetting-gpu-depreciation-why-ai-factories-bend-but-dont-break-useful-life-assumptions/) - theCUBE Research
56. [The Hidden Risk In The AI Boom](https://medium.com/@pilgreenj_94611/the-hidden-risk-in-the-ai-boom-gpu-obsolescence-vs-big-techs-accounting-26e931f9e8a7) - Medium
57. [Are AI Chip "Useful Lives" Creating Useless Earnings?](https://www.levelheadedinvesting.com/p/are-ai-chips-useful-lives-creating-useless-earnings) - Level Headed Investing
58. [Why GPU Useful Life Is the Most Misunderstood Variable](https://www.stanleylaman.com/signals-and-noise/gpus-how-long-do-they-really-last) - Stanley Laman
59. [Is AI Forcing a Midlife Crisis on Cloud Hardware?](https://www.gaurav-ahuja.com/p/is-ai-forcing-a-midlife-crisis-on-cloud-hardware) - Gaurav Ahuja
60. [GPU Depreciation Debate](https://natlawreview.com/article/deep-quarry-useful-lives-gpus-key-considerations) - National Law Review

### Cloud Pricing
61. [H100 Rental Prices: Cloud Cost Comparison](https://intuitionlabs.ai/articles/h100-rental-prices-cloud-comparison) - IntuitionLabs
62. [AI Cloud Pricing](https://lambda.ai/pricing) - Lambda
63. [Best Cloud GPU Platforms for AI](https://www.digitalocean.com/resources/articles/best-cloud-gpu-platforms) - DigitalOcean
64. [Cloud GPU Pricing Comparison in 2025](https://verda.com/blog/cloud-gpu-pricing-comparison) - Verda
65. [Cheapest GPU Clouds (December 2025)](https://www.thundercompute.com/blog/cheapest-cloud-gpu-providers-in-2025) - Thunder Compute
66. [7 cheapest cloud GPU providers in 2026](https://northflank.com/blog/cheapest-cloud-gpu-providers) - Northflank
67. [GPU Cloud Pricing: 2025 Guide](https://www.hyperbolic.ai/blog/gpu-cloud-pricing) - Hyperbolic
68. [NVIDIA H100 Pricing (January 2026)](https://www.thundercompute.com/blog/nvidia-h100-pricing) - Thunder Compute
69. [GPU Cloud Cost Comparison: An AI Startup's Guide](https://www.gmicloud.ai/blog/2025-gpu-cloud-cost-comparison) - GMI Cloud
70. [AMD MI300X vs Nvidia H100 SXM](https://www.runpod.io/blog/amd-mi300x-vs-nvidia-h100-sxm-performance-comparison) - RunPod

### GPU Utilization
71. [The next big shifts in AI workloads](https://www.mckinsey.com/industries/technology-media-and-telecommunications/our-insights/the-next-big-shifts-in-ai-workloads-and-hyperscaler-strategies) - McKinsey
72. [Improving GPU Utilization](https://www.mirantis.com/blog/improving-gpu-utilization-strategies-and-best-practices/) - Mirantis
73. [The Puzzle of Low Data Center Utilization Rates](https://www.powerpolicy.net/p/the-puzzle-of-low-data-center-utilization) - Power Policy
74. [AI inference data center optimization](https://blog.se.com/datacenter/2025/05/08/the-current-and-future-path-to-ai-inference-data-center-optimization/) - Schneider Electric
75. [Fit for Purpose: GPU Utilization](https://www.weka.io/blog/gpu/fit-for-purpose-gpu-utilization/) - WEKA

---

*This document synthesizes publicly available information and credible estimates as of January 2026. Actual costs vary by vendor, volume, contract terms, and market conditions.*
