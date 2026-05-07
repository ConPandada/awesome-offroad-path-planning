#!/usr/bin/env python3
"""Rebuild GitHub-facing README, catalog pages, and lightweight figures."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from textwrap import dedent

import matplotlib.pyplot as plt
import pandas as pd


REPO = Path(__file__).resolve().parents[1]
PROJECT = REPO.parent
RELEASE_REPO_URL = "https://github.com/ConPandada/awesome-offroad-path-planning"

ASSETS = REPO / "assets" / "figures"
BAR_ASSETS = REPO / "assets" / "bars" / "stage3"
DATA = REPO / "data"
DOCS = REPO / "docs"

SOURCE = PROJECT
CORPUS_XLSX = SOURCE / "processing/taxonomy_reclassification/reclassified_580_papers_clean.xlsx"
METHODS_XLSX = SOURCE / "processing/taxonomy_reclassification/papers_with_methods.xlsx"
TAXONOMY_JSON = SOURCE / "processing/taxonomy_reclassification/final_classification_statistics.json"
UNIFIED_JSON = SOURCE / "processing/unified_paper_database.json"
STAGE2_JSON = SOURCE / "results/stage2/algorithm_overall_summary.json"
STAGE3_JSON = SOURCE / "results/stage3/algorithm_overall_summary.json"
STAGE2_SCENARIO_JSON = SOURCE / "results/stage2/aggregated_per_scenario.json"
STAGE3_SCENARIO_JSON = SOURCE / "results/stage3/aggregated_per_scenario.json"
REFERENCES_TEX = SOURCE / "submit/supplementary/references_full.tex"

PALETTE = {
    "ink": "#263238",
    "muted": "#607D8B",
    "line": "#D9E2E7",
    "sand": "#F7F3EA",
    "blue": "#4E79A7",
    "teal": "#5B8E7D",
    "coral": "#C86B5C",
    "gold": "#C8A45D",
    "violet": "#7C6A9C",
    "slate": "#4B5D67",
    "green": "#6A8F5F",
}


def ensure_dirs() -> None:
    for path in (ASSETS, BAR_ASSETS, DATA, DOCS, REPO / "scripts"):
        path.mkdir(parents=True, exist_ok=True)


def load_inputs():
    corpus = pd.read_excel(CORPUS_XLSX)
    methods = pd.read_excel(METHODS_XLSX)
    with TAXONOMY_JSON.open() as f:
        taxonomy = json.load(f)
    with UNIFIED_JSON.open() as f:
        unified = json.load(f)
    with STAGE2_JSON.open() as f:
        stage2 = json.load(f)
    with STAGE3_JSON.open() as f:
        stage3 = json.load(f)
    with STAGE2_SCENARIO_JSON.open() as f:
        stage2_scenarios = json.load(f)
    with STAGE3_SCENARIO_JSON.open() as f:
        stage3_scenarios = json.load(f)
    return corpus, methods, taxonomy, unified, stage2, stage3, stage2_scenarios, stage3_scenarios


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(title).lower()).strip()


def doi_url(doi: str) -> str:
    doi = str(doi).strip()
    if not doi or doi.lower() in {"nan", "none", "not provided", "未提供"}:
        return ""
    arxiv = re.search(r"arxiv[:\s]*([0-9]{4}\.[0-9]{4,5}(?:v[0-9]+)?)", doi, re.I)
    if arxiv:
        return f"https://arxiv.org/abs/{arxiv.group(1)}"
    if doi.startswith("http"):
        return doi
    return f"https://doi.org/{doi}"


def md_escape(text: object) -> str:
    text = "" if text is None else str(text)
    return text.replace("|", "\\|").replace("\n", " ").strip()


def badge(label: str, message: str, color: str, url: str, logo: str | None = None) -> str:
    def enc(s: str) -> str:
        return (
            s.replace("%", "%25")
            .replace("-", "--")
            .replace("_", "__")
            .replace(" ", "%20")
            .replace("/", "%2F")
            .replace("#", "%23")
        )

    logo_part = f"?logo={logo}" if logo else ""
    return f"[![{label}](https://img.shields.io/badge/{enc(label)}-{enc(message)}-{color}.svg{logo_part})]({url})"


def paper_badges(doi: str = "", url: str = "") -> str:
    links = []
    link = doi_url(doi) or url
    if link:
        if "arxiv" in link.lower():
            arxiv = link.rstrip("/").split("/")[-1]
            links.append(badge("arXiv", arxiv, "b31b1b", link))
        else:
            links.append(badge("Paper", "DOI", "4B5D67", link))
    return " ".join(links)


def resource_badges(**links: str) -> str:
    out = []
    if links.get("paper"):
        out.append(badge("Paper", "link", "4B5D67", links["paper"]))
    if links.get("arxiv"):
        out.append(badge("arXiv", links["arxiv"].rstrip("/").split("/")[-1], "b31b1b", links["arxiv"]))
    if links.get("github"):
        out.append(badge("GitHub", links.get("github_label") or "code", "181717", links["github"], "github"))
    if links.get("data"):
        out.append(badge("Data", "dataset", "5B8E7D", links["data"]))
    if links.get("website"):
        out.append(badge("Website", "page", "0A66C2", links["website"]))
    if links.get("benchmark"):
        out.append(badge("Benchmark", "suite", "7C6A9C", links["benchmark"]))
    return " ".join(out)


VENUE_MAP = {
    "IEEE Trans. Robot.": "TRO",
    "IEEE Transactions on Robotics": "TRO",
    "J. Field Robot.": "JFR",
    "Journal of Field Robotics": "JFR",
    "Robot. Auton. Syst.": "RAS",
    "Robotics and Autonomous Systems": "RAS",
    "Auton. Robots": "Autonomous Robots",
    "The International Journal of Robotics Research": "IJRR",
    "IEEE Robot. Autom. Lett.": "RA-L",
    "IEEE Robotics and Automation Letters": "RA-L",
    "Science Robotics": "Sci Robotics",
    "IEEE Trans. Intell. Transp. Syst.": "T-ITS",
    "IEEE International Conference on Robotics and Automation": "ICRA",
    "Proc. IEEE Int. Conf. Robot. Autom.": "ICRA",
    "IEEE/RSJ International Conference on Intelligent Robots and Systems": "IROS",
    "Proc. Robot.: Sci. Syst.": "RSS",
    "IEEE Trans. Autom. Sci. Eng.": "T-ASE",
    "IEEE Transactions on Automation Science and Engineering": "T-ASE",
    "2022 International Conference on Robotics and Automation (ICRA)": "ICRA",
    "2024 IEEE 20th International Conference on Automation Science and Engineering (CASE)": "CASE",
    "IEEE International Conference on Automation Science and Engineering": "CASE",
    "IEEE/ASME Transactions on Mechatronics": "T-MECH",
    "IEEE Trans. Pattern Anal. Mach. Intell.": "TPAMI",
    "IEEE Transactions on Pattern Analysis and Machine Intelligence": "TPAMI",
    "IEEE Trans. Aerosp. Electron. Syst.": "T-AES",
    "IEEE Transactions on Aerospace and Electronic Systems": "T-AES",
    "IEEE Trans. Veh. Technol.": "T-VT",
    "IEEE Transactions on Vehicular Technology": "T-VT",
    "IEEE Transactions on Evolutionary Computation": "TEVC",
    "Proceedings of the IEEE": "Proc. IEEE",
}


def shorten_venue(venue: str) -> str:
    venue = str(venue or "").strip()
    if not venue:
        return ""
    for long, short in VENUE_MAP.items():
        if long in venue:
            return short
    low = venue.lower()
    patterns = [
        ("international conference on robotics and automation", "ICRA"),
        ("proc. ieee int. conf. robot. autom", "ICRA"),
        ("intelligent robots and systems", "IROS"),
        ("robotics: science and systems", "RSS"),
        ("robot.: sci. syst", "RSS"),
        ("automation science and engineering", "CASE"),
        ("robotics and automation letters", "RA-L"),
        ("ieee robot. autom. lett", "RA-L"),
        ("transactions on robotics", "TRO"),
        ("trans. robot", "TRO"),
        ("journal of field robotics", "JFR"),
        ("j. field robot", "JFR"),
        ("robotics and autonomous systems", "RAS"),
        ("robot. auton. syst", "RAS"),
        ("international journal of robotics research", "IJRR"),
        ("trans. autom. sci. eng", "T-ASE"),
        ("transactions on automation science and engineering", "T-ASE"),
        ("trans. intell. transp. syst", "T-ITS"),
        ("transactions on intelligent transportation systems", "T-ITS"),
        ("trans. veh. technol", "T-VT"),
        ("transactions on vehicular technology", "T-VT"),
        ("trans. aerosp. electron", "T-AES"),
        ("transactions on aerospace", "T-AES"),
        ("trans. pattern anal. mach. intell", "TPAMI"),
        ("pattern analysis and machine intelligence", "TPAMI"),
        ("asme transactions on mechatronics", "T-MECH"),
        ("transactions on mechatronics", "T-MECH"),
        ("evolutionary computation", "TEVC"),
        ("industrial informatics", "TII"),
        ("geoscience and remote sensing", "TGRS"),
        ("vehicular technology conference", "VTC"),
    ]
    for needle, short in patterns:
        if needle in low:
            return short
    return venue


def venue_from_doi(doi: str) -> str:
    doi = str(doi or "").upper()
    if "ARXIV" in doi:
        return "arXiv"
    doi_patterns = [
        ("ICRA", "ICRA"),
        ("ROBOT", "ICRA"),
        ("IROS", "IROS"),
        ("CASE", "CASE"),
        ("RSS", "RSS"),
        ("LRA", "RA-L"),
        ("TRO", "TRO"),
        ("TASE", "T-ASE"),
        ("TITS", "T-ITS"),
        ("TVT", "T-VT"),
        ("TAES", "T-AES"),
        ("TPAMI", "TPAMI"),
        ("TMECH", "T-MECH"),
    ]
    for needle, short in doi_patterns:
        if needle in doi:
            return short
    if "10.1016/J.ROBOT" in doi:
        return "RAS"
    return ""


def reference_metadata() -> dict[str, dict[str, str]]:
    raw = REFERENCES_TEX.read_text(encoding="utf-8")
    meta: dict[str, dict[str, str]] = {}
    for match in re.finditer(
        r"\\bibitem\{([^}]+)\}\s*(.*?)(?=\n\\bibitem\{|\n\\end\{thebibliography\})",
        raw,
        re.S,
    ):
        body = re.sub(r"\s+", " ", match.group(2).strip())
        title_match = re.search(r"``(.+?)''", body)
        if not title_match:
            continue
        title = title_match.group(1)
        venue_match = re.search(r"\\emph\{([^}]*)\}", body[title_match.end() :])
        venue = shorten_venue(venue_match.group(1) if venue_match else "")
        years = re.findall(r"(?:19|20)\d{2}", body)
        year = years[-1] if years else ""
        meta[normalize_title(title)] = {"venue": venue, "year": year}
    return meta


def build_corpus(corpus: pd.DataFrame, methods: pd.DataFrame, unified: dict, taxonomy: dict, ref_meta: dict[str, dict[str, str]]) -> pd.DataFrame:
    years_by_title = {}
    for paper in unified.get("papers", []):
        title = normalize_title(paper.get("title", ""))
        if title:
            years_by_title[title] = paper.get("year", "")

    axis_labels = {}
    for key in ("axis1_pipeline", "axis2_paradigm", "axis4_evaluation"):
        axis_labels.update(taxonomy[key].get("labels", {}))
    axis_labels.update(taxonomy["axis3_challenges"].get("labels", {}))

    def axis_name(value: object) -> str:
        text = str(value).strip()
        if not text or text == "nan":
            return ""
        vals = re.findall(r"\d\.\d", text)
        if vals:
            return "; ".join(axis_labels.get(v, v) for v in vals)
        return axis_labels.get(text, text)

    method_extra = methods[["index", "method_family"]].copy()
    method_extra["index"] = method_extra["index"].astype(str)

    keep = [
        "index",
        "Article Title",
        "DOI",
        "Main_Category",
        "Sub_Category",
        "Eval_Benchmark_Type",
        "Eval_Benchmark_Task",
        "Eval_Benchmark_Environment",
        "axis1_clean",
        "axis2_clean",
        "axis3_clean",
        "axis4_clean",
    ]
    df = corpus[keep].copy()
    for col in df.columns:
        df[col] = df[col].fillna("").astype(str)
    df = df.merge(method_extra, on="index", how="left")

    def short_family(value: object) -> str:
        text = "" if pd.isna(value) else str(value)
        text = re.sub(r"\s*\([^)]*\)", "", text)
        text = text.replace("Supervised-learning", "Supervised learning")
        text = text.replace("Reinforcement-learning", "Reinforcement learning")
        text = text.replace("Imitation-learning", "Imitation learning")
        return text.strip() or "Unspecified"

    def paper_year(title: str) -> str:
        value = ref_meta.get(normalize_title(title), {}).get("year") or years_by_title.get(normalize_title(title), "")
        return str(value).strip() if value else ""

    out = pd.DataFrame(
        {
            "id": df["index"],
            "year": df["Article Title"].map(paper_year),
            "title": df["Article Title"],
            "doi": df["DOI"],
            "doi_url": df["DOI"].map(doi_url),
            "method_family": df["method_family"].map(short_family),
            "pipeline_axis": df["axis1_clean"].map(axis_name),
            "paradigm_axis": df["axis2_clean"].map(axis_name),
            "challenge_axis": df["axis3_clean"].map(axis_name),
            "evaluation_axis": df["axis4_clean"].map(axis_name),
            "main_category": df["Main_Category"],
            "subcategory": df["Sub_Category"],
            "benchmark_type": df["Eval_Benchmark_Type"],
            "benchmark_task": df["Eval_Benchmark_Task"],
            "benchmark_environment": df["Eval_Benchmark_Environment"],
        }
    )
    return out


def ranking_frame(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows).sort_values("composite", ascending=False).reset_index(drop=True)
    df.insert(0, "rank", range(1, len(df) + 1))
    keep = [
        "rank",
        "algorithm",
        "success_rate",
        "mean_spl",
        "mean_spc",
        "composite",
        "computation_time_mean",
        "robustness",
        "cvar20",
        "n_episodes",
        "n_success",
    ]
    return df[keep]


def scenario_frame(stage_name: str, rows: dict[str, dict]) -> pd.DataFrame:
    data = pd.DataFrame(rows.values())
    if data.empty:
        return pd.DataFrame(columns=["stage", "scenario", "success_rate", "composite", "n_episodes"])
    out = (
        data.groupby("scenario")
        .agg(success_rate=("success_rate", "mean"), composite=("composite", "mean"), n_episodes=("n_episodes", "sum"))
        .reset_index()
    )
    out.insert(0, "stage", stage_name)
    return out


def write_data(corpus: pd.DataFrame, stage2: pd.DataFrame, stage3: pd.DataFrame, taxonomy: dict) -> None:
    corpus.to_csv(DATA / "corpus.csv", index=False)
    stage2.to_csv(DATA / "stage2_algorithm_ranking.csv", index=False)
    stage3.to_csv(DATA / "stage3_algorithm_ranking.csv", index=False)
    with (DATA / "taxonomy_statistics.json").open("w", encoding="utf-8") as f:
        json.dump(taxonomy, f, ensure_ascii=False, indent=2)


def style_axes(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(PALETTE["line"])
    ax.tick_params(axis="both", colors=PALETTE["muted"], labelsize=8)
    ax.grid(axis="x", color=PALETTE["line"], linewidth=0.7, alpha=0.8)


def build_figures(stage2: pd.DataFrame, stage3: pd.DataFrame, taxonomy: dict, scenarios: pd.DataFrame) -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.labelsize": 8.5,
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
            "svg.hashsalt": "awesome-offroad-path-planning",
        }
    )

    # GitHub hero summary.
    fig, ax = plt.subplots(figsize=(11, 2.8))
    ax.axis("off")
    cards = [
        ("580", "survey papers", PALETTE["blue"]),
        ("165", "benchmarked algorithms", PALETTE["teal"]),
        ("223k+", "planning tasks", PALETTE["coral"]),
        ("45", "stress + real scenarios", PALETTE["gold"]),
    ]
    for i, (num, label, color) in enumerate(cards):
        x = 0.035 + i * 0.24
        ax.add_patch(
            plt.Rectangle((x, 0.18), 0.205, 0.64, transform=ax.transAxes, color="#F8FAFB", ec=PALETTE["line"], lw=1.0)
        )
        ax.text(x + 0.1025, 0.56, num, ha="center", va="center", fontsize=28, fontweight="bold", color=color)
        ax.text(x + 0.1025, 0.36, label, ha="center", va="center", fontsize=10, color=PALETTE["ink"])
    ax.text(0.5, 0.96, "Off-road path planning survey companion", ha="center", va="top", fontsize=13, fontweight="bold", color=PALETTE["ink"])
    ax.text(0.5, 0.04, "taxonomy  |  papers  |  datasets  |  benchmark rankings", ha="center", va="bottom", fontsize=9, color=PALETTE["muted"])
    out = ASSETS / "github_overview.svg"
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02, metadata={"Date": "2026-05-07"})
    strip_trailing_space(out)
    plt.close(fig)

    # Taxonomy landscape.
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.2))
    specs = [
        ("Pipeline", taxonomy["axis1_pipeline"]),
        ("Paradigm", taxonomy["axis2_paradigm"]),
        ("Evaluation", taxonomy["axis4_evaluation"]),
    ]
    colors = [PALETTE["blue"], PALETTE["teal"], PALETTE["coral"]]
    for ax, (title, obj), color in zip(axes, specs, colors):
        labels = [obj["labels"][k] for k in obj["counts"].keys()]
        vals = list(obj["counts"].values())
        y = list(range(len(vals)))
        ax.barh(y, vals, color=color, alpha=0.88)
        ax.set_yticks(y)
        ax.set_yticklabels([re.sub(r" & ", "\n& ", label) for label in labels], color=PALETTE["ink"])
        ax.invert_yaxis()
        ax.set_title(title, color=PALETTE["ink"])
        for yi, val in zip(y, vals):
            ax.text(val + max(vals) * 0.02, yi, str(val), va="center", fontsize=8, color=PALETTE["muted"])
        style_axes(ax)
    fig.suptitle("Four-axis taxonomy snapshot", x=0.5, y=1.04, fontsize=14, fontweight="bold", color=PALETTE["ink"])
    fig.tight_layout()
    out = ASSETS / "github_taxonomy_landscape.svg"
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02, metadata={"Date": "2026-05-07"})
    strip_trailing_space(out)
    plt.close(fig)

    # Benchmark summary: top stage 3 + cross-stage score.
    merged = stage2[["algorithm", "composite"]].merge(stage3[["algorithm", "composite"]], on="algorithm", suffixes=("_s2", "_s3"))
    top = stage3.head(12).merge(merged, on="algorithm")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw={"width_ratios": [1.15, 1]})
    ax = axes[0]
    y = list(range(len(top)))
    ax.barh(y, top["composite"], color=PALETTE["teal"], alpha=0.9)
    ax.set_yticks(y)
    ax.set_yticklabels(top["algorithm"], color=PALETTE["ink"], fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.0)
    ax.set_title("Stage 3 top algorithms", color=PALETTE["ink"])
    ax.set_xlabel("Composite score")
    for yi, comp, sr in zip(y, top["composite"], top["success_rate"]):
        ax.text(comp + 0.012, yi, f"{comp:.3f}  ({sr*100:.1f}% SR)", va="center", fontsize=7.5, color=PALETTE["muted"])
    style_axes(ax)

    ax = axes[1]
    yy = list(range(len(top)))
    ax.scatter(top["composite_s2"], yy, s=38, color=PALETTE["blue"], label="Stage 2", zorder=3)
    ax.scatter(top["composite_s3"], yy, s=38, color=PALETTE["coral"], label="Stage 3", zorder=3)
    for _, row in top.iterrows():
        idx = top.index.get_loc(row.name)
        ax.plot([row["composite_s2"], row["composite_s3"]], [idx, idx], color=PALETTE["line"], lw=1.2, zorder=1)
    ax.set_yticks(yy)
    ax.set_yticklabels(top["algorithm"], color=PALETTE["ink"], fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.0)
    ax.set_title("Cross-fidelity transfer", color=PALETTE["ink"])
    ax.set_xlabel("Composite score")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    style_axes(ax)

    fig.suptitle("Benchmark overview: 165 algorithms, 223k+ tasks", x=0.5, y=1.02, fontsize=14, fontweight="bold", color=PALETTE["ink"])
    fig.tight_layout()
    out = ASSETS / "github_benchmark_overview.svg"
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02, metadata={"Date": "2026-05-07"})
    strip_trailing_space(out)
    plt.close(fig)

    # Scenario-level difficulty from the benchmark's per-scenario raw aggregates.
    if not scenarios.empty:
        scenarios = scenarios.copy()
        stage2_s = scenarios[scenarios["stage"] == "Stage 2"].sort_values("scenario")
        stage3_s = scenarios[scenarios["stage"] == "Stage 3"].sort_values("scenario")

        def scenario_label(name: str) -> str:
            if name.startswith("TD"):
                return name.replace("_", "\n")
            if name.startswith("RL"):
                return name.replace("_", "\n")
            if name.startswith("GO"):
                return name.replace("_", "\n")
            return name

        fig, axes = plt.subplots(2, 1, figsize=(12, 5.6), gridspec_kw={"height_ratios": [2.2, 1.0]})
        for ax, data, title, color in [
            (axes[0], stage2_s, "Stage 2 synthetic stress scenarios", PALETTE["coral"]),
            (axes[1], stage3_s, "Stage 3 real-world-derived scenarios", PALETTE["teal"]),
        ]:
            x = list(range(len(data)))
            ax.bar(x, data["success_rate"] * 100, color=color, alpha=0.86, width=0.72)
            ax.plot(x, data["composite"] * 100, color=PALETTE["ink"], lw=1.4, marker="o", ms=3.2)
            ax.set_ylim(0, 100)
            ax.set_ylabel("Score / SR (%)")
            ax.set_title(title, loc="left", color=PALETTE["ink"], fontsize=11, fontweight="bold")
            ax.set_xticks(x)
            ax.set_xticklabels([scenario_label(s) for s in data["scenario"]], rotation=0, ha="center", fontsize=7.2)
            ax.spines[["top", "right"]].set_visible(False)
            ax.spines["left"].set_color(PALETTE["line"])
            ax.spines["bottom"].set_color(PALETTE["line"])
            ax.tick_params(axis="both", colors=PALETTE["muted"])
            ax.grid(axis="y", color=PALETTE["line"], linewidth=0.7, alpha=0.75)
        axes[0].text(0.99, 1.09, "Bars: mean success rate   Line: mean composite score", ha="right", va="bottom", transform=axes[0].transAxes, fontsize=8.2, color=PALETTE["muted"])
        fig.suptitle("Scenario-level benchmark difficulty", x=0.5, y=1.02, fontsize=14, fontweight="bold", color=PALETTE["ink"])
        fig.tight_layout()
        out = ASSETS / "github_scenario_difficulty.svg"
        fig.savefig(out, bbox_inches="tight", pad_inches=0.02, metadata={"Date": "2026-05-07"})
        strip_trailing_space(out)
        plt.close(fig)


FEATURED_QUERIES = {
    "Foundational Off-Road Navigation": [
        "Obstacle Detection and Terrain Classification for Autonomous Off-Road Navigation",
        "Fast replanning for navigation in unknown terrain",
        "Learning from Demonstration for Autonomous Navigation in Complex Unstructured Terrain",
        "Vibration-based terrain classification for planetary exploration rovers",
        "Terrain Adaptive Navigation for planetary rovers",
    ],
    "Terrain Representation and Traversability": [
        "GA-Nav: Efficient Terrain Segmentation for Robot Navigation in Unstructured Outdoor Environments",
        "V-STRONG: Visual Self-Supervised Traversability Learning for Off-road Navigation",
        "BADGR: An Autonomous Self-Supervised Learning-Based Navigation System",
        "Learning-based Traversability Costmap for Autonomous Off-road Navigation",
        "Learning Semantic-Aware Locomotion Skills from Human Demonstration",
    ],
    "Search, Sampling, and Optimization": [
        "Path Planning with Variable-Fidelity Terrain Assessment",
        "Feasible acceleration count: A novel dynamic stability metric and its use in incremental motion planning on uneven terrain",
        "R2-RRT*: Reliability-Based Robust Mission Planning of Off-Road Autonomous Ground Vehicle Under Uncertain Terrain Environment",
        "3D traversability analysis and path planning based on mechanical effort for UGVs in forest environments",
        "Model predictive control for aggressive driving over uneven terrain",
    ],
    "Learning-Based and Hybrid Planning": [
        "Learning risk-aware costmaps via inverse reinforcement learning for off-road navigation",
        "Fast Footstep Planning on Uneven Terrain Using Deep Sequential Models",
        "Traversability-Aware Adaptive Optimization for Path Planning and Control in Mountainous Terrain",
        "Autonomous Visual Navigation for Quadruped Robot in Farm Operation",
        "Learning-based Uncertainty-aware Navigation in 3D Off-Road Terrains",
    ],
}


RESOURCE_SECTIONS = {
    "Terrain Representation and Traversability": [
        {
            "tag": "Code'14",
            "name": "grid_map",
            "title": "Universal grid map library for mobile robots and 2.5D terrain representations",
            "github": "https://github.com/ANYbotics/grid_map",
        },
        {
            "tag": "Code'22",
            "name": "elevation_mapping_cupy",
            "title": "GPU-accelerated elevation mapping for legged and field robots",
            "github": "https://github.com/leggedrobotics/elevation_mapping_cupy",
        },
        {
            "tag": "Code'24",
            "name": "TravBlox",
            "title": "Traversability mapping with block/voxel terrain representations",
            "github": "https://github.com/LTU-RAI/TravBlox",
        },
        {
            "tag": "Code'24",
            "name": "neural_elevation_models",
            "title": "Neural elevation models for terrain mapping and downstream planning",
            "github": "https://github.com/adamdai/neural_elevation_models",
        },
    ],
    "Classical and Optimization-Based Planning": [
        {
            "tag": "Code'21",
            "name": "FAR Planner",
            "title": "Fast autonomous exploration and navigation in complex environments",
            "github": "https://github.com/MichaelFYang/far_planner",
        },
        {
            "tag": "Code'21",
            "name": "TARE Planner",
            "title": "Terrain-aware autonomous exploration planner",
            "github": "https://github.com/caochao39/tare_planner",
        },
        {
            "tag": "Code'23",
            "name": "terrain-navigation",
            "title": "Terrain-aware global and local navigation stack",
            "github": "https://github.com/ethz-asl/terrain-navigation",
        },
        {
            "tag": "Code'22",
            "name": "mppi_numba",
            "title": "Fast MPPI implementation for sampling-based optimal control",
            "github": "https://github.com/mit-acl/mppi_numba",
        },
        {
            "tag": "Code'21",
            "name": "art_planner",
            "title": "Autonomous robot terrain planning for legged systems",
            "github": "https://github.com/leggedrobotics/art_planner",
        },
    ],
    "Learning-Based Navigation": [
        {
            "tag": "Code'24",
            "name": "ViPlanner",
            "title": "Visual navigation planner for legged robots and complex terrain",
            "github": "https://github.com/leggedrobotics/viplanner",
        },
        {
            "tag": "Code'24",
            "name": "DTG",
            "title": "Learning-based terrain navigation resources",
            "github": "https://github.com/jingGM/DTG",
        },
        {
            "tag": "Code'24",
            "name": "PoseEnhancedSSVN",
            "title": "Pose-enhanced self-supervised visual navigation",
            "github": "https://github.com/ameyarsalvi/PoseEnhancedSSVN",
        },
        {
            "tag": "Code'25",
            "name": "Trailblazer",
            "title": "Satellite and LiDAR resources for trail-aware off-road navigation",
            "github": "https://github.com/unmannedlab/Trailblazer",
        },
    ],
    "Datasets and Benchmarks": [
        {
            "tag": "Dataset'21",
            "name": "RELLIS-3D",
            "title": "Multimodal off-road dataset for semantic terrain understanding",
            "github": "https://github.com/unmannedlab/RELLIS-3D",
            "github_label": "data",
            "data": "https://github.com/unmannedlab/RELLIS-3D",
        },
        {
            "tag": "Dataset'19",
            "name": "RUGD",
            "title": "Robot unstructured ground driving dataset for off-road semantic segmentation",
            "website": "http://rugd.vision/",
            "data": "http://rugd.vision/",
        },
        {
            "tag": "Dataset'22",
            "name": "TartanDrive",
            "title": "Large-scale real-world dataset for off-road dynamics modeling",
            "github": "https://github.com/castacks/tartan_drive",
            "github_label": "data",
            "data": "https://github.com/castacks/tartan_drive",
        },
        {
            "tag": "Dataset'22",
            "name": "GO Stanford",
            "title": "Off-road Jackal dataset with forest, rock trail, and grass terrain",
            "github": "https://github.com/saurabh1002/GO_Stanford",
            "github_label": "data",
            "data": "https://github.com/saurabh1002/GO_Stanford",
        },
        {
            "tag": "Benchmark'22",
            "name": "PUTN",
            "title": "Traversability prediction and planning benchmark resources",
            "github": "https://github.com/jianzhuozhuTHU/putn",
            "benchmark": "https://github.com/jianzhuozhuTHU/putn",
        },
    ],
}


GENERIC_ALGORITHMS = {
    "A*",
    "D*",
    "D* Lite",
    "Dijkstra",
    "RRT",
    "RRT*",
    "PRM",
    "DWA",
    "MPC",
    "MPPI",
    "DQN",
    "A3C",
    "PPO",
    "SAC",
    "TD3",
    "DDPG",
    "BC",
    "GAIL",
    "IRL",
    "Imitation Learning",
    "Inverse RL",
    "Bayesian Planning",
    "End-to-End CNN",
    "Terrain-Aware RL",
    "World Models",
    "Value Iteration",
    "Lower Bound Tree",
}


ALGORITHM_RESOURCE_OVERRIDES = {
    "ADTG": {"paper": "https://arxiv.org/abs/2410.10766"},
    "BADGR": {"paper": doi_url("10.1109/LRA.2021.3057023")},
    "DeepGait": {"paper": doi_url("10.1109/LRA.2020.2979660")},
    "DTG": {"paper": doi_url("10.1109/IROS58592.2024.10802055"), "code": "https://github.com/jingGM/DTG"},
    "FAR": {"code": "https://github.com/MichaelFYang/far_planner"},
    "FAR Planner": {"code": "https://github.com/MichaelFYang/far_planner"},
    "GA-Nav": {"paper": doi_url("10.1109/LRA.2022.3187278")},
    "GP Planning": {"code": "https://github.com/abeleinin/gp-navigation"},
    "IPP-MARL": {"code": "https://github.com/dmar-bonn/ipp-marl"},
    "MGGPlanner": {"code": "https://github.com/MISTLab/MGGPlanner"},
    "SALON": {"paper": "https://arxiv.org/abs/2412.07826"},
    "TARE": {"code": "https://github.com/caochao39/tare_planner"},
    "TerraPN": {"paper": doi_url("10.1109/IROS47612.2022.9981942")},
    "TERP": {"paper": doi_url("10.1109/ICRA46639.2022.9812238")},
    "ViPlanner": {
        "paper": doi_url("10.1109/ICRA57147.2024.10610025"),
        "arxiv": "https://arxiv.org/abs/2310.00982",
        "code": "https://github.com/leggedrobotics/viplanner",
    },
    "V-STRONG": {"paper": doi_url("10.1109/ICRA57147.2024.10611227")},
    "WayFAST": {"paper": doi_url("10.1109/LRA.2022.3193464")},
    "WROOM": {"paper": "https://arxiv.org/abs/2404.08855"},
    "WVN": {"paper": doi_url("10.1007/s10514-025-10202-x")},
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return slug or "algorithm"


def svg_escape(text: object) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def strip_trailing_space(path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8")


def algorithm_link_lookup(algorithms: list[str], methods: pd.DataFrame, corpus: pd.DataFrame) -> dict[str, dict[str, str]]:
    lookup: dict[str, dict[str, str]] = {}

    for section in RESOURCE_SECTIONS.values():
        for item in section:
            if item.get("github"):
                lookup.setdefault(item["name"], {})["code"] = item["github"]
            if item.get("data"):
                lookup.setdefault(item["name"], {})["dataset"] = item["data"]
            if item.get("benchmark"):
                lookup.setdefault(item["name"], {})["benchmark"] = item["benchmark"]

    for alg, links in ALGORITHM_RESOURCE_OVERRIDES.items():
        lookup.setdefault(alg, {}).update({k: v for k, v in links.items() if v})

    corpus_by_title = {normalize_title(row["title"]): row for _, row in corpus.iterrows()}
    method_cols = [
        "Article Title",
        "Method/Dataset",
        "specific_algorithms",
        "Dataset_URLs",
        "Code_URLs",
        "DOI",
    ]

    for alg in algorithms:
        links = lookup.setdefault(alg, {})
        if links.get("paper") or alg in GENERIC_ALGORITHMS or len(str(alg)) <= 3:
            continue
        pattern = re.compile(rf"(?<![A-Za-z0-9]){re.escape(str(alg))}(?![A-Za-z0-9])", re.I)
        for _, row in methods.iterrows():
            blob = " ".join(str(row.get(col, "")) for col in method_cols if col in methods.columns)
            if not pattern.search(blob):
                continue

            doi = str(row.get("DOI", "")).strip()
            title = str(row.get("Article Title", "")).strip()
            corpus_row = corpus_by_title.get(normalize_title(title))
            if not doi and corpus_row is not None:
                doi = str(corpus_row.get("doi", "")).strip()
            paper = doi_url(doi)
            if paper:
                links["paper"] = paper

            code_urls = str(row.get("Code_URLs", "")).strip()
            code_match = re.search(r"https?://[^\s,;]+", code_urls)
            if code_match and "github.com" in code_match.group(0).lower():
                links.setdefault("code", code_match.group(0))
            break
    return lookup


def write_leaderboard_bar(row: pd.Series, s2_composite: float) -> str:
    rank = int(row["rank"])
    algorithm = str(row["algorithm"])
    filename = f"{rank:03d}_{slugify(algorithm)}.svg"
    width, height = 430, 28
    x0, bar_w = 64, 180
    s3 = float(row["composite"])
    sr = float(row["success_rate"])
    s2 = float(s2_composite)
    s2_w = max(0.0, min(1.0, s2)) * bar_w
    s3_w = max(0.0, min(1.0, s3)) * bar_w
    sr_x = x0 + max(0.0, min(1.0, sr)) * bar_w
    value = f"S3 {s3:.3f}  |  S2 {s2:.3f}  |  SR {sr * 100:.1f}%"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{svg_escape(algorithm)} benchmark bar">
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="7" fill="{PALETTE['sand']}" stroke="{PALETTE['line']}"/>
  <text x="10" y="18" font-family="Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="10.5" font-weight="700" fill="{PALETTE['slate']}">#{rank:03d}</text>
  <rect x="{x0}" y="7" width="{bar_w}" height="14" rx="7" fill="#EFE8DC"/>
  <rect x="{x0}" y="7" width="{s2_w:.2f}" height="14" rx="7" fill="#D9C9AC"/>
  <rect x="{x0}" y="10" width="{s3_w:.2f}" height="8" rx="4" fill="{PALETTE['teal']}"/>
  <line x1="{sr_x:.2f}" y1="5.2" x2="{sr_x:.2f}" y2="22.8" stroke="{PALETTE['coral']}" stroke-width="2.2" stroke-linecap="round"/>
  <text x="{width - 10}" y="18" text-anchor="end" font-family="Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="9.6" font-weight="650" fill="{PALETTE['ink']}">{svg_escape(value)}</text>
</svg>
"""
    out = BAR_ASSETS / filename
    out.write_text(svg, encoding="utf-8")
    strip_trailing_space(out)
    return filename


