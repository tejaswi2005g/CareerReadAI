from pathlib import Path

import pandas as pd

from skill_normalization import normalize_skill


RESUME_SKILLS_PATH = Path("data/processed/resume_skills.csv")
ROLE_SKILLS_PATH = Path("data/processed/role_skill_profile.csv")


def load_resume_skills(resume_id, resume_skills_path=RESUME_SKILLS_PATH):
    resume_skills = pd.read_csv(resume_skills_path)
    resume_skills["skill_name"] = resume_skills["skill_name"].apply(normalize_skill)
    matched = resume_skills[resume_skills["resume_id"] == resume_id]
    return set(matched["skill_name"].unique())


def load_role_skill_profile(role_skills_path=ROLE_SKILLS_PATH):
    role_skills = pd.read_csv(role_skills_path)

    required_columns = {"skill_name", "differentiation_score", "skill_type"}
    if not required_columns.issubset(role_skills.columns):
        raise ValueError(
            "role skill profile must contain 'skill_name', "
            "'differentiation_score', and 'skill_type'"
        )

    role_skills["skill_name"] = role_skills["skill_name"].apply(normalize_skill)
    return role_skills


def compare_resume_to_role(resume_skill_set, role_skills):
    role_skills = role_skills.copy()
    role_skills["matched"] = role_skills["skill_name"].isin(resume_skill_set)

    essential = role_skills[role_skills["skill_type"] == "essential"]
    differentiating = role_skills[role_skills["skill_type"] == "differentiating"]

    result = {
        "essential_matched": essential[essential["matched"]]["skill_name"].tolist(),
        "essential_missing": essential[~essential["matched"]]["skill_name"].tolist(),
        "differentiating_matched": differentiating[differentiating["matched"]]["skill_name"].tolist(),
        "differentiating_missing": differentiating[~differentiating["matched"]]["skill_name"].tolist(),
        "annotated_role_skills": role_skills
    }

    return result
