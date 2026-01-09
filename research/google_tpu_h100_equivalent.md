# Google TPU vs NVIDIA H100: Performance Comparison

A comprehensive analysis of Google's Tensor Processing Units (TPU) generations v5e, v6e (Trillium), and v7 (Ironwood) compared to NVIDIA's H100 GPU.

---

## Executive Summary

| Metric | TPU v5e | TPU v6e (Trillium) | TPU v7 (Ironwood) | NVIDIA H100 |
|--------|---------|-------------------|-------------------|-------------|
| **BF16 TFLOPS** | 197 | 918 | - | 1,979 |
| **FP8 TFLOPS** | - | - | 4,614 | 3,958 |
| **Memory (HBM)** | 16 GB HBM2 | 32 GB HBM | 192 GB HBM3e | 80 GB HBM3e |
| **Memory Bandwidth** | - | 1,600 GB/s | 7,400 GB/s | 3,350 GB/s |
| **TDP (Thermal Design Power)** | ~140W (est.) | ~200W (est.) | 600W | 700W |
| **Interconnect Bandwidth** | - | 3,200 Gbps ICI | 9,600 Gbps ICI | 900 GB/s NVLink 4.0 |
| **Max Pod/Cluster Size** | 256 chips | 256 chips | 9,216 chips | 256 GPUs |

---

## 1. TPU v5e Specifications

### Performance
- **BF16 Performance**: 197 TFLOPS per chip
- **INT8 Performance**: 393 TOPS per chip
- **Architecture**: Single TensorCore per chip (4 MXUs, vector unit, scalar unit)
- **MXU Array Size**: 128×128 multiply-accumulators per MXU (16,000 ops/cycle)

### Memory
- **Capacity**: 16 GB HBM2 per chip
- **Bandwidth**: Not publicly disclosed

### Power & Efficiency
- **TDP**: Not officially published (~140W estimated based on comparisons)
- **Power Efficiency**: ~1.0-1.6 TFLOPS/Watt (BF16)
- **Key Design Philosophy**: Reduced core count and clock speed for aggressive power/cost targets
- **H100 draws ~5× the power** of a TPU v5e chip under load

### Interconnect & Scaling
- **Topology**: 2D torus (4 nearest neighbors)
- **Pod Size**: 256 chips per pod
- **Public Price**: $1.20/chip/hour

### Performance vs H100

#### Training Performance
- **Raw Compute**: TPU v5e is significantly slower than H100 (197 vs 1,979 TFLOPS BF16)
- **H100-Equivalent Multiplier**: ~10 TPU v5e chips ≈ 1 H100 (raw TFLOPS)
- **Cost Efficiency**: 2.3× price-performance improvement over TPU v4

#### Power Efficiency
- **Advantage**: 5× lower power consumption than H100 for similar workloads
- **Use Case**: Cost-efficient training and inference for models <200B parameters

### Optimal Workloads
- Training and inference for models under 200 billion parameters
- Batch inference workloads prioritizing throughput over latency
- Cost-sensitive deployments where power efficiency matters
- TensorFlow and JAX framework users

---

## 2. TPU v6e (Trillium) Specifications

### Performance
- **BF16 Performance**: 918 TFLOPS per chip (4.7× improvement over v5e)
- **INT8 Performance**: Scaled proportionally from v5e
- **Architecture**: Single TensorCore, upgraded to 256×256 MXU array
- **MXU Array**: 256×256 = 65,536 MACs per cycle

### Memory
- **Capacity**: 32 GB HBM (2× improvement over v5e)
- **Bandwidth**: 1,600 GB/s (2× improvement over v5e)

### Power & Efficiency
- **TDP**: Not officially published (~200W estimated)
- **Power Efficiency**: 4.6-7.7 TFLOPS/Watt (BF16)
- **67% more energy-efficient** than TPU v5e despite 4.7× higher performance

### Interconnect & Scaling
- **Topology**: 2D torus
- **ICI Bandwidth**: 3,200 Gbps per chip (2× improvement over v5e)
- **Pod Size**: 256 chips
- **Cluster Scale**: 91 exaflops in a single cluster (4× larger than TPU v5p clusters)

### Performance vs H100

