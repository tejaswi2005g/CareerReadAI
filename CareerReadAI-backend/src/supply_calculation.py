from pathlib import Path

import pandas as pd
from skill_normalization import normalize_skill

# =========================
# FILE PATHS
# =========================

RESUME_PATH = Path(
    "data/raw/resume/Resume/Resume.csv"
)

RESUME_SKILLS_PATH = Path(
    "data/processed/resume_skills.csv"
)

OUTPUT_PATH = Path(
    "data/processed/skill_supply.csv"
)


# =========================
# LOAD DATA
# =========================

print("Loading resume dataset...")

resumes = pd.read_csv(
    RESUME_PATH,
    usecols=["ID"]
)


print("Loading extracted resume skills...")

resume_skills = pd.read_csv(
    RESUME_SKILLS_PATH
)

resume_skills["skill_name"] = (
    resume_skills["skill_name"]
    .apply(normalize_skill)
)

# =========================
# VALIDATE DATA
# =========================

required_columns = {"resume_id", "skill_name"}

if not required_columns.issubset(resume_skills.columns):
    raise ValueError(
        "resume_skills.csv must contain "
        "'resume_id' and 'skill_name'"
    )


# =========================
# TOTAL NUMBER OF RESUMES
# =========================

total_resumes = resumes["ID"].nunique()


# =========================
# COUNT RESUMES PER SKILL
# =========================

skill_supply = (
    resume_skills
    .groupby("skill_name")["resume_id"]
    .nunique()
    .reset_index(name="resume_count")
)


# =========================
# CALCULATE SUPPLY SCORE
# =========================

skill_supply["supply_score"] = (
    skill_supply["resume_count"] / total_resumes
)


# =========================
# SORT BY SUPPLY
# =========================

skill_supply = skill_supply.sort_values(
    "supply_score",
    ascending=False
).reset_index(drop=True)


# =========================
# SAVE OUTPUT
# =========================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

skill_supply.to_csv(
    OUTPUT_PATH,
    index=False
)


# =========================
# RESULTS
# =========================

print()
print("===== CANDIDATE SUPPLY =====")

print(
    f"Reference resumes : {total_resumes:,}"
)

print(
    f"Unique skills     : "
    f"{skill_supply['skill_name'].nunique():,}"
)

print()
print("Top skills by candidate supply:")

print(
    skill_supply.head(20).to_string(index=False)
)

print()
print(f"Saved to: {OUTPUT_PATH}")