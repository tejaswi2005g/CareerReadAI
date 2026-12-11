import re
from pathlib import Path

import pandas as pd
from skill_matcher import build_skill_matcher
from skill_normalization import normalize_skill

# ============================================================
# CONFIG
# ============================================================
#
# Add every role your app should offer in the dropdown here.
# Each one gets its own precomputed profile file.

SUPPORTED_ROLES = [
    "Data Scientist",
    "Data Analyst",
    "Backend Developer",
    "Frontend Developer",
    "DevOps Engineer",
]

MIN_JD_COUNT = 30
ESSENTIAL_TOP_K = 6
ESSENTIAL_MIN_FLOOR = 0.3

TITLE_CANDIDATES = ["title", "job_title"]
DESCRIPTION_CANDIDATES = ["description", "job_description"]


# ============================================================
# FILE PATHS
# ============================================================

POSTINGS_PATH = Path("data/raw/jd/postings.csv")
SKILLS_PATH = Path("data/processed/cs_skills.csv")
SUPPLY_PATH = Path("data/processed/skill_supply.csv")

PROFILE_DIR = Path("data/processed/role_profiles")
JD_TEXT_DIR = Path("data/processed/role_jds")


def slugify(role_name):
    """'Data Scientist' -> 'data_scientist' (used for filenames)"""
    return re.sub(r"[^a-z0-9]+", "_", role_name.lower()).strip("_")


def build_profile_for_role(
    target_role,
    postings,
    title_col,
    desc_col,
    nlp,
    matcher,
    skill_variants,
    supply
):
    """
    Build and save the essential/differentiating skill profile
    for a single target role.
    """

    role_postings = postings[
        postings[title_col]
        .astype(str)
        .str.contains(target_role, case=False, na=False)
    ].copy()

    role_postings = role_postings.dropna(subset=[desc_col])

    total_jds = len(role_postings)

    print(f"\n--- {target_role} ---")
    print(f"Job postings matched: {total_jds}")

    if total_jds == 0:
        print(
            f"SKIPPED: no postings found for '{target_role}'. "
            "Check spelling or try a broader term."
        )
        return

    if total_jds < MIN_JD_COUNT:
        print(
            f"WARNING: only {total_jds} postings found. "
            f"Demand ratios may be unstable with fewer than "
            f"{MIN_JD_COUNT} postings."
        )

    slug = slugify(target_role)

    # Save JD text subset for semantic_similarity.py
    JD_TEXT_DIR.mkdir(parents=True, exist_ok=True)

    (
        role_postings[["job_id", desc_col]]
        .rename(columns={desc_col: "description"})
        .to_csv(JD_TEXT_DIR / f"{slug}.csv", index=False)
    )

    # Extract skills from every JD for this role
    skill_jd_counts = {}

    texts = role_postings[desc_col].astype(str).tolist()

    for doc in nlp.pipe(
        texts,
        batch_size=50,
        disable=["parser", "ner", "lemmatizer", "tagger"]
    ):

        matches = matcher(doc)
        found_skills = set()

        for match_id, start, end in matches:

            matched_text = doc[start:end].text.strip()

            canonical_skill = skill_variants.get(matched_text)

            if canonical_skill is None:
                for variant, canonical in skill_variants.items():
                    if variant.lower() == matched_text.lower():
                        canonical_skill = canonical
                        break

            if canonical_skill:
                found_skills.add(normalize_skill(canonical_skill))

        for skill in found_skills:
            skill_jd_counts[skill] = skill_jd_counts.get(skill, 0) + 1

    if not skill_jd_counts:
        print(
            f"SKIPPED: no vocabulary skills found in "
            f"'{target_role}' job descriptions."
        )
        return

    demand_df = pd.DataFrame([
        {
            "skill_name": skill,
            "jd_count": count,
            "demand_ratio": count / total_jds
        }
        for skill, count in skill_jd_counts.items()
    ])

    role_profile = demand_df.merge(
        supply[["skill_name", "supply_score"]],
        on="skill_name",
        how="left"
    )

    role_profile["supply_score"] = role_profile["supply_score"].fillna(0)

    role_profile["differentiation_score"] = (
        role_profile["demand_ratio"] * (1 - role_profile["supply_score"])
    )

    # Rank-based essential definition: the top K most in-demand
    # skills for this role are essential, subject to a minimum
    # floor so a skill mentioned in very few postings never
    # becomes "essential" just because nothing else cleared the
    # floor. This is more robust than a fixed threshold, since
    # how concentrated demand is (one dominant term vs many
    # near-synonymous phrasings) varies a lot by role.

    top_k = (
        role_profile
        .sort_values("demand_ratio", ascending=False)
        .head(ESSENTIAL_TOP_K)
    )

    essential_skills = set(
        top_k[top_k["demand_ratio"] >= ESSENTIAL_MIN_FLOOR]["skill_name"]
    )

    role_profile["skill_type"] = role_profile["skill_name"].apply(
        lambda s: "essential" if s in essential_skills else "differentiating"
    )

    role_profile = role_profile.sort_values(
        "differentiation_score", ascending=False
    ).reset_index(drop=True)

    PROFILE_DIR.mkdir(parents=True, exist_ok=True)

    role_profile.to_csv(PROFILE_DIR / f"{slug}.csv", index=False)

    print(
        f"Essential: {(role_profile['skill_type']=='essential').sum()} | "
        f"Differentiating: {(role_profile['skill_type']=='differentiating').sum()}"
    )
    print(f"Saved to: {PROFILE_DIR / f'{slug}.csv'}")


def main():

    print("Loading job postings...")
    postings = pd.read_csv(POSTINGS_PATH, low_memory=False)

    title_col = next((c for c in TITLE_CANDIDATES if c in postings.columns), None)
    desc_col = next((c for c in DESCRIPTION_CANDIDATES if c in postings.columns), None)

    if title_col is None or desc_col is None:
        raise ValueError(
            "Could not find expected title/description columns.\n"
            f"Available columns: {postings.columns.tolist()}\n"
            "Update TITLE_CANDIDATES / DESCRIPTION_CANDIDATES."
        )

    print(f"Using '{title_col}' / '{desc_col}'")

    print("Loading CS skill vocabulary...")
    skills = pd.read_csv(SKILLS_PATH)

    print("Building skill matcher...")
    nlp, matcher, skill_variants = build_skill_matcher(skills)

    print("Loading candidate skill supply...")
    supply = pd.read_csv(SUPPLY_PATH)
    supply["skill_name"] = supply["skill_name"].apply(normalize_skill)

    for role in SUPPORTED_ROLES:
        build_profile_for_role(
            role, postings, title_col, desc_col,
            nlp, matcher, skill_variants, supply
        )

    print("\nAll role profiles built.")


if __name__ == "__main__":
    main()