#### Training Performance
- **Raw Compute**: 918 TFLOPS (TPU v6e) vs 1,979 TFLOPS (H100) in BF16
- **H100-Equivalent Multiplier**: ~2 TPU v6e chips ≈ 1 H100 (raw TFLOPS)
- **Practical Performance**: Up to 4× improvement in training over v5e, up to 3× improvement in inference
- **Cost Efficiency**: 2.1× better performance per dollar than TPU v5e for dense LLMs (Llama2-70B, Llama3.1-405b)

#### Training Benchmarks
- **TPU v6e-8 configuration** (8 chips): 7,344 TFLOPS, 256 GB HBM
- **Quad-H100 NVL**: 6,682 TFLOPS, 376 GB HBM
- **Result**: 8 TPU v6e chips ≈ 4 H100 GPUs in raw compute

#### Inference Benchmarks (LLaMA 70B)
- **TPU v6e**: ~120 tokens/s at low concurrency
- **H100/H200**: ~150 tokens/s
- **H100 advantage**: ~25% higher throughput

#### Latency (Small Models: Gemma3-1B-IT, Qwen2.5-1.5B-IT)
- **TPU v6e**: Faster than A100 for TTFT, ITL, E2EL
- **H100**: Remains fastest overall

#### Power Efficiency
- **TPU v6e**: 300W TDP
- **H100**: 700W TDP
- **Advantage**: TPU v6e uses ~43% of H100's power for ~46% of H100's BF16 performance

### MLPerf v4.1 Training Results (2024)
- In a notable head-to-head comparison, the top TPU system was only about 25 seconds faster than an H100 computer **half its size**
- Trillium delivered nearly a **4× boost** over the TPU Google tested in 2023

### Optimal Workloads
- Large language model training (dense models like Llama2-70B, Llama3.1-405b)
- Multi-modal AI workloads (trained Gemini 2.0)
- Large-scale inference with cost constraints
- Workloads requiring massive cluster scale (91 exaflops)
- JAX/TensorFlow ecosystems

---

## 3. TPU v7 (Ironwood) Specifications

### Performance
- **FP8 Performance**: 4,614 TFLOPS per chip (10× improvement over TPU v5p, 4× over v6e)
- **Comparison to Blackwell**: Slightly higher than NVIDIA B200 (4,500 TFLOPS), just shy of GB200/GB300 (5,000 TFLOPS)
- **Architecture**: Dual-chiplet design (2 TensorCores + 4 SparseCores per chip)
- **Each chiplet**: 1 TensorCore, 2 SparseCores, 96 GB HBM

