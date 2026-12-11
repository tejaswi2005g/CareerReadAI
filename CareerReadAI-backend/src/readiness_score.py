import pandas as pd


WEIGHT_ESSENTIAL = 0.5
WEIGHT_DIFFERENTIATING = 0.3
WEIGHT_SEMANTIC = 0.2


def compute_essential_coverage(essential_matched, essential_all):
    if len(essential_all) == 0:
        return 1.0
    return len(essential_matched) / len(essential_all)


def compute_differentiating_coverage(annotated_role_skills):
    differentiating = annotated_role_skills[
        annotated_role_skills["skill_type"] == "differentiating"
    ]

    total_weight = differentiating["differentiation_score"].sum()

    if total_weight == 0:
        return 0.0

    matched_weight = differentiating[differentiating["matched"]]["differentiation_score"].sum()

    return matched_weight / total_weight


def compute_readiness_score(essential_matched, essential_all, annotated_role_skills, semantic_similarity):
    essential_component = compute_essential_coverage(essential_matched, essential_all)
    differentiating_component = compute_differentiating_coverage(annotated_role_skills)

    overall = (
        WEIGHT_ESSENTIAL * essential_component
        + WEIGHT_DIFFERENTIATING * differentiating_component
        + WEIGHT_SEMANTIC * semantic_similarity
    )

    return {
        "readiness_score": round(overall * 100, 1),
        "essential_coverage": round(essential_component * 100, 1),
        "differentiating_coverage": round(differentiating_component * 100, 1),
        "semantic_similarity": round(semantic_similarity * 100, 1),
        "weights": {
            "essential": WEIGHT_ESSENTIAL,
            "differentiating": WEIGHT_DIFFERENTIATING,
            "semantic": WEIGHT_SEMANTIC
        }
    }
