# Benchmark

The companion benchmark evaluates **165 algorithms** across **223,000+ planning tasks** under a unified simulator/costmap protocol.

<p align="center">
  <img src="../assets/figures/github_benchmark_overview.svg" width="96%" alt="Benchmark overview">
</p>

<p align="center">
  <img src="../assets/figures/github_scenario_difficulty.svg" width="96%" alt="Scenario-level benchmark difficulty">
</p>

## Design Summary

| Stage | Purpose | Scale |
|---|---|---:|
| Stage 1 | Functional validation on benign maps | 165 algorithms |
| Stage 2 | Multi-scenario synthetic stress test | 36 scenarios, 178,200 tasks |
| Stage 3 | Real-world-derived dataset validation | 9 scenarios, 44,550 tasks |

## Key Results

- Learning-based methods lead at the category level in both Stage 2 and Stage 3.
- The top 10 individual algorithms span multiple paradigms, supporting a No-Free-Lunch view of off-road planning.
- Compound-stress scenarios reduce even strong methods substantially, exposing generalization limits.
- Stage 2 and Stage 3 rankings transfer robustly, supporting the staged evaluation protocol.

## Evidence Layers

| Layer | Artifact | Use |
|---|---|---|
| Aggregate rankings | `stage2_algorithm_ranking.csv`, `stage3_algorithm_ranking.csv` | Compare algorithm-level success, path efficiency, computation efficiency, robustness, and tail performance. |
| Scenario summaries | `github_scenario_difficulty.svg` | Inspect which terrain and visibility stressors drive performance collapse. |
| Web leaderboard | `benchmark_leaderboard.md` | Browse each algorithm as one row with benchmark values and available paper/code links. |
| Paper-format figures | `assets/figures/` | Use the publication figures for manuscript-level interpretation and visual comparison. |

## Rich GitHub Leaderboard

For web browsing, the primary Stage 3 leaderboard is a borderless awesome-list view: one algorithm per row, with a compact benchmark bar and reliable Paper/Code/Datasets/Benchmark links.

