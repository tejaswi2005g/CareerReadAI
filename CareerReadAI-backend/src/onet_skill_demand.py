from pathlib import Path

import pandas as pd

from skill_normalization import normalize_skill


# ============================================================
# FILE PATHS
# ============================================================

ONET_PATH = Path(
    "data/raw/onet/software_skills.csv"
)

SKILLS_PATH = Path(
    "data/processed/cs_skills.csv"
)

OUTPUT_PATH = Path(
    "data/processed/technical_skill_demand.csv"
)


# ============================================================
# SELECTED CS / SOFTWARE OCCUPATIONS
# ============================================================

CS_CODES = {
    "15-1211.00",
    "15-1212.00",
    "15-1221.00",
    "15-1231.00",
    "15-1232.00",
    "15-1241.00",
    "15-1242.00",
    "15-1243.00",
    "15-1251.00",
    "15-1252.00",
    "15-1253.00",
    "15-1254.00",
    "15-1255.00",
    "15-1299.05",
    "15-1299.08",
    "15-2051.00",
}


# ============================================================
# LOAD DATA
# ============================================================

print("Loading O*NET Software Skills...")

onet = pd.read_csv(
    ONET_PATH
)

print("Loading final CS skill vocabulary...")

skills = pd.read_csv(
    SKILLS_PATH
)


# ============================================================
# FILTER CS / SOFTWARE OCCUPATIONS
# ============================================================

cs_onet = onet[
    onet["O*NET-SOC Code"].isin(CS_CODES)
].copy()


# ============================================================
# KEEP HOT OR IN-DEMAND TECHNOLOGIES
# ============================================================

important_tech = cs_onet[
    (cs_onet["Hot Technology"] == "Y") |
    (cs_onet["In Demand"] == "Y")
].copy()


# ============================================================
# APPLY NORMALIZATION TO O*NET SKILL NAMES
# ============================================================

important_tech["skill_name"] = (
    important_tech["Workplace Example"]
    .astype(str)
    .str.strip()
    .apply(normalize_skill)
)


# ============================================================
# NORMALIZE THE FINAL SKILL VOCABULARY TOO
# ============================================================

final_skill_names = set(
    skills["Workplace Example"]
    .dropna()
    .astype(str)
    .str.strip()
    .apply(normalize_skill)
)


# ============================================================
# KEEP ONLY SKILLS IN OUR FINAL VOCABULARY
# ============================================================

important_tech = important_tech[
    important_tech["skill_name"].isin(
        final_skill_names
    )
].copy()


# ============================================================
# CALCULATE DEMAND
# ============================================================

skill_demand = (
    important_tech
    .groupby("skill_name")
    .agg(
        occupation_count=(
            "O*NET-SOC Code",
            "nunique"
        ),
        in_demand_count=(
            "In Demand",
            lambda x: (x == "Y").sum()
        )
    )
    .reset_index()
)


# ============================================================
# DEMAND SCORE
# ============================================================

total_occupations = len(CS_CODES)

skill_demand["demand_score"] = (
    skill_demand["in_demand_count"]
    / total_occupations
)


# ============================================================
# SORT
# ============================================================

skill_demand = (
    skill_demand
    .sort_values(
        by="demand_score",
        ascending=False
    )
    .reset_index(drop=True)
)


# ============================================================
# SAVE
# ============================================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

skill_demand.to_csv(
    OUTPUT_PATH,
    index=False
)


# ============================================================
# DISPLAY
# ============================================================

print()
print(
    "===== TECHNICAL SKILL DEMAND ====="
)

print(
    f"CS occupations : "
    f"{total_occupations:,}"
)

print(
    f"Skills evaluated : "
    f"{len(skill_demand):,}"
)

print()
print(
    "Top technical skills by demand:"
)

print(
    skill_demand
    .head(20)
    .to_string(index=False)
)

print()
print(
    f"Saved to: {OUTPUT_PATH}"
)