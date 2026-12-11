from pathlib import Path

import pandas as pd

from skill_normalization import normalize_skill


# ============================================================
# FILE PATHS
# ============================================================

DEMAND_PATH = Path(
    "data/processed/technical_skill_demand.csv"
)

SUPPLY_PATH = Path(
    "data/processed/skill_supply.csv"
)

OUTPUT_PATH = Path(
    "data/processed/differentiation_scores.csv"
)


# ============================================================
# LOAD DATA
# ============================================================

print("Loading technical skill demand...")

demand = pd.read_csv(
    DEMAND_PATH
)

print("Loading candidate skill supply...")

supply = pd.read_csv(
    SUPPLY_PATH
)


# ============================================================
# VALIDATE REQUIRED COLUMNS
# ============================================================

required_demand_columns = {
    "skill_name",
    "demand_score"
}

required_supply_columns = {
    "skill_name",
    "supply_score"
}

if not required_demand_columns.issubset(
    demand.columns
):
    raise ValueError(
        "technical_skill_demand.csv must contain "
        "'skill_name' and 'demand_score'"
    )

if not required_supply_columns.issubset(
    supply.columns
):
    raise ValueError(
        "skill_supply.csv must contain "
        "'skill_name' and 'supply_score'"
    )


# ============================================================
# NORMALIZE SKILL NAMES
# ============================================================
#
# Re-applying normalization here is a safety net in case either
# input file was generated before an alias was added to
# skill_normalization.py. It does NOT replace the need to
# re-run the upstream scripts (resume_skill_extraction.py,
# onet_skill_demand.py, supply_calculation.py) whenever
# SKILL_ALIASES changes -- this only fixes the merge key, it
# cannot undo counts that were split across variant names
# (e.g. "Spring Boot" and "Spring Framework") at the point they
# were aggregated upstream. The groupby step below collapses
# any such duplicates that survive into this script.

demand["skill_name"] = (
    demand["skill_name"]
    .apply(normalize_skill)
)

supply["skill_name"] = (
    supply["skill_name"]
    .apply(normalize_skill)
)


# ============================================================
# COLLAPSE DUPLICATE SKILL NAMES AFTER NORMALIZATION
# ============================================================
#
# If the same canonical skill still appears as more than one
# row (e.g. upstream files predate an alias being added), merge
# those rows so each skill is represented exactly once.

demand = (
    demand
    .groupby("skill_name", as_index=False)
    .agg(
        occupation_count=("occupation_count", "sum"),
        in_demand_count=("in_demand_count", "sum"),
        demand_score=("demand_score", "max")
    )
)

supply = (
    supply
    .groupby("skill_name", as_index=False)
    .agg(
        resume_count=("resume_count", "sum"),
        supply_score=("supply_score", "sum")
    )
)


# ============================================================
# MERGE DEMAND AND SUPPLY
# ============================================================

skill_scores = demand.merge(
    supply,
    on="skill_name",
    how="left"
)


# ============================================================
# HANDLE MISSING SUPPLY
# ============================================================

# If a skill is not found in the candidate resumes,
# its candidate supply is considered zero.

skill_scores["resume_count"] = (
    skill_scores["resume_count"]
    .fillna(0)
)

skill_scores["supply_score"] = (
    skill_scores["supply_score"]
    .fillna(0)
)


# ============================================================
# DIFFERENTIATION SCORE
# ============================================================
#
# DS(s) = Demand(s) x (1 - Supply(s))
#
# Why not D / (D + S + epsilon)?
# When Supply = 0, that formula reduces to D / (D + epsilon),
# which rounds to ~1.0 for ANY non-trivial demand value. Every
# zero-supply skill then collapses to roughly the same score
# (~0.999997-0.999999) regardless of whether its demand_score
# is 0.06 or 0.94, destroying the ranking signal for exactly
# the group of skills this score is meant to differentiate.
#
# D x (1 - S) preserves demand magnitude even when supply is
# zero (DS = D), and drives the score toward zero only when a
# skill is both required almost everywhere AND already held by
# almost every candidate (D=1, S=1 -> DS=0), which is the
# correct "not differentiating" case.

skill_scores["differentiation_score"] = (
    skill_scores["demand_score"]
    * (1 - skill_scores["supply_score"])
)


# ============================================================
# IDENTIFY ZERO-SUPPLY SKILLS
# ============================================================

skill_scores["zero_supply"] = (
    skill_scores["supply_score"] == 0
)


# ============================================================
# SORT BY DIFFERENTIATION SCORE
# ============================================================

skill_scores = (
    skill_scores
    .sort_values(
        by="differentiation_score",
        ascending=False
    )
    .reset_index(drop=True)
)


# ============================================================
# SAVE OUTPUT
# ============================================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

skill_scores.to_csv(
    OUTPUT_PATH,
    index=False
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print()
print("===== DIFFERENTIATION SCORE =====")

print(
    f"Skills evaluated : "
    f"{len(skill_scores):,}"
)

print()
print("Top differentiating skills:")

print(
    skill_scores[
        [
            "skill_name",
            "demand_score",
            "supply_score",
            "differentiation_score",
            "zero_supply"
        ]
    ]
    .head(20)
    .to_string(index=False)
)

print()
print(
    f"Saved to: {OUTPUT_PATH}"
)