### Memory
- **Capacity**: 192 GB HBM3e per chip (same as B200)
- **Bandwidth**: 7,400 GB/s (comparable to B200's 8,000 GB/s)

### Power & Efficiency
- **TDP**: 600W (14% lower than H100's 700W)
- **Power Efficiency**: ~7.7 TFLOPS/Watt (FP8)
- **TCO Advantage**: 30-44% lower total cost of ownership vs GB200

### Interconnect & Scaling
- **ICI Links**: 4 links per chip, 9,600 Gbps aggregate bidirectional bandwidth
- **Pod Size**: 9,216 chips (liquid-cooled)
- **Total Pod Compute**: 42.5 exaflops
- **Power Draw**: ~10 MW per full pod
- **Topology**: 3D Torus

### Performance vs H100

#### Training Performance
- **Raw Compute**: 4,614 TFLOPS (TPU v7) vs 3,958 TFLOPS (H100) in FP8
- **H100-Equivalent Multiplier**: 1 TPU v7 ≈ 1.17 H100 (raw FP8 TFLOPS)
- **Generational Leap**: TPU v7 nearly matches GB200 (NVIDIA's next-gen after H100)

#### Memory & Bandwidth
- **Memory**: 192 GB (TPU v7) vs 80 GB (H100) — 2.4× more memory
- **Bandwidth**: 7,400 GB/s (TPU v7) vs 3,350 GB/s (H100) — 2.2× higher bandwidth

#### Power Efficiency
- **TPU v7**: 600W for 4,614 TFLOPS (7.7 TFLOPS/Watt)
- **H100**: 700W for 3,958 TFLOPS (5.7 TFLOPS/Watt)
- **Advantage**: 35% better performance-per-watt

#### Cost Efficiency
- **TCO per chip**: 30-44% lower than GB200 server (SemiAnalysis)
- Driven by Google's custom system-level engineering (ICI interconnect, optical switches, power/cooling)

#### Scale Advantage
- **TPU v7 pod**: 9,216 chips, 42.5 exaflops
- **H100 SuperPod**: 256 GPUs (16× smaller than TPU v4's 4,096 chips)
- **NVIDIA NVLink limitation**: Max 256 GPUs with NVLink/NVSwitch

### Major Deployment
- **Anthropic deal**: 1 million TPU v7 chips (~$52 billion)
  - 400k chips purchased directly
  - 600k rented through Google Cloud Platform

### Optimal Workloads
- Frontier-scale AI training (models >1T parameters)
- Sparse model architectures (4 SparseCores per chip)
- Massive-scale inference serving (42.5 exaflops per pod)
- Workloads requiring very high memory capacity (192 GB per chip)
- Organizations with TCO constraints at hyperscale

---

## 4. Key Architectural Differences

### TPU ICI (Inter-Chip Interconnect) vs NVIDIA NVLink

| Feature | TPU ICI | NVIDIA NVLink |
|---------|---------|---------------|
| **Topology** | Nearest-neighbor mesh (2D/3D torus) | Hierarchical switches (approximates point-to-point) |
| **Bandwidth (v6e/H100)** | 3,200 Gbps ICI vs 900 GB/s NVLink 4.0 | NVLink 5.0: 1,800 GB/s (Blackwell) |
| **Max Scale** | 9,216 chips (TPU v7 pod) | 256 GPUs (H100 SuperPod) |
| **Physical Implementation** | Direct-attached copper (up to 64 chips), then optical | Copper NVLink within node, switches between nodes |
| **Hops Required** | O(N) worst-case (mesh topology) | O(log N) (switch hierarchy) |
| **Cost** | 30% cheaper switches, 40% less power, 50× less downtime | Expensive NVSwitch fabric |
| **Philosophy** | Scale-out (thousands of chips, constant bandwidth/chip) | Scale-up (hundreds of powerful chips, high individual bandwidth) |

### Scale-Up vs Scale-Out Architecture

#### NVIDIA (Scale-Up)
- **Philosophy**: Build extremely powerful individual chips with very high interconnect bandwidth
- **Strength**: Maximum single-chip performance, low-latency within small clusters
- **Limitation**: Expensive NVSwitch infrastructure limits practical pod size to 256 GPUs
- **Best For**: Workloads requiring highest single-chip performance, PyTorch ecosystem

#### Google TPU (Scale-Out)
- **Philosophy**: Build cost-efficient chips that can scale to thousands in a single pod
- **Strength**: Massive cluster sizes (9,216 chips), lower TCO, simpler wiring
- **Trade-off**: Slightly lower peak bandwidth per chip, but constant bandwidth regardless of scale
- **Best For**: Hyperscale training, cost-sensitive deployments, JAX/TensorFlow workloads

### Interconnect Efficiency Examples

**TPU v4 ICI** (2020):
- 300 GB/s per chip (6× 50 GB/s links)
- Pods of 4,096 chips

**NVIDIA H100 SuperPod** (2023):
- 900 GB/s per GPU (NVLink 4.0)
- Maxes out at 256 GPUs (16× smaller than TPU v4 pod)

**TPU v7 ICI** (2025):
- 9,600 Gbps per chip (4 ICI links)
- Pods of 9,216 chips (36× larger than H100 SuperPod)

### Custom Optical Switches (Google Innovation)
- **Cost**: 30% reduction vs commercial alternatives
- **Power**: 40% less power consumption
- **Reliability**: 50× less downtime
- **Enables**: Massive scale-out without Ethernet/InfiniBand costs

---

## 5. Workload Optimization Summary

### TPUs Excel At:
1. **Hyperscale Training**: Models requiring >256 accelerators (TPU pods scale to 9,216 chips)
2. **Cost-Efficient Inference**: 4× better performance-per-dollar than H100 for LLM inference
3. **Power-Constrained Environments**: 43-67% more energy-efficient than equivalent NVIDIA GPUs
4. **JAX/TensorFlow Ecosystems**: Native optimization for Google frameworks
5. **Sparse Workloads**: TPU v7's 4 SparseCores per chip
6. **High-Throughput Batch Processing**: Inference workloads prioritizing throughput over latency

### H100 Excels At:
1. **Single-Chip Performance**: Highest BF16 performance (1,979 TFLOPS)
2. **Low-Latency Inference**: 25% faster token generation than TPU v6e for LLaMA 70B
3. **PyTorch Ecosystem**: Dominant framework in AI research community
4. **General-Purpose Compute**: Supports wider range of non-AI workloads (HPC, rendering, etc.)
5. **Small-to-Medium Clusters**: Optimal for <256 accelerator deployments
6. **Maximum Flexibility**: Broad software ecosystem, easier model portability

### Framework Considerations
- **TPUs**: Optimized for TensorFlow/JAX; PyTorch support improving but requires model rewrites
- **H100**: Best PyTorch support; switching from NVIDIA requires non-trivial engineering effort
- **Lock-in Risk**: Both platforms create vendor dependencies through framework optimization

---

## 6. MLPerf Benchmark Highlights (2024)

### Training Benchmarks
- **Trillium (TPU v6e)**: Nearly 4× faster than previous TPU generation (v5p)
- **H100**: Head-to-head vs top TPU system showed TPU only 25 seconds faster despite being 2× larger
- **Blackwell B200**: 2× performance improvement over H100 on some tests

### Cost Efficiency (Per-Dollar Performance)
- **TPUs**: ~4× better value than H100 for large language model training
- **TPU v6e vs TPU v5e**: 2.1× better performance per dollar (Llama2-70B, Llama3.1-405b)
- **H100**: Higher raw speed, but significantly higher cost per TFLOP

### Inference Benchmarks
- **Azure H100 VMs**: 46% performance gain on LLaMA2-70B inference over competitors with 80GB accelerators
- **TPU v6e**: Competitive throughput with strong cost efficiency

---

## 7. Quick Reference: H100-Equivalent Multipliers

| TPU Version | H100 Equivalent (Raw Compute) | Notes |
|-------------|-------------------------------|-------|
| **TPU v5e** | ~10 TPU v5e ≈ 1 H100 | Based on BF16 TFLOPS (197 vs 1,979) |
| **TPU v6e** | ~2 TPU v6e ≈ 1 H100 | Based on BF16 TFLOPS (918 vs 1,979) |
| **TPU v7** | ~1 TPU v7 ≈ 1.17 H100 | Based on FP8 TFLOPS (4,614 vs 3,958) |

**Important Caveats**:
- These multipliers reflect **raw peak TFLOPS**, not real-world performance
- Actual performance varies significantly by workload, framework, and optimization
- TPUs often achieve **4× better cost efficiency** despite lower raw TFLOPS
- Power efficiency strongly favors TPUs (43-67% more efficient)
- MLPerf results show TPUs competitive or superior in specific benchmarks

---

## 8. TCO Analysis (Total Cost of Ownership)

### TPU v7 vs GB200 (SemiAnalysis)
- **All-in TCO per chip**: 30-44% lower for TPU v7 Ironwood vs NVIDIA GB200
- **Drivers**:
  - Custom ICI interconnect (cheaper than NVLink/NVSwitch)
  - Optical switches (30% cost reduction, 40% less power)
  - 600W TDP vs 700W (H100) / higher (GB200)
  - Google's system-level engineering amortizes costs

### Public Cloud Pricing (Google Cloud)
- **TPU v5e**: $1.20/chip/hour
- **TPU v6e**: Not publicly disclosed (preview pricing)
- **H100**: Approximately 4× TPU v6e price (based on cloud pricing estimates)

### Power Cost Example (24/7 Operation, $0.10/kWh)
| Chip | TDP | Annual Power Cost | 10-Year Power Cost |
|------|-----|-------------------|-------------------|
| TPU v5e | ~140W | $122 | $1,220 |
| TPU v6e | ~200W | $175 | $1,750 |
| TPU v7 | 600W | $526 | $5,260 |
| H100 | 700W | $613 | $6,130 |

**Note**: These are chip-level costs; full system power includes CPU, networking, cooling (typically 1.5-2× chip TDP)

---

## Sources

### TPU v5e
- [TPUv5e: The New Benchmark in Cost-Efficient Inference and Training for <200B Parameter Models](https://newsletter.semianalysis.com/p/tpuv5e-the-new-benchmark-in-cost)
- [TPU v5e Documentation | Google Cloud](https://docs.cloud.google.com/tpu/docs/v5e)
- [Google TPU Architecture: 7 Generations Explained | Introl Blog](https://introl.com/blog/google-tpu-architecture-complete-guide-7-generations)
- [Cloud AI Platforms Comparison: AWS Trainium vs Google TPU v5e vs Azure ND H100](https://www.cloudexpat.com/blog/comparison-aws-trainium-google-tpu-v5e-azure-nd-h100-nvidia/)

### TPU v6e (Trillium)
- [Introducing Trillium, sixth-generation TPUs | Google Cloud Blog](https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus)
- [Trillium TPU is GA | Google Cloud Blog](https://cloud.google.com/blog/products/compute/trillium-tpu-is-ga)
- [TPU v6e Documentation | Google Cloud](https://docs.cloud.google.com/tpu/docs/v6e)
- [Google Announces Sixth-generation AI Chip, a TPU Called Trillium | HPCwire](https://www.hpcwire.com/2024/05/17/google-announces-sixth-generation-ai-chip-a-tpu-called-trillium/)
- [Google TPUs Explained: Architecture & Performance for Gemini 3 | IntuitionLabs](https://intuitionlabs.ai/articles/google-tpu-architecture-gemini-3)

### TPU v7 (Ironwood)
- [Google TPUv7: The 900lb Gorilla In the Room | SemiAnalysis](https://newsletter.semianalysis.com/p/tpuv7-google-takes-a-swing-at-the)
- [Ironwood: The first Google TPU for the age of inference | Google Blog](https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/)
- [TPU7x (Ironwood) Documentation | Google Cloud](https://docs.cloud.google.com/tpu/docs/tpu7x)
- [Ironwood TPUs and new Axion-based VMs for your AI workloads | Google Cloud Blog](https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads)
- [This is the Google TPU v7 Ironwood Chip | ServeTheHome](https://www.servethehome.com/this-is-the-google-tpu-v7-ironwood-chip/)

### NVIDIA H100
- [NVIDIA H100 Product Page](https://www.nvidia.com/en-us/data-center/h100/)
- [NVIDIA H100: Price, Specs, Benchmarks & Decision Guide | Clarifai](https://www.clarifai.com/blog/nvidia-h100)
- [NVIDIA H100 Deep Dive: Specs, Pricing, Best Uses | Fluence](https://www.fluence.network/blog/nvidia-h100-deep-dive/)
- [NVIDIA Data Center GPU Specs: Complete Comparison | IntuitionLabs](https://intuitionlabs.ai/articles/nvidia-data-center-gpu-specs)

### Performance Comparisons
- [TPU vs GPU Performance Comparison | MLPerf](https://cloud.google.com/blog/products/compute/performance-per-dollar-of-gpus-and-tpus-for-ai-inference)
- [AI Training: Newest Google and Nvidia Chips Speed AI Training | IEEE Spectrum](https://spectrum.ieee.org/ai-training-2669810566)
- [GPU and TPU Comparative Analysis Report | ByteBridge](https://bytebridge.medium.com/gpu-and-tpu-comparative-analysis-report-a5268e4f0d2a)
- [TPU v6e vs GPU: 4x Better AI Performance Per Dollar | Introl Blog](https://introl.com/blog/google-tpu-v6e-vs-gpu-4x-better-ai-performance-per-dollar-guide)

### Interconnect Architecture
- [Google AI Infrastructure Supremacy: Systems Matter More Than Microarchitecture | SemiAnalysis](https://newsletter.semianalysis.com/p/google-ai-infrastructure-supremacy)
- [How to Think About TPUs | JAX Scaling Book](https://jax-ml.github.io/scaling-book/tpus/)
- [Navigating the AI Compute Maze: Google TPUs, Nvidia GPUs, and LLM Benchmarking | Miko Engineering](https://engineering.miko.ai/navigating-the-ai-compute-maze-a-deep-dive-into-google-tpus-nvidia-gpus-and-llm-benchmarking-5332339e4c9b)
- [The chip made for the AI inference era – the Google TPU | Uncover Alpha](https://www.uncoveralpha.com/p/the-chip-made-for-the-ai-inference)

---

**Document Generated**: 2026-01-09
**Research Focus**: Comparative analysis of Google TPU v5e, v6e (Trillium), v7 (Ironwood) vs NVIDIA H100
**Key Sources**: SemiAnalysis, Google Cloud Blog, MLPerf benchmarks, IEEE Spectrum
