# Data Files

Machine-readable exports used by the repository.

| File | Rows | Description |
|---|---:|---|
| `corpus.csv` | 580 | Survey corpus metadata with DOI, taxonomy axes, method family, and evaluation metadata. |
| `stage2_algorithm_ranking.csv` | 165 | Stage 2 synthetic stress-test ranking. |
| `stage3_algorithm_ranking.csv` | 165 | Stage 3 real-world-derived costmap ranking. |
| `taxonomy_statistics.json` | - | Aggregated statistics for the four-axis taxonomy. |

## Corpus Fields

| Field | Meaning |
|---|---|
| `id` | Corpus identifier. |
| `year` | Publication year when available. |
| `title` | Paper title. |
| `doi`, `doi_url` | DOI metadata and DOI URL. |
| `method_family` | Method-family label from the survey extraction. |
| `pipeline_axis` | Functional pipeline axis label. |
| `paradigm_axis` | Algorithmic paradigm axis label. |
| `challenge_axis` | Targeted off-road challenge axis label. |
| `evaluation_axis` | Evaluation-setting axis label. |
| `main_category`, `subcategory` | Method category labels used in the survey. |
| `benchmark_type`, `benchmark_task`, `benchmark_environment` | Evaluation metadata extracted from the surveyed paper. |

## Ranking Fields

| Field | Meaning |
|---|---|
| `rank` | Rank by composite score. |
| `algorithm` | Algorithm name. |
| `success_rate` | Mean success rate. |
| `mean_spl` | Mean Success weighted by Path Length. |
| `mean_spc` | Mean Success weighted by Planning Computation. |
| `composite` | Variance-balanced geometric mean score. |
| `computation_time_mean` | Mean computation time in milliseconds. |
| `robustness` | Scenario-level robustness score. |
| `cvar20` | Tail-performance summary over the worst 20% scenarios. |
| `n_episodes`, `n_success` | Evaluation episode count and number of successful episodes. |
