import json
from pathlib import Path


def build_explainable_report(resume_id, target_role, readiness_result, comparison_result, resume_evidence=None):
    resume_evidence = resume_evidence or {}
    annotated = comparison_result["annotated_role_skills"]

    skill_breakdown = []

    for _, row in annotated.iterrows():
        entry = {
            "skill": row["skill_name"],
            "type": row["skill_type"],
            "status": "present" if row["matched"] else "missing",
            "differentiation_score": round(float(row["differentiation_score"]), 4),
        }

        if row["matched"]:
            entry["evidence"] = resume_evidence.get(
                row["skill_name"],
                "Found in resume (source snippet unavailable)"
            )
        else:
            entry["evidence"] = None

        skill_breakdown.append(entry)

    def sort_key(entry):
        if entry["status"] == "missing" and entry["type"] == "essential":
            return (0, -entry["differentiation_score"])
        if entry["status"] == "missing":
            return (1, -entry["differentiation_score"])
        return (2, -entry["differentiation_score"])

    skill_breakdown.sort(key=sort_key)

    report = {
        "resume_id": resume_id,
        "target_role": target_role,
        "readiness_score": readiness_result["readiness_score"],
        "score_breakdown": {
            "essential_coverage": readiness_result["essential_coverage"],
            "differentiating_coverage": readiness_result["differentiating_coverage"],
            "semantic_similarity": readiness_result["semantic_similarity"],
            "weights": readiness_result["weights"]
        },
        "essential_skills": {
            "matched": comparison_result["essential_matched"],
            "missing": comparison_result["essential_missing"]
        },
        "differentiating_skills": {
            "matched": comparison_result["differentiating_matched"],
            "missing": comparison_result["differentiating_missing"]
        },
        "skill_breakdown": skill_breakdown
    }

    return report


def save_report(report, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(report, f, indent=2)
    print(f"Report saved to: {output_path}")
