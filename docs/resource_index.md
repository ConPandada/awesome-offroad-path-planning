# Curated Resource Index

A curated list of papers, code, datasets, benchmarks, and resources on path planning for off-road autonomous navigation.


## Table of Contents
- [Terrain Representation and Traversability](#terrain-representation-and-traversability)
  - [Geometric and Elevation Mapping](#geometric-and-elevation-mapping)
  - [Semantic and Learning-based Traversability](#semantic-and-learning-based-traversability)
  - [Terrain Dynamics and Uncertainty](#terrain-dynamics-and-uncertainty)
- [Classical Off-Road Planning](#classical-off-road-planning)
  - [Search-based Planning](#search-based-planning)
  - [Sampling-based Planning](#sampling-based-planning)
  - [Optimization and MPC](#optimization-and-mpc)
  - [Reactive and Local Navigation](#reactive-and-local-navigation)
- [Learning-based Off-Road Planning](#learning-based-off-road-planning)
  - [Self-supervised and Imitation Learning](#self-supervised-and-imitation-learning)
  - [Reinforcement Learning](#reinforcement-learning)
  - [Foundation and Vision-Language Navigation](#foundation-and-vision-language-navigation)
- [Decision-Theoretic and Multi-Robot Planning](#decision-theoretic-and-multi-robot-planning)
  - [Risk-aware and Belief-space Planning](#risk-aware-and-belief-space-planning)
  - [Informative and Multi-Agent Planning](#informative-and-multi-agent-planning)
- [Benchmarks and Evaluation Platforms](#benchmarks-and-evaluation-platforms)
- [Datasets](#datasets)
- [Core Libraries and Toolkits](#core-libraries-and-toolkits)
- [Citations](#citations)

---

<a id="terrain-representation-and-traversability"></a>
## Terrain Representation and Traversability

> Terrain representation is part of the planner in off-road navigation: the same geometric region can have different traversal cost depending on slope, roughness, vegetation, soil, uncertainty, and platform mobility.

<a id="geometric-and-elevation-mapping"></a>
### Geometric and Elevation Mapping

> 2.5D/3D terrain representations, elevation maps, occupancy-height maps, and traversability layers used as planning substrates.

- **[Code'14] grid_map** - *Universal grid map library for mobile robots and 2.5D terrain representations*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ANYbotics/grid_map)

- **[Code'22] elevation_mapping_cupy** - *GPU-accelerated elevation mapping for legged and field robots*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/leggedrobotics/elevation_mapping_cupy)

- **[Code'24] TravBlox** - *Traversability mapping with block/voxel terrain representations*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/LTU-RAI/TravBlox)

- **[Code'24] neural_elevation_models** - *Neural elevation models for terrain mapping and downstream planning*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/adamdai/neural_elevation_models)

- **[Code'18] ohm** - *Occupancy-height mapping library for robotic navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/csiro-robotics/ohm)

<a id="semantic-and-learning-based-traversability"></a>
### Semantic and Learning-based Traversability

> Learning-enabled terrain semantics and traversability estimation for costmap construction, safety filtering, and planner conditioning.

- **[Dataset'21] RELLIS-3D** - *Multimodal off-road dataset for semantic terrain understanding*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/unmannedlab/RELLIS-3D)

- **[Dataset'19] RUGD** - *Robot unstructured ground driving dataset for off-road semantic segmentation*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](http://rugd.vision/)

- **[Benchmark'22] PUTN** - *Traversability prediction and planning benchmark resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/jianzhuozhuTHU/putn)

- **[Code'24] CAHSOR** - *Context-aware slip and traversability estimation for off-road autonomy*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/AnujPokhrel/CAHSOR)

- **[Dataset'22] GO Stanford** - *Off-road multimodal data from forest, rocky trail, and grass terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/saurabh1002/GO_Stanford)

<a id="terrain-dynamics-and-uncertainty"></a>
### Terrain Dynamics and Uncertainty

> Off-road planners often need terrain-dependent dynamics, slip, uncertainty estimates, and learned models of vehicle-terrain interaction.

- **[Dataset'22] TartanDrive** - *Large-scale real-world dataset for off-road dynamics modeling*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/castacks/tartan_drive)

- **[Dataset'24] TartanDrive 2.0** - *High-speed off-road driving data with multi-LiDAR sensing*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/castacks/tartan_drive)

- **[Code'24] multiterrain-gp-model** - *Gaussian-process modeling across multiple terrain types*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/RIVeR-Lab/multiterrain-gp-model)

- **[Code'24] gp-navigation** - *Gaussian-process navigation with terrain uncertainty*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/abeleinin/gp-navigation)

- **[Code'23] tradyn** - *Terrain dynamics resources for off-road planning and control*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/EmbodiedVision/tradyn)

---

<a id="classical-off-road-planning"></a>
## Classical Off-Road Planning

> Classical planners remain central in off-road autonomy because they expose interpretable costs, constraints, collision checks, and failure mechanisms under terrain stress.

<a id="search-based-planning"></a>
### Search-based Planning

> Graph search, lattice search, frontier search, and terrain-aware exploration planners for costmap or elevation-map navigation.

- **[Code'21] FAR Planner** - *Fast autonomous exploration and navigation in complex environments*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/MichaelFYang/far_planner)

- **[Code'21] TARE Planner** - *Terrain-aware autonomous exploration planner*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/caochao39/tare_planner)

- **[Code'23] terrain-navigation** - *Terrain-aware global and local navigation stack*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ethz-asl/terrain-navigation)

- **[Code'24] MGGPlanner** - *Graph-based planning for complex and unstructured environments*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/MISTLab/MGGPlanner)

- **[Code'24] code_planner** - *Search/planning codebase for off-road and uneven-terrain navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ssssuxin/code_planner)

<a id="sampling-based-planning"></a>
### Sampling-based Planning

> RRT/PRM-style planners, contact-space planners, and exploration planners where terrain constraints shape sampling and edge validation.

- **[Code'20] Traversability-Based Contact-Space Planner** - *Contact-space planning with traversability constraints*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/UM-ARM-Lab/Traversability-Based-Contact-Space-Planner)

- **[Code'23] uneven_planner** - *Sampling and planning on uneven terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ZJU-FAST-Lab/uneven_planner)

- **[Code'23] Open3DExplorer** - *3D exploration planning in unstructured environments*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/HITSZ-NRSL/Open3DExplorer)

- **[Code'23] SEAP** - *Exploration and sampling-based planning resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/SDU-AIR-Group/SEAP)

<a id="optimization-and-mpc"></a>
### Optimization and MPC

> Optimization-based planners, MPPI/MPC methods, trajectory optimization, and whole-body planning under terrain and dynamics constraints.

- **[Code'22] mppi_numba** - *Fast MPPI implementation for sampling-based optimal control*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/mit-acl/mppi_numba)

- **[Code'21] art_planner** - *Autonomous robot terrain planning for legged systems*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/leggedrobotics/art_planner)

- **[Code'24] history-aware-planner** - *History-aware planning for terrain-dependent navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/sdwyc/history-aware-planner)

- **[Code'22] CPG_Foothold_Planning** - *Foothold planning resources for legged locomotion*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/marmotlab/CPG_Foothold_Planning)

- **[Code'23] mini-cheetah-hopping** - *Optimization/control resources for legged rough-terrain motion*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/nolie-rolie/mini-cheetah-hopping)

<a id="reactive-and-local-navigation"></a>
### Reactive and Local Navigation

> Local planners and reactive safety layers for collision avoidance, short-horizon control, and fallback behavior in cluttered terrain.

- **[Code'21] CLF Reactive Planning** - *Reactive planning system based on control Lyapunov functions*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/UMich-BipedLab/CLF_reactive_planning_system)

- **[Code'20] vox_nav** - *Voxel-based navigation framework for ground robots*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/NMBURobotics/vox_nav)

- **[Code'17] tmplanner** - *Terrain mapping and planning resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ethz-asl/tmplanner)

- **[Code'17] gerona** - *Graph and navigation resources for mobile robots*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/cogsys-tuebingen/gerona)

---

<a id="learning-based-off-road-planning"></a>
## Learning-based Off-Road Planning

> Learning-based planners use data to estimate terrain costs, adapt to new surfaces, imitate expert navigation, or learn policies under off-road uncertainty.

<a id="self-supervised-and-imitation-learning"></a>
### Self-supervised and Imitation Learning

> Methods that learn traversability, affordance, or navigation behavior from demonstrations, proprioception, self-supervision, and real robot experience.

- **[Code'24] ViPlanner** - *Visual navigation planner for legged robots and complex terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/leggedrobotics/viplanner)

- **[Code'24] DTG** - *Learning-based terrain navigation resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/jingGM/DTG)

- **[Code'24] PoseEnhancedSSVN** - *Pose-enhanced self-supervised visual navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ameyarsalvi/PoseEnhancedSSVN)

- **[Code'24] FtFoot** - *Foothold and terrain-aware learning resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/yurimjeon1892/FtFoot)

<a id="reinforcement-learning"></a>
### Reinforcement Learning

> Reinforcement-learning and active-learning systems for exploration, coverage, off-road control, and long-horizon navigation.

- **[Code'25] OpenBallBot-RL** - *Reinforcement learning resources for ballbot navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/salehiac/OpenBallBot-RL)

- **[Code'25] ipp-rl-gen** - *RL-based informative path planning generation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/dmar-bonn/ipp-rl-gen)

- **[Code'23] ipp-marl** - *Multi-agent reinforcement learning for informative path planning*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/dmar-bonn/ipp-marl)

- **[Code'23] ipp-al-framework** - *Active-learning framework for informative path planning*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/dmar-bonn/ipp-al-framework)

<a id="foundation-and-vision-language-navigation"></a>
### Foundation and Vision-Language Navigation

> Emerging systems that use foundation models, remote sensing, or visual-language representations to improve terrain understanding and navigation policy transfer.

- **[Code'25] Trailblazer** - *Satellite and LiDAR resources for trail and off-road navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-code/data-181717.svg?logo=github)](https://github.com/unmannedlab/Trailblazer)

- **[Code'24] GA-Nav resources** - *Generalizable off-road navigation data and learning resources*  
  [![Website](https://img.shields.io/badge/Website-page-0A66C2.svg)](https://gamma.umd.edu/offroad)

- **[Code'25] UAV-CAPG** - *Coverage path generation for mountainous environments*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/goyasq/UAV-CAPG-Mountainous-Coverage)

---

<a id="decision-theoretic-and-multi-robot-planning"></a>
## Decision-Theoretic and Multi-Robot Planning

> Decision-theoretic planners reason about uncertainty, risk, information value, and coordination rather than only optimizing a single deterministic path.

<a id="risk-aware-and-belief-space-planning"></a>
### Risk-aware and Belief-space Planning

> Risk-aware, Bayesian, POMDP/MDP-style, and uncertainty-aware planning for terrain ambiguity and safety-critical deployment.

- **[Code'22] Mission-Oriented GP Motion Planning** - *Gaussian-process planning for mission-oriented field autonomy*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/RobustFieldAutonomyLab/Mission-Oriented-GP-Motion-Planning)

- **[Code'24] gp-navigation** - *Uncertainty-aware terrain navigation with Gaussian processes*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/abeleinin/gp-navigation)

- **[Code'24] multiterrain-gp-model** - *Multi-terrain Gaussian-process modeling for mobility prediction*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/RIVeR-Lab/multiterrain-gp-model)

<a id="informative-and-multi-agent-planning"></a>
### Informative and Multi-Agent Planning

> Informative path planning, scouting, coverage, and multi-agent coordination in uncertain or communication-limited environments.

- **[Code'24] scouting-ipp** - *Scouting and informative path planning resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ethz-asl/scouting-ipp)

- **[Code'23] ipp-marl** - *Multi-agent RL for informative path planning*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/dmar-bonn/ipp-marl)

- **[Code'24] collaborative_loco_manipulation** - *Collaborative locomotion and manipulation for multi-robot field tasks*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/DRCL-USC/collaborative_loco_manipulation)

- **[Code'23] LS-MCPP** - *Large-scale multi-robot coverage path planning*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/reso1/LS-MCPP)

---

<a id="benchmarks-and-evaluation-platforms"></a>
## Benchmarks and Evaluation Platforms

> Benchmarks and evaluation suites for traversability, path planning, semantic terrain understanding, dynamics modeling, SLAM, and field navigation. Cross-listing with datasets is intentional.

- **[Benchmark'24] BenchNav** - *Benchmark for traversability and path planning in procedural terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/masafumiendo/benchnav)

- **[Benchmark'22] PUTN** - *Traversability prediction benchmark with planning-oriented metrics*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/jianzhuozhuTHU/putn)

- **[Benchmark'21] RELLIS-3D** - *Off-road semantic segmentation and perception benchmark*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/unmannedlab/RELLIS-3D)

- **[Benchmark'19] RUGD** - *Trail and unstructured-ground semantic segmentation benchmark*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](http://rugd.vision/)

- **[Benchmark'22] TartanDrive** - *Off-road dynamics modeling and vehicle-terrain interaction benchmark*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/castacks/tartan_drive)

- **[Benchmark'24] CAHSOR** - *Slip estimation and terrain interaction benchmark resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/AnujPokhrel/CAHSOR)

- **[Benchmark'23] BotanicGarden** - *Visual-LiDAR SLAM benchmark in garden, woods, and riverside terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/robot-pesg/BotanicGarden)

- **[Benchmark'23] SubT-MRS** - *Subterranean multi-robot SLAM and exploration dataset/benchmark*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://theairlab.org/subt-mrs/)

- **[Competition'19-21] DARPA SubT** - *Subterranean exploration and artifact detection competition*  
  [![Website](https://img.shields.io/badge/Website-benchmark-0A66C2.svg)](https://www.darpa.mil/program/darpa-subterranean-challenge)

- **[Competition'22] BARN Challenge** - *Local navigation challenge in cluttered environments*  
  [![Website](https://img.shields.io/badge/Website-benchmark-0A66C2.svg)](https://cs.gmu.edu/~xiao/Research/BARN_Challenge/)

---

<a id="datasets"></a>
## Datasets

> Public datasets for off-road path planning, terrain semantics, vehicle-terrain dynamics, SLAM/localization, planetary navigation, and transfer-learning baselines.

- **[Dataset'21] RELLIS-3D** - *Forest, trail, mud, and grass data with LiDAR, RGB, stereo, IMU, and GPS*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/unmannedlab/RELLIS-3D)

- **[Dataset'19] RUGD** - *Unstructured ground-driving images from trails, creeks, parks, and villages*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](http://rugd.vision/)

- **[Dataset'24] GND** - *Large-scale ground navigation data in campus, park, and off-road scenes*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://cs.gmu.edu/~xiao/Research/GND/)

- **[Dataset'22] GO Stanford** - *Off-road Jackal dataset with forest, rock trail, and grass terrain*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/saurabh1002/GO_Stanford)

- **[Dataset'22] TartanDrive** - *ATV off-road dynamics data on dirt, rock, grass, and hills*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/castacks/tartan_drive)

- **[Dataset'24] TartanDrive 2.0** - *High-speed rough-terrain data with multi-LiDAR sensing*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/castacks/tartan_drive)

- **[Dataset'20] ENAV-Planetary** - *Mars-analog planetary navigation dataset*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/utiasSTARS/enav-planetary-dataset)

- **[Dataset'23] BotanicGarden** - *Visual-LiDAR data across garden, woods, and riverside environments*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/robot-pesg/BotanicGarden)

- **[Dataset'24] TAIL-Plus** - *Beach and sand terrain data for wheeled and quadruped robots*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://tailrobot.github.io/)

- **[Dataset'23] SubT-MRS** - *Multi-robot subterranean data from tunnels, caves, and urban underground spaces*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://theairlab.org/subt-mrs/)

- **[Dataset'21] CERBERUS SubT** - *ANYmal subterranean datasets from DARPA SubT deployments*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/leggedrobotics/cerberus_darpa_subt_datasets)

- **[Dataset'24] IRisPath** - *Day-night off-road data with RGB, thermal, LiDAR, and IMU sensing*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/codeck313/IRisPath)

- **[Dataset'25] Trailblazer** - *Satellite and LiDAR resources for trail-aware off-road navigation*  
  [![GitHub](https://img.shields.io/badge/GitHub-data-181717.svg?logo=github)](https://github.com/unmannedlab/Trailblazer)

- **[Transfer'19] SemanticKITTI** - *Urban LiDAR segmentation baseline often used for transfer learning*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](http://www.semantic-kitti.org/)

- **[Transfer'16] Cityscapes** - *Urban stereo/RGB semantic benchmark used as a transfer baseline*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://www.cityscapes-dataset.com/)

- **[Planetary] LOLA DEM** - *Lunar elevation model for planetary surface analysis*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://pgda.gsfc.nasa.gov/products/54)

- **[Planetary] MOLA DEM** - *Mars Orbiter Laser Altimeter elevation model*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://astrogeology.usgs.gov/search/map/Mars/GlobalSurveyor/MOLA)

- **[Elevation] SRTM DEM** - *Global Earth elevation data for terrain planning and geospatial baselines*  
  [![Website](https://img.shields.io/badge/Website-data-0A66C2.svg)](https://www2.jpl.nasa.gov/srtm/)

---

<a id="core-libraries-and-toolkits"></a>
## Core Libraries and Toolkits

> General robotics libraries and toolkits that frequently support off-road mapping, localization, planning, and field deployment.

- **[Toolkit'16] ihmc-open-robotics** - *Open robotics software stack for field and humanoid robotics*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/ihmcrobotics/ihmc-open-robotics-software)

- **[Toolkit'13] hector_localization** - *Localization package used in ground robot navigation stacks*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/tu-darmstadt-ros-pkg/hector_localization)

- **[Toolkit'16] mrs_laser_map** - *Laser-map resources for mobile robot mapping and localization*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/AIS-Bonn/mrs_laser_map)

- **[Simulator'23] OffTerSim** - *Off-road terrain simulation resources*  
  [![GitHub](https://img.shields.io/badge/GitHub-code-181717.svg?logo=github)](https://github.com/dvij542/OffTerSim)

## Citations

If you find this repository useful, please consider citing the original papers, datasets, and repositories listed above. Citation metadata for the companion survey will be added after publication.

```bibtex
@misc{awesome_offroad_path_planning_2026,
  title        = {Awesome Off-Road Path Planning},
  year         = {2026},
  howpublished = {\url{https://github.com/ConPandada/awesome-offroad-path-planning}},
}
```
