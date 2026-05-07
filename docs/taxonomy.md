# Taxonomy

The survey corpus contains **580 papers** from **2005-2025** and is organized with a four-axis orthogonal taxonomy.

## Axis 1: Functional Pipeline Stage

| Code | Label | Count | Share |
|---|---|---:|---:|
| 1.1 | Perception & Terrain Modeling | 100 | 17.2% |
| 1.2 | Path/Motion Planning | 412 | 71.0% |
| 1.3 | Execution & Control | 68 | 11.7% |

## Axis 2: Algorithmic Paradigm

| Code | Label | Count | Share |
|---|---|---:|---:|
| 2.1 | Classical/Model-based | 307 | 52.9% |
| 2.2 | Learning-based | 137 | 23.6% |
| 2.3 | Hybrid Approaches | 136 | 23.4% |

## Axis 3: Targeted Off-Road Challenge

Papers may address multiple challenges.

| Label | Count |
|---|---:|
| Terrain Uncertainty & Risk | 507 |
| Vehicle-Terrain Dynamics | 305 |
| Adaptation & Generalization | 220 |
| Multi-Agent Coordination | 41 |

## Axis 4: Evaluation Setting

| Code | Label | Count | Share |
|---|---|---:|---:|
| 4.1 | Simulation Benchmarks | 406 | 70.0% |
| 4.2 | Real Datasets | 170 | 29.3% |
| 4.3 | Competitions | 4 | 0.7% |

## Main Method Categories

| Label | Count |
|---|---:|
| Local/Trajectory Refinement | 126 |
| Global Path Planning | 108 |
| Terrain and Dynamics Learning | 106 |
| Policy Learning | 61 |
| Terrain Modeling and Traversability Assessment | 39 |
| Uncertainty and Risk Handling | 34 |
| Multi-Agent Coordination | 28 |
| Online Perception | 27 |
| Replanning & Recovery | 16 |
| Evaluation and Benchmarking | 14 |
| Unknown | 9 |
| Physics-Constrained Learning | 4 |
| Online Perception: Sensor Fusion (LiDAR, Camera, IMU) for Unknown Terrain | 3 |
| Online Perception: Sensor Fusion | 3 |
| Behavioral Adaptation | 1 |

## Evaluation Metrics Reported in the Corpus

| Label | Count |
|---|---:|
| Path/trajectory quality | 517 |
| Efficiency & resources | 389 |
| Task success & feasibility | 253 |
| Safety | 129 |
| Robustness & generalization | 90 |
| Perception/traversability quality (if included) | 68 |
| Uncertainty & risk modeling | 44 |
| Multi-agent coordination (if included) | 17 |

## Task Types

| Label | Count |
|---|---:|
| Point-to-point navigation | 474 |
| Coverage | 42 |
| Exploration / IPP | 22 |
| Multi-agent coordination | 14 |
| Exploration / IPP; Multi-agent coordination | 7 |
| Exploration / IPP; Point-to-point navigation | 2 |
| Multi-agent coordination; Point-to-point navigation | 2 |
| Coverage; Multi-agent coordination | 2 |
| Point-to-point navigation; Exploration / IPP | 2 |
| Exploration / IPP; Coverage | 1 |

## Machine-Readable Data

- [`data/corpus.csv`](../data/corpus.csv)
- [`data/taxonomy_statistics.json`](../data/taxonomy_statistics.json)