def leaderboard_row(
    row: pd.Series,
    s2_row: pd.Series,
    links: dict[str, str],
    *,
    prefix: str,
    bar_file: str,
    benchmark_target: str,
    dataset_target: str,
    include_anchor: bool = False,
) -> str:
    rank = int(row["rank"])
    alg = str(row["algorithm"])
    anchor = f"stage3-{rank:03d}-{slugify(alg)}"
    bar_src = f"{prefix}assets/bars/stage3/{bar_file}"
    lead = f'<a id="{anchor}"></a> ' if include_anchor else ""
    badges = [
        badge("S3C", f"{float(row['composite']):.3f}", "5B8E7D", benchmark_target),
        badge("SR", f"{float(row['success_rate']) * 100:.1f}%", "C86B5C", benchmark_target),
        badge("S2C", f"{float(s2_row['composite']):.3f}", "C8A45D", benchmark_target),
        badge("SPC", f"{float(row['mean_spc']):.3f}", "7C6A9C", benchmark_target),
    ]
    paper = links.get("paper") or links.get("arxiv")
    if paper:
        if "arxiv" in paper.lower():
            badges.append(badge("arXiv", paper.rstrip("/").split("/")[-1], "b31b1b", paper))
        else:
            badges.append(badge("Paper", "DOI", "4B5D67", paper))
    if links.get("code"):
        badges.append(badge("Code", "GitHub", "181717", links["code"], "github"))
    badges.append(badge("Datasets", "3 sets", "5B8E7D", dataset_target))
    badges.append(badge("Benchmark", "CSV", "7C6A9C", benchmark_target))
    return (
        f'- {lead}**#{rank:03d} {md_escape(alg)}** '
        f'<img src="{bar_src}" width="430" alt="{md_escape(alg)} Stage 3 benchmark bar"> '
        + " ".join(badges)
    )