[![Open Leaderboard](https://img.shields.io/badge/Open-165%20algorithm%20leaderboard-5B8E7D.svg)](benchmark_leaderboard.md)

## Stage 2 Top 20

| Rank | Algorithm | Composite | SR | SPL | SPC | Time |
|---:|---|---:|---:|---:|---:|---:|
| 1 | LM-Nav | 0.882 | 99.3% | 0.953 | 0.792 | 64 ms |
| 2 | World Models | 0.828 | 88.2% | 0.863 | 0.781 | 21 ms |
| 3 | IPP-MARL | 0.820 | 93.5% | 0.886 | 0.738 | 129 ms |
| 4 | ViNT | 0.807 | 87.4% | 0.848 | 0.753 | 26 ms |
| 5 | Self-Supervised RL | 0.798 | 85.6% | 0.833 | 0.751 | 22 ms |
| 6 | DQN | 0.794 | 96.6% | 0.838 | 0.738 | 99 ms |
| 7 | GAIL | 0.790 | 86.2% | 0.838 | 0.729 | 30 ms |
| 8 | Dreamer | 0.790 | 83.3% | 0.822 | 0.749 | 18 ms |
| 9 | End-to-End CNN | 0.790 | 85.5% | 0.829 | 0.739 | 25 ms |
| 10 | GNM | 0.787 | 85.2% | 0.825 | 0.738 | 24 ms |
| 11 | HG-DAgger | 0.786 | 85.4% | 0.831 | 0.728 | 28 ms |
| 12 | BC | 0.785 | 85.8% | 0.829 | 0.729 | 28 ms |
| 13 | Imitation Learning | 0.783 | 85.5% | 0.834 | 0.719 | 31 ms |
| 14 | Inverse RL | 0.783 | 84.5% | 0.827 | 0.725 | 26 ms |
| 15 | A3C | 0.781 | 88.1% | 0.865 | 0.678 | 66 ms |
| 16 | Bayesian Planning | 0.777 | 96.3% | 0.948 | 0.591 | 374 ms |
| 17 | RT-2 | 0.770 | 88.7% | 0.855 | 0.667 | 77 ms |
| 18 | Lower Bound Tree | 0.770 | 100.0% | 0.982 | 0.550 | 8942 ms |
| 19 | DTG | 0.764 | 86.5% | 0.840 | 0.670 | 60 ms |
| 20 | ViPlanner | 0.763 | 87.0% | 0.846 | 0.661 | 71 ms |

Full ranking: [`data/stage2_algorithm_ranking.csv`](../data/stage2_algorithm_ranking.csv)

## Stage 3 Top 20

| Rank | Algorithm | Composite | SR | SPL | SPC | Time |
|---:|---|---:|---:|---:|---:|---:|
| 1 | LM-Nav | 0.915 | 98.9% | 0.952 | 0.866 | 61 ms |
| 2 | IPP-MARL | 0.813 | 92.2% | 0.866 | 0.745 | 280 ms |
| 3 | ViPlanner | 0.797 | 87.4% | 0.847 | 0.733 | 58 ms |
| 4 | ViNT | 0.771 | 85.9% | 0.832 | 0.693 | 76 ms |
| 5 | A3C | 0.769 | 83.7% | 0.825 | 0.698 | 59 ms |
| 6 | DQN | 0.769 | 92.2% | 0.797 | 0.731 | 223 ms |
| 7 | ADTG | 0.762 | 85.6% | 0.833 | 0.674 | 91 ms |
| 8 | BC | 0.759 | 85.6% | 0.823 | 0.679 | 85 ms |
| 9 | Bayesian Planning | 0.756 | 93.7% | 0.921 | 0.575 | 586 ms |
| 10 | RT-2 | 0.754 | 84.1% | 0.805 | 0.689 | 70 ms |
| 11 | DeepGait | 0.752 | 83.3% | 0.815 | 0.673 | 101 ms |
| 12 | GAIL | 0.752 | 84.4% | 0.823 | 0.663 | 92 ms |
| 13 | TERP | 0.751 | 83.7% | 0.825 | 0.659 | 96 ms |
| 14 | WROOM | 0.750 | 85.2% | 0.834 | 0.647 | 113 ms |
| 15 | HG-DAgger | 0.749 | 83.7% | 0.816 | 0.665 | 84 ms |
| 16 | Imitation Learning | 0.746 | 84.4% | 0.824 | 0.650 | 104 ms |
| 17 | End-to-End CNN | 0.743 | 82.6% | 0.801 | 0.670 | 73 ms |
| 18 | Terrain-Aware RL | 0.742 | 85.9% | 0.831 | 0.636 | 147 ms |
| 19 | Lower Bound Tree | 0.740 | 100.0% | 0.982 | 0.501 | 11386 ms |
| 20 | GNM | 0.736 | 82.6% | 0.796 | 0.659 | 80 ms |

Full ranking: [`data/stage3_algorithm_ranking.csv`](../data/stage3_algorithm_ranking.csv)

## Paper-Format Figures

<p align="center">
  <img src="../assets/figures/stage2_ranking.png" width="92%" alt="Stage 2 full ranking">
</p>

<p align="center">
  <img src="../assets/figures/algorithm_scenario_heatmap.png" width="82%" alt="Algorithm by scenario heatmap">
</p>

<p align="center">
  <img src="../assets/figures/stage3_ranking.png" width="92%" alt="Stage 3 full ranking">
</p>

<p align="center">
  <img src="../assets/figures/no_free_lunch.png" width="92%" alt="No Free Lunch analysis">
</p>

## Metrics

- **SR**: success rate.
- **SPL**: success weighted by path length efficiency.
- **SPC**: success weighted by planning computation efficiency.
- **Composite**: variance-balanced geometric mean of SPL and SPC.
- **Robustness/CVaR20**: worst-case and tail-performance summaries across scenarios.
