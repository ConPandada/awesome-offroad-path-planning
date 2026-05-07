# Awesome Off-Road Path Planning

A curated list of papers, code, datasets, benchmarks, and survey resources for **off-road autonomous navigation and path planning**.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Corpus](https://img.shields.io/badge/Corpus-580%20papers-2F4858.svg)](docs/paper_catalog.md)
[![Benchmark](https://img.shields.io/badge/Benchmark-165%20algorithms-5B8E7D.svg)](docs/benchmark.md)
[![Tasks](https://img.shields.io/badge/Evaluation-223k%2B%20tasks-B56576.svg)](docs/benchmark.md)
[![Data](https://img.shields.io/badge/Data-CSV%2FJSON-7C6A9C.svg)](data/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-6C757D.svg)](LICENSE)

> Companion resources for a comprehensive survey on path planning algorithms for off-road autonomous navigation. The manuscript is under review; public manuscript/code links will be added after release.

<p align="center">
  <img src="assets/figures/github_overview.svg" width="96%" alt="Off-road path planning survey overview">
</p>

## Table of Contents

- [Survey Resources](#survey-resources)
- [Repository Map](#repository-map)
- [Benchmark Results](#benchmark-results)
- [Taxonomy Snapshot](#taxonomy-snapshot)
- [Featured Papers](#featured-papers)
  - [Foundational Off-Road Navigation](#foundational-off-road-navigation)
  - [Terrain Representation and Traversability](#terrain-representation-and-traversability)
  - [Search, Sampling, and Optimization](#search-sampling-and-optimization)
  - [Learning-Based and Hybrid Planning](#learning-based-and-hybrid-planning)
- [Code, Datasets, and Benchmarks](#code-datasets-and-benchmarks)
  - [Terrain Representation and Traversability](#resources-terrain-representation-and-traversability)
  - [Classical and Optimization-Based Planning](#resources-classical-and-optimization-based-planning)
  - [Learning-Based Navigation](#resources-learning-based-navigation)
  - [Datasets and Benchmarks](#resources-datasets-and-benchmarks)
- [Citation](#citation)

---

<a id="survey-resources"></a>
## Survey Resources

| Resource | Link |
|---|---|
| Complete paper catalog | [![Papers](https://img.shields.io/badge/Papers-580%20badge--style%20entries-4B5D67.svg)](docs/paper_catalog.md) |
| Full reference list | [![References](https://img.shields.io/badge/References-607%20entries-4B5D67.svg)](docs/references.md) |
| Corpus metadata | [![CSV](https://img.shields.io/badge/CSV-corpus.csv-5B8E7D.svg)](data/corpus.csv) |
| Stage 2 ranking | [![CSV](https://img.shields.io/badge/CSV-stage2%20ranking-B56576.svg)](data/stage2_algorithm_ranking.csv) |
| Stage 3 ranking | [![CSV](https://img.shields.io/badge/CSV-stage3%20ranking-B56576.svg)](data/stage3_algorithm_ranking.csv) |
| Rich benchmark leaderboard | [![Leaderboard](https://img.shields.io/badge/Stage%203-165%20borderless%20rows-5B8E7D.svg)](docs/benchmark_leaderboard.md) |
| Data dictionary | [![Docs](https://img.shields.io/badge/Docs-data%20dictionary-7C6A9C.svg)](data/README.md) |
| Release integrity notes | [![Docs](https://img.shields.io/badge/Docs-review--safe%20release-4B5D67.svg)](docs/release_integrity.md) |

---

<a id="repository-map"></a>
## Repository Map

| Layer | Entry point | What it gives you |
|---|---|---|
| Survey corpus | [`docs/paper_catalog.md`](docs/paper_catalog.md), [`data/corpus.csv`](data/corpus.csv) | A 580-paper catalog with DOI links, method-family labels, taxonomy axes, and evaluation metadata. |
| Resource index | [`docs/resource_index.md`](docs/resource_index.md) | Curated paper, code, dataset, benchmark, and toolkit links organized by terrain representation, planning paradigm, learning method, and evaluation platform. |
| Benchmark evidence | [`docs/benchmark.md`](docs/benchmark.md), [`docs/benchmark_leaderboard.md`](docs/benchmark_leaderboard.md) | Stage 2/3 rankings, compact visual summaries, and the full 165-algorithm GitHub-native leaderboard. |
| Machine-readable exports | [`data/`](data/) | CSV/JSON files for downstream filtering, plotting, reproduction checks, and citation-aware analysis. |

---

<a id="benchmark-results"></a>
## Benchmark Results

The benchmark evaluates **165 algorithms** across **178,200 Stage 2 tasks** and **44,550 Stage 3 tasks**. The GitHub figure below is a compact web-facing summary; paper-format result figures remain in [`assets/figures/`](assets/figures/).

<p align="center">
  <img src="assets/figures/github_benchmark_overview.svg" width="96%" alt="Benchmark overview for Stage 2 and Stage 3">
</p>

<p align="center">
  <img src="assets/figures/github_scenario_difficulty.svg" width="96%" alt="Scenario-level benchmark difficulty">
</p>

### Stage 3 Leaderboard Preview

Each row couples a compact Stage 2 composite bar with aligned Stage 2/Stage 3 metrics and paper/code/dataset links where reliable links are available. The full 165-algorithm version is in [docs/benchmark_leaderboard.md](docs/benchmark_leaderboard.md).

| Rank | Algorithm | S2 composite bar | S2C | S2 SR | S2 SPC | S3C | S3 SR | S3 SPC | Links |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 001 | **LM-Nav** | <img src="assets/bars/stage3/001_lm-nav.svg" width="260" alt="LM-Nav Stage 2 composite bar"> | 0.882 | 99.3% | 0.792 | 0.915 | 98.9% | 0.866 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-001-lm-nav) |
| 002 | **IPP-MARL** | <img src="assets/bars/stage3/002_ipp-marl.svg" width="260" alt="IPP-MARL Stage 2 composite bar"> | 0.820 | 93.5% | 0.738 | 0.813 | 92.2% | 0.745 | [![Code](https://img.shields.io/badge/Code-GitHub-181717.svg?logo=github)](https://github.com/dmar-bonn/ipp-marl) [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-002-ipp-marl) |
| 003 | **ViPlanner** | <img src="assets/bars/stage3/003_viplanner.svg" width="260" alt="ViPlanner Stage 2 composite bar"> | 0.763 | 87.0% | 0.661 | 0.797 | 87.4% | 0.733 | [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/ICRA57147.2024.10610025) [![Code](https://img.shields.io/badge/Code-GitHub-181717.svg?logo=github)](https://github.com/leggedrobotics/viplanner) [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-003-viplanner) |
| 004 | **ViNT** | <img src="assets/bars/stage3/004_vint.svg" width="260" alt="ViNT Stage 2 composite bar"> | 0.807 | 87.4% | 0.753 | 0.771 | 85.9% | 0.693 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-004-vint) |
| 005 | **A3C** | <img src="assets/bars/stage3/005_a3c.svg" width="260" alt="A3C Stage 2 composite bar"> | 0.781 | 88.1% | 0.678 | 0.769 | 83.7% | 0.698 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-005-a3c) |
| 006 | **DQN** | <img src="assets/bars/stage3/006_dqn.svg" width="260" alt="DQN Stage 2 composite bar"> | 0.794 | 96.6% | 0.738 | 0.769 | 92.2% | 0.731 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-006-dqn) |
| 007 | **ADTG** | <img src="assets/bars/stage3/007_adtg.svg" width="260" alt="ADTG Stage 2 composite bar"> | 0.742 | 84.3% | 0.646 | 0.762 | 85.6% | 0.674 | [![arXiv](https://img.shields.io/badge/arXiv-2410.10766-b31b1b.svg)](https://arxiv.org/abs/2410.10766) [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-007-adtg) |
| 008 | **BC** | <img src="assets/bars/stage3/008_bc.svg" width="260" alt="BC Stage 2 composite bar"> | 0.785 | 85.8% | 0.729 | 0.759 | 85.6% | 0.679 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-008-bc) |
| 009 | **Bayesian Planning** | <img src="assets/bars/stage3/009_bayesian-planning.svg" width="260" alt="Bayesian Planning Stage 2 composite bar"> | 0.777 | 96.3% | 0.591 | 0.756 | 93.7% | 0.575 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-009-bayesian-planning) |
| 010 | **RT-2** | <img src="assets/bars/stage3/010_rt-2.svg" width="260" alt="RT-2 Stage 2 composite bar"> | 0.770 | 88.7% | 0.667 | 0.754 | 84.1% | 0.689 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-010-rt-2) |
| 011 | **DeepGait** | <img src="assets/bars/stage3/011_deepgait.svg" width="260" alt="DeepGait Stage 2 composite bar"> | 0.757 | 85.4% | 0.660 | 0.752 | 83.3% | 0.673 | [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/LRA.2020.2979660) [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-011-deepgait) |
| 012 | **GAIL** | <img src="assets/bars/stage3/012_gail.svg" width="260" alt="GAIL Stage 2 composite bar"> | 0.790 | 86.2% | 0.729 | 0.752 | 84.4% | 0.663 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-012-gail) |
| 013 | **TERP** | <img src="assets/bars/stage3/013_terp.svg" width="260" alt="TERP Stage 2 composite bar"> | 0.761 | 85.2% | 0.665 | 0.751 | 83.7% | 0.659 | [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/ICRA46639.2022.9812238) [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-013-terp) |
| 014 | **WROOM** | <img src="assets/bars/stage3/014_wroom.svg" width="260" alt="WROOM Stage 2 composite bar"> | 0.745 | 85.3% | 0.640 | 0.750 | 85.2% | 0.647 | [![arXiv](https://img.shields.io/badge/arXiv-2404.08855-b31b1b.svg)](https://arxiv.org/abs/2404.08855) [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-014-wroom) |
| 015 | **HG-DAgger** | <img src="assets/bars/stage3/015_hg-dagger.svg" width="260" alt="HG-DAgger Stage 2 composite bar"> | 0.786 | 85.4% | 0.728 | 0.749 | 83.7% | 0.665 | [![Data](https://img.shields.io/badge/Data-sets-5B8E7D.svg)](#resources-datasets-and-benchmarks) [![CSV](https://img.shields.io/badge/CSV-rank-7C6A9C.svg)](docs/benchmark_leaderboard.md#stage3-015-hg-dagger) |

Full benchmark page: [docs/benchmark.md](docs/benchmark.md).

---

<a id="taxonomy-snapshot"></a>
## Taxonomy Snapshot

The survey uses a four-axis organization rather than a single hierarchy: functional pipeline stage, algorithmic paradigm, targeted off-road challenge, and evaluation setting.

<p align="center">
  <img src="assets/figures/github_taxonomy_landscape.svg" width="96%" alt="Four-axis taxonomy landscape">
</p>

| Axis | Dominant pattern |
|---|---|
| Pipeline | Path/motion planning accounts for 412 of 580 papers. |
| Paradigm | Classical/model-based methods remain largest (307), with learning and hybrid work now comparable. |
| Evaluation | Simulation benchmarks dominate (406), while real datasets remain underused (170). |

Full statistics: [docs/taxonomy.md](docs/taxonomy.md).

---

<a id="featured-papers"></a>
## Featured Papers

Representative entries from the full 580-paper catalog. See [docs/paper_catalog.md](docs/paper_catalog.md) for the complete badge-style list.

<a id="foundational-off-road-navigation"></a>
### Foundational Off-Road Navigation

- **[Autonomous Robots'05] Obstacle detection and terrain classification for autonomous off-road navigation**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1023/B:AURO.0000047286.62481.1d)

- **[TRO'05] Fast replanning for navigation in unknown terrain**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/TRO.2004.838026)

- **[IJRR'10] Learning from Demonstration for Autonomous Navigation in Complex Unstructured Terrain**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1177/0278364910369715)

- **[TRO'05] Vibration-based terrain classification for planetary exploration rovers**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/TRO.2005.855994)

- **[JFR'09] Terrain Adaptive Navigation for Planetary Rovers**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1002/rob.20292)

<a id="terrain-representation-and-traversability"></a>
### Terrain Representation and Traversability

- **[RA-L'22] GA-Nav: Efficient Terrain Segmentation for Robot Navigation in Unstructured Outdoor Environments**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/LRA.2022.3187278)

- **[ICRA'23] V-STRONG: Visual Self-Supervised Traversability Learning for Off-road Navigation**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/ICRA57147.2024.10611227)

- **[RA-L'21] BADGR: An Autonomous Self-Supervised Learning-Based Navigation System**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/LRA.2021.3057023)

- **[arXiv'24] Learning-based Traversability Costmap for Autonomous Off-road Navigation**  
  [![arXiv](https://img.shields.io/badge/arXiv-2406.08187-b31b1b.svg)](https://arxiv.org/abs/2406.08187)

- **[IROS'21] Risk Averse Bayesian Reward Learning for Autonomous Navigation from Human Demonstration**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/IROS51168.2021.9635835)

<a id="search-sampling-and-optimization"></a>
### Search, Sampling, and Optimization

- **[RAS'12] Path Planning with Variable-Fidelity Terrain Assessment**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/IROS.2010.5652621)

- **[RAS'16] Feasible acceleration count: A novel dynamic stability metric and its use in incremental motion planning on uneven terrain**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1016/j.robot.2015.11.007)

- **[T-ASE'22] R2-RRT*: Reliability-Based Robust Mission Planning of Off-Road Autonomous Ground Vehicle Under Uncertain Terrain Environment**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/TASE.2021.3050762)

- **[RAS'24] 3D traversability analysis and path planning based on mechanical effort for UGVs in forest environments**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1016/j.robot.2023.104560)

- **[IROS'10] Passivity-based Model Predictive Control for Mobile Robot Navigation Planning in Rough Terrains**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/IROS.2010.5650821)

<a id="learning-based-and-hybrid-planning"></a>
### Learning-Based and Hybrid Planning

- **[ICRA'23] Learning Risk-Aware Costmaps via Inverse Reinforcement Learning for Off-Road Navigation**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/ICRA48891.2023.10161268)

- **[ICRA'22] Fast Footstep Planning on Uneven Terrain Using Deep Sequential Models**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/ICRA46639.2022.9812264)

- **[RA-L'24] Traversability-Aware Adaptive Optimization for Path Planning and Control in Mountainous Terrain**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/LRA.2024.3387042)

- **[CASE'24] Autonomous Visual Navigation for Quadruped Robot in Farm Operation**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/CASE59546.2024.10711780)

- **[ICRA'23] Learning-based Uncertainty-aware Navigation in 3D Off-Road Terrains**  
  [![Paper](https://img.shields.io/badge/Paper-DOI-4B5D67.svg)](https://doi.org/10.1109/ICRA48891.2023.10161543)

---

<a id="code-datasets-and-benchmarks"></a>
## Code, Datasets, and Benchmarks

<a id="resources-terrain-representation-and-traversability"></a>
### Terrain Representation and Traversability

- **[Code'14] grid_map** - *Universal grid map library for mobile robots and 2.5D terrain representations*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ANYbotics/grid_map)

- **[Code'22] elevation_mapping_cupy** - *GPU-accelerated elevation mapping for legged and field robots*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/leggedrobotics/elevation_mapping_cupy)

- **[Code'24] TravBlox** - *Traversability mapping with block/voxel terrain representations*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/LTU-RAI/TravBlox)

- **[Code'24] neural_elevation_models** - *Neural elevation models for terrain mapping and downstream planning*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/adamdai/neural_elevation_models)

<a id="resources-classical-and-optimization-based-planning"></a>
### Classical and Optimization-Based Planning

- **[Code'21] FAR Planner** - *Fast autonomous exploration and navigation in complex environments*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/MichaelFYang/far_planner)

- **[Code'21] TARE Planner** - *Terrain-aware autonomous exploration planner*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/caochao39/tare_planner)

- **[Code'23] terrain-navigation** - *Terrain-aware global and local navigation stack*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ethz-asl/terrain-navigation)

- **[Code'22] mppi_numba** - *Fast MPPI implementation for sampling-based optimal control*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/mit-acl/mppi_numba)

- **[Code'21] art_planner** - *Autonomous robot terrain planning for legged systems*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/leggedrobotics/art_planner)

<a id="resources-learning-based-navigation"></a>
### Learning-Based Navigation

- **[Code'24] ViPlanner** - *Visual navigation planner for legged robots and complex terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/leggedrobotics/viplanner)

- **[Code'24] DTG** - *Learning-based terrain navigation resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/jingGM/DTG)

- **[Code'24] PoseEnhancedSSVN** - *Pose-enhanced self-supervised visual navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ameyarsalvi/PoseEnhancedSSVN)

- **[Code'25] Trailblazer** - *Satellite and LiDAR resources for trail-aware off-road navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/unmannedlab/Trailblazer)

<a id="resources-datasets-and-benchmarks"></a>
### Datasets and Benchmarks

- **[Dataset'21] RELLIS-3D** - *Multimodal off-road dataset for semantic terrain understanding*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/unmannedlab/RELLIS-3D) [![Data](https://img.shields.io/badge/Data-dataset-5B8E7D.svg)](https://github.com/unmannedlab/RELLIS-3D)

- **[Dataset'19] RUGD** - *Robot unstructured ground driving dataset for off-road semantic segmentation*  
  [![Data](https://img.shields.io/badge/Data-dataset-5B8E7D.svg)](http://rugd.vision/) [![Website](https://img.shields.io/badge/Website-page-0A66C2.svg)](http://rugd.vision/)

- **[Dataset'22] TartanDrive** - *Large-scale real-world dataset for off-road dynamics modeling*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/castacks/tartan_drive) [![Data](https://img.shields.io/badge/Data-dataset-5B8E7D.svg)](https://github.com/castacks/tartan_drive)

- **[Dataset'22] GO Stanford** - *Off-road Jackal dataset with forest, rock trail, and grass terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/saurabh1002/GO_Stanford) [![Data](https://img.shields.io/badge/Data-dataset-5B8E7D.svg)](https://github.com/saurabh1002/GO_Stanford)

- **[Benchmark'22] PUTN** - *Traversability prediction and planning benchmark resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/jianzhuozhuTHU/putn) [![Benchmark](https://img.shields.io/badge/Benchmark-suite-7C6A9C.svg)](https://github.com/jianzhuozhuTHU/putn)

For the extended awesome-style resource index, see [docs/resource_index.md](docs/resource_index.md).

---

<a id="citation"></a>
## Citation

Please cite the original papers, datasets, and software repositories listed above. Companion survey citation metadata will be updated after publication.

```bibtex
@misc{awesome_offroad_path_planning_2026,
  title        = {Awesome Off-Road Path Planning},
  year         = {2026},
  howpublished = {\url{https://github.com/ConPandada/awesome-offroad-path-planning}},
}
```

## License

This curated list and accompanying metadata are released under [CC BY 4.0](LICENSE). Individual papers, datasets, codebases, and figures retain their original licenses.