def write_benchmark_leaderboard(stage2: pd.DataFrame, stage3: pd.DataFrame, methods: pd.DataFrame, corpus: pd.DataFrame) -> tuple[str, str]:
    for old in BAR_ASSETS.glob("*.svg"):
        old.unlink()

    s2 = stage2.set_index("algorithm")
    link_map = algorithm_link_lookup(list(stage3["algorithm"]), methods, corpus)
    bar_files: dict[str, str] = {}
    for _, row in stage3.iterrows():
        alg = str(row["algorithm"])
        bar_files[alg] = write_leaderboard_bar(row, float(s2.loc[alg, "composite"]))

    readme_rows = []
    docs_rows = []
    for _, row in stage3.iterrows():
        alg = str(row["algorithm"])
        rank = int(row["rank"])
        anchor = f"stage3-{rank:03d}-{slugify(alg)}"
        links = link_map.get(alg, {})
        if rank <= 15:
            readme_rows.append(
                leaderboard_row(
                    row,
                    s2.loc[alg],
                    links,
                    prefix="",
                    bar_file=bar_files[alg],
                    benchmark_target=f"docs/benchmark_leaderboard.md#{anchor}",
                    dataset_target="#resources-datasets-and-benchmarks",
                )
            )
        docs_rows.append(
            leaderboard_row(
                row,
                s2.loc[alg],
                links,
                prefix="../",
                bar_file=bar_files[alg],
                benchmark_target="../data/stage3_algorithm_ranking.csv",
                dataset_target="../README.md#resources-datasets-and-benchmarks",
                include_anchor=True,
            )
        )

    leaderboard_md = """# Stage 3 Rich Benchmark Leaderboard

Borderless GitHub-native leaderboard for the 165-algorithm Stage 3 benchmark.

**Encoding.** The pale background bar shows Stage 2 composite score, the solid green bar shows Stage 3 composite score, and the coral marker shows Stage 3 success rate. Each row links to the relevant paper/code resource when the survey corpus or curated resource index provides a reliable match; otherwise the row reports benchmark values only.

**Scale.** Stage 3 covers 44,550 real-world-derived tasks from TartanDrive, RELLIS-3D, and GO Stanford costmaps. Full machine-readable values are available in [`data/stage3_algorithm_ranking.csv`](../data/stage3_algorithm_ranking.csv).

**How to read a row.** A strong off-road planner should preserve both path quality and computational efficiency when moving from synthetic stress tests to real-world costmaps. Large gaps between the pale and solid bars indicate fidelity-transfer loss; high success with weak composite score usually means routes are found but are inefficient or slow.

## Full Ranking

""" + "\n".join(docs_rows) + "\n"
    (DOCS / "benchmark_leaderboard.md").write_text(leaderboard_md, encoding="utf-8")
    return "\n".join(readme_rows), "\n".join(docs_rows[:20])


