import sys
from pathlib import Path

import pandas as pd

from explainable_report import build_explainable_report
from learning_roadmap import build_learning_roadmap
from readiness_score import compute_readiness_score
from resume_jd_comparison import (
    compare_resume_to_role,
    load_role_skill_profile,
)
from resume_reader import extract_resume_text
from role_profile_builder import SUPPORTED_ROLES, slugify
from semantic_similarity import compute_semantic_similarity
from skill_matcher import (
    build_skill_matcher,
    extract_skills_with_evidence,
)


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

SKILLS_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "cs_skills.csv"
)

PROFILE_DIR = (
    BASE_DIR
    / "data"
    / "processed"
    / "role_profiles"
)

JD_TEXT_DIR = (
    BASE_DIR
    / "data"
    / "processed"
    / "role_jds"
)


# ============================================================
# GENERATE READINESS REPORT
# ============================================================

def generate_report(
    resume_text,
    target_role,
    resume_id="uploaded_resume",
):
    """
    Generate the full readiness report and learning roadmap
    for a given resume and target role.
    """

    print(
        "DEBUG 1: generate_report started",
        flush=True,
    )
    print(f"DEBUG BASE_DIR: {BASE_DIR}", flush=True)
    print(f"DEBUG SKILLS_PATH: {SKILLS_PATH}", flush=True)
    print(f"DEBUG PROFILE_DIR: {PROFILE_DIR}", flush=True)
    print(f"DEBUG JD_TEXT_DIR: {JD_TEXT_DIR}", flush=True)
    print(f"DEBUG skills exists: {SKILLS_PATH.exists()}", flush=True)
    print(f"DEBUG profile exists: {PROFILE_DIR.exists()}", flush=True)
    print(f"DEBUG JD dir exists: {JD_TEXT_DIR.exists()}", flush=True)

    # --------------------------------------------------------
    # ROLE
    # --------------------------------------------------------

    slug = slugify(target_role)

    print(
        "DEBUG 2: role slug created",
        flush=True,
    )

    profile_path = (
        PROFILE_DIR
        / f"{slug}.csv"
    )

    jd_text_path = (
        JD_TEXT_DIR
        / f"{slug}.csv"
    )

    # --------------------------------------------------------
    # CHECK ROLE PROFILE
    # --------------------------------------------------------

    if not profile_path.exists():

        raise ValueError(
            f"No precomputed profile found for "
            f"'{target_role}'. "
            f"Supported roles: {SUPPORTED_ROLES}. "
            "Run role_profile_builder.py first if you "
            "added a new role."
        )

    # --------------------------------------------------------
    # BUILD SKILL MATCHER
    # --------------------------------------------------------

    skills = pd.read_csv(
        SKILLS_PATH
    )

    nlp, matcher, skill_variants = (
        build_skill_matcher(skills)
    )

    print(
        "DEBUG 3: skill matcher built",
        flush=True,
    )

    # --------------------------------------------------------
    # EXTRACT RESUME SKILLS
    # --------------------------------------------------------

    resume_evidence = (
        extract_skills_with_evidence(
            nlp,
            matcher,
            skill_variants,
            resume_text,
        )
    )

    print(
        "DEBUG 4: resume skills extracted",
        flush=True,
    )

    resume_skill_set = set(
        resume_evidence.keys()
    )

    # --------------------------------------------------------
    # COMPARE RESUME WITH ROLE
    # --------------------------------------------------------

    role_skills = load_role_skill_profile(
        profile_path
    )

    comparison_result = compare_resume_to_role(
        resume_skill_set,
        role_skills,
    )

    print(
        "DEBUG 5: role comparison complete",
        flush=True,
    )

    # --------------------------------------------------------
    # LOAD JOB DESCRIPTIONS
    # --------------------------------------------------------

    role_jds = pd.read_csv(
        jd_text_path
    )

    jd_texts = (
        role_jds["description"]
        .dropna()
        .astype(str)
        .tolist()
    )

    print(
        f"DEBUG 6: loaded {len(jd_texts)} JD descriptions",
        flush=True,
    )

    # --------------------------------------------------------
    # SEMANTIC SIMILARITY
    # --------------------------------------------------------

    print(
        "DEBUG 7: starting semantic similarity",
        flush=True,
    )

    semantic_similarity = (
        compute_semantic_similarity(
            resume_text,
            jd_texts,
        )
    )

    print(
        "DEBUG 8: semantic similarity complete",
        flush=True,
    )

    # --------------------------------------------------------
    # READINESS SCORE
    # --------------------------------------------------------

    readiness_result = compute_readiness_score(
        essential_matched=(
            comparison_result[
                "essential_matched"
            ]
        ),
        essential_all=(
            comparison_result[
                "essential_matched"
            ]
            + comparison_result[
                "essential_missing"
            ]
        ),
        annotated_role_skills=(
            comparison_result[
                "annotated_role_skills"
            ]
        ),
        semantic_similarity=semantic_similarity,
    )

    # --------------------------------------------------------
    # BUILD EXPLAINABLE REPORT
    # --------------------------------------------------------

    print(
        "DEBUG 9: building report",
        flush=True,
    )

    report = build_explainable_report(
        resume_id=resume_id,
        target_role=target_role,
        readiness_result=readiness_result,
        comparison_result=comparison_result,
        resume_evidence=resume_evidence,
    )

    # --------------------------------------------------------
    # BUILD LEARNING ROADMAP
    # --------------------------------------------------------

    roadmap = build_learning_roadmap(
        comparison_result
    )

    # --------------------------------------------------------
    # COMPLETE
    # --------------------------------------------------------

    print(
        "DEBUG 10: generate_report complete",
        flush=True,
    )

    return {
        "report": report,
        "roadmap": roadmap,
        "resume_skills": sorted(
            resume_skill_set
        ),
        "resume_evidence": resume_evidence,
        "comparison": comparison_result,
        "semantic_similarity": semantic_similarity,
    }


# ============================================================
# COMMAND-LINE TEST
# ============================================================

if __name__ == "__main__":

    if len(sys.argv) != 3:

        print(
            "Usage: python "
            "src/generate_readiness_report.py "
            "<resume_file_path> <target_role>"
        )

        sys.exit(1)

    resume_file_path = sys.argv[1]

    target_role_arg = sys.argv[2]

    # --------------------------------------------------------
    # EXTRACT RESUME TEXT
    # --------------------------------------------------------

    resume_text_input = extract_resume_text(
        resume_file_path
    )

    # --------------------------------------------------------
    # GENERATE REPORT
    # --------------------------------------------------------

    result = generate_report(
        resume_text_input,
        target_role_arg,
        resume_id=Path(
            resume_file_path
        ).stem,
    )

    report_result = result["report"]

    roadmap_result = result["roadmap"]

    # --------------------------------------------------------
    # PRINT RESULTS
    # --------------------------------------------------------

    print()

    print(
        "===== READINESS SCORE ====="
    )

    print(
        f"{report_result['readiness_score']}/100"
    )

    print()

    print(
        "===== ESSENTIAL SKILLS MISSING ====="
    )

    print(
        report_result[
            "essential_skills"
        ]["missing"]
    )

    print()

    print(
        "===== ROADMAP ====="
    )

    for item in roadmap_result:

        print(
            f"- [{item['priority']}] "
            f"{item['skill']}: "
            f"{item['reason']}"
        )