def find_paper(corpus: pd.DataFrame, query: str) -> pd.Series | None:
    q = normalize_title(query)
    exact = corpus[corpus["title"].map(normalize_title) == q]
    if not exact.empty:
        return exact.iloc[0]
    contains = corpus[corpus["title"].str.contains(re.escape(query), case=False, na=False)]
    if not contains.empty:
        return contains.iloc[0]
    words = [w for w in q.split() if len(w) > 3]
    best = None
    best_score = 0
    for _, row in corpus.iterrows():
        title = normalize_title(row["title"])
        score = sum(1 for w in words if w in title)
        if score > best_score:
            best = row
            best_score = score
    return best if best_score >= max(3, len(words) // 2) else None


def venue_tag(row: pd.Series, ref_meta: dict[str, dict[str, str]]) -> str:
    meta = ref_meta.get(normalize_title(row["title"]), {})
    year = str(meta.get("year") or row.get("year") or "").strip()
    venue = shorten_venue(meta.get("venue") or "") or venue_from_doi(str(row.get("doi", "")))
    yy = year[-2:] if len(year) >= 4 else "YY"
    if venue:
        return f"{venue}'{yy}"
    return f"{year or 'Paper'}"


def paper_entry(row: pd.Series, ref_meta: dict[str, dict[str, str]]) -> str:
    tag = venue_tag(row, ref_meta)
    links = paper_badges(str(row.get("doi", "")))
    return f"- **[{tag}] {md_escape(row['title'])}**  \n  {links}"


def write_paper_catalog(corpus: pd.DataFrame, ref_meta: dict[str, dict[str, str]]) -> None:
    lines = [
        "# Paper Catalog",
        "",
        "Complete badge-style catalog for the 580-paper survey corpus.",
        "",
        "> DOI links are provided when available. The CSV version is [`data/corpus.csv`](../data/corpus.csv).",
        "",
    ]
    ordered = corpus.assign(_year_numeric=pd.to_numeric(corpus["year"], errors="coerce")).sort_values(["_year_numeric", "title"])
    grouped = ordered.groupby("paradigm_axis", dropna=False)
    for name, group in grouped:
        lines.append(f"## {md_escape(name or 'Unspecified')}")
        lines.append("")
        for _, row in group.iterrows():
            lines.append(paper_entry(row, ref_meta))
            lines.append("")
    (DOCS / "paper_catalog.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def top_table(stage2: pd.DataFrame, stage3: pd.DataFrame) -> str:
    s2 = stage2.set_index("algorithm")
    s3 = stage3.set_index("algorithm")
    algs = list(stage3.head(10)["algorithm"])
    lines = ["| Rank | Algorithm | Stage 3 composite | Stage 3 SR | Stage 2 composite |", "|---:|---|---:|---:|---:|"]
    for rank, alg in enumerate(algs, start=1):
        lines.append(
            f"| {rank} | {md_escape(alg)} | {s3.loc[alg, 'composite']:.3f} | {s3.loc[alg, 'success_rate']*100:.1f}% | {s2.loc[alg, 'composite']:.3f} |"
        )
    return "\n".join(lines)


def write_readme(
    corpus: pd.DataFrame,
    stage2: pd.DataFrame,
    stage3: pd.DataFrame,
    taxonomy: dict,
    ref_meta: dict[str, dict[str, str]],
    leaderboard_preview: str,
) -> None:
    featured_sections = []
    for section, queries in FEATURED_QUERIES.items():
        featured_sections.append(f'<a id="{normalize_title(section).replace(" ", "-")}"></a>')
        featured_sections.append(f"### {section}")
        featured_sections.append("")
        for query in queries:
            row = find_paper(corpus, query)
            if row is not None:
                featured_sections.append(paper_entry(row, ref_meta))
                featured_sections.append("")

    resource_sections = []
    for section, items in RESOURCE_SECTIONS.items():
        resource_sections.append(f'<a id="resources-{normalize_title(section).replace(" ", "-")}"></a>')
        resource_sections.append(f"### {section}")
        resource_sections.append("")
        for item in items:
            links = resource_badges(
                paper=item.get("paper", ""),
                arxiv=item.get("arxiv", ""),
                github=item.get("github", ""),
                github_label=item.get("github_label", "code"),
                website=item.get("website", ""),
                data=item.get("data", ""),
                benchmark=item.get("benchmark", ""),
            )
            resource_sections.append(f"- **[{item['tag']}] {item['name']}** - *{item['title']}*  ")
            resource_sections.append(f"  {links}")
            resource_sections.append("")

    axis1 = taxonomy["axis1_pipeline"]["counts"]
    axis2 = taxonomy["axis2_paradigm"]["counts"]
    axis4 = taxonomy["axis4_evaluation"]["counts"]
    readme = f"""# Awesome Off-Road Path Planning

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

Each row couples a compact benchmark bar with paper/code/dataset links where reliable links are available. The pale bar is Stage 2 composite score, the solid green bar is Stage 3 composite score, and the coral marker is Stage 3 success rate. The full 165-algorithm version is in [docs/benchmark_leaderboard.md](docs/benchmark_leaderboard.md).

{leaderboard_preview}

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
| Pipeline | Path/motion planning accounts for {axis1.get('1.2', 0)} of 580 papers. |
| Paradigm | Classical/model-based methods remain largest ({axis2.get('2.1', 0)}), with learning and hybrid work now comparable. |
| Evaluation | Simulation benchmarks dominate ({axis4.get('4.1', 0)}), while real datasets remain underused ({axis4.get('4.2', 0)}). |

Full statistics: [docs/taxonomy.md](docs/taxonomy.md).

---

<a id="featured-papers"></a>
## Featured Papers

Representative entries from the full 580-paper catalog. See [docs/paper_catalog.md](docs/paper_catalog.md) for the complete badge-style list.

{chr(10).join(featured_sections)}
---

<a id="code-datasets-and-benchmarks"></a>
## Code, Datasets, and Benchmarks

{chr(10).join(resource_sections)}
For the extended awesome-style resource index, see [docs/resource_index.md](docs/resource_index.md).

---

<a id="citation"></a>
## Citation

Please cite the original papers, datasets, and software repositories listed above. Companion survey citation metadata will be updated after publication.

```bibtex
@misc{{awesome_offroad_path_planning_2026,
  title        = {{Awesome Off-Road Path Planning}},
  year         = {{2026}},
  howpublished = {{\\url{{{RELEASE_REPO_URL}}}}},
}}
```

## License

This curated list and accompanying metadata are released under [CC BY 4.0](LICENSE). Individual papers, datasets, codebases, and figures retain their original licenses.
"""
    (REPO / "README.md").write_text(readme, encoding="utf-8")


def write_docs(corpus: pd.DataFrame, stage2: pd.DataFrame, stage3: pd.DataFrame, taxonomy: dict) -> None:
    def table_from_counts(obj: dict) -> str:
        labels = obj.get("labels", {})
        counts = obj.get("counts", {})
        pcts = obj.get("percentages", {})
        lines = ["| Code | Label | Count | Share |", "|---|---|---:|---:|"]
        for code, count in sorted(counts.items(), key=lambda kv: [int(part) for part in kv[0].split(".") if part.isdigit()]):
            lines.append(f"| {code} | {labels.get(code, code)} | {count} | {pcts.get(code, '-')} |")
        return "\n".join(lines)

    def count_table(obj: dict) -> str:
        lines = ["| Label | Count |", "|---|---:|"]
        for label, count in obj.items():
            lines.append(f"| {md_escape(label)} | {count} |")
        return "\n".join(lines)

    taxonomy_md = f"""# Taxonomy

The survey corpus contains **{taxonomy['total_papers']} papers** from **{taxonomy['year_range']}** and is organized with a four-axis orthogonal taxonomy.

## Axis 1: Functional Pipeline Stage

{table_from_counts(taxonomy['axis1_pipeline'])}

## Axis 2: Algorithmic Paradigm

{table_from_counts(taxonomy['axis2_paradigm'])}

## Axis 3: Targeted Off-Road Challenge

Papers may address multiple challenges.

| Label | Count |
|---|---:|
""" + "\n".join(
        f"| {taxonomy['axis3_challenges']['labels'].get(code, code)} | {taxonomy['axis3_challenges']['counts'][code]} |"
        for code in ["3.1", "3.2", "3.4", "3.3"]
        if code in taxonomy["axis3_challenges"]["counts"]
    ) + f"""

## Axis 4: Evaluation Setting

{table_from_counts(taxonomy['axis4_evaluation'])}

## Main Method Categories

{count_table(taxonomy.get('main_categories', {}))}

## Evaluation Metrics Reported in the Corpus

{count_table(taxonomy.get('evaluation_metrics', {}))}

## Task Types

{count_table(taxonomy.get('task_types', {}))}

## Machine-Readable Data

- [`data/corpus.csv`](../data/corpus.csv)
- [`data/taxonomy_statistics.json`](../data/taxonomy_statistics.json)
"""
    (DOCS / "taxonomy.md").write_text(taxonomy_md, encoding="utf-8")

    def rank_table(df: pd.DataFrame, n: int = 20) -> str:
        lines = ["| Rank | Algorithm | Composite | SR | SPL | SPC | Time |", "|---:|---|---:|---:|---:|---:|---:|"]
        for _, row in df.head(n).iterrows():
            lines.append(
                f"| {int(row['rank'])} | {md_escape(row['algorithm'])} | {row['composite']:.3f} | {row['success_rate']*100:.1f}% | {row['mean_spl']:.3f} | {row['mean_spc']:.3f} | {row['computation_time_mean']:.0f} ms |"
            )
        return "\n".join(lines)

    benchmark_md = f"""# Benchmark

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

{rank_table(stage2)}

Full ranking: [`data/stage2_algorithm_ranking.csv`](../data/stage2_algorithm_ranking.csv)

## Stage 3 Top 20

{rank_table(stage3)}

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
"""
    (DOCS / "benchmark.md").write_text(benchmark_md, encoding="utf-8")

    # Compact corpus table remains for CSV-like browsing.
    lines = [
        "# Complete Survey Corpus",
        "",
        "This page lists all 580 papers in the curated corpus. For badge-style browsing, use [Paper Catalog](paper_catalog.md).",
        "",
        "| ID | Year | Title | DOI | Method family | Paradigm | Evaluation |",
        "|---:|---:|---|---|---|---|---|",
    ]
    corpus_for_table = corpus.assign(_year_numeric=pd.to_numeric(corpus["year"], errors="coerce")).sort_values(["_year_numeric", "title"])
    for _, row in corpus_for_table.iterrows():
        doi = md_escape(row["doi"])
        link = doi_url(doi)
        doi_cell = f"[{doi}]({link})" if doi and link else ""
        lines.append(
            f"| {row['id']} | {row['year']} | {md_escape(row['title'])} | {doi_cell} | {md_escape(row['method_family'])} | {md_escape(row['paradigm_axis'])} | {md_escape(row['evaluation_axis'])} |"
        )
    (DOCS / "corpus.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    data_readme = """# Data Files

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
"""
    (DATA / "README.md").write_text(data_readme, encoding="utf-8")


def main() -> None:
    ensure_dirs()
    corpus_raw, methods, taxonomy, unified, stage2_raw, stage3_raw, stage2_scenario_raw, stage3_scenario_raw = load_inputs()
    ref_meta = reference_metadata()
    corpus = build_corpus(corpus_raw, methods, unified, taxonomy, ref_meta)
    stage2 = ranking_frame(stage2_raw)
    stage3 = ranking_frame(stage3_raw)
    scenarios = pd.concat(
        [scenario_frame("Stage 2", stage2_scenario_raw), scenario_frame("Stage 3", stage3_scenario_raw)],
        ignore_index=True,
    )
    write_data(corpus, stage2, stage3, taxonomy)
    build_figures(stage2, stage3, taxonomy, scenarios)
    leaderboard_preview, _ = write_benchmark_leaderboard(stage2, stage3, methods, corpus)
    write_paper_catalog(corpus, ref_meta)
    write_docs(corpus, stage2, stage3, taxonomy)
    write_readme(corpus, stage2, stage3, taxonomy, ref_meta, leaderboard_preview)


if __name__ == "__main__":
    main()
