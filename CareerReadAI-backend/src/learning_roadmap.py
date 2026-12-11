import json
from pathlib import Path


RESOURCE_LOOKUP = {
    "SQL": ["Mode Analytics SQL Tutorial", "freeCodeCamp SQL Course"],
    "Python": ["Python for Everybody (Coursera)", "Automate the Boring Stuff"],
    "Docker": ["Docker official Get Started guide", "Docker Mastery (Udemy)"],
    "Kafka": ["Confluent Kafka Tutorials", "Apache Kafka documentation"],
    "AWS": ["AWS Cloud Practitioner Essentials", "AWS Skill Builder"],
    "Azure": ["Microsoft Learn: Azure Fundamentals"],
    "Kubernetes": ["Kubernetes official documentation", "KodeKloud Kubernetes course"],
    "Terraform": ["HashiCorp Learn: Terraform"],
    "Power BI": ["Microsoft Learn: Power BI"],
}


def get_resources(skill_name):
    return RESOURCE_LOOKUP.get(skill_name, [f"Search for beginner-friendly {skill_name} tutorials"])


def build_learning_roadmap(comparison_result, max_differentiating=5):
    annotated = comparison_result["annotated_role_skills"]

    missing_essential = annotated[
        (annotated["skill_type"] == "essential") & (~annotated["matched"])
    ].copy()

    missing_differentiating = (
        annotated[
            (annotated["skill_type"] == "differentiating") & (~annotated["matched"])
        ]
        .sort_values(by="differentiation_score", ascending=False)
        .head(max_differentiating)
        .copy()
    )

    roadmap = []

    for _, row in missing_essential.iterrows():
        roadmap.append({
            "skill": row["skill_name"],
            "priority": "essential",
            "reason": "Required for this role but not found in your resume.",
            "resources": get_resources(row["skill_name"])
        })

    for _, row in missing_differentiating.iterrows():
        roadmap.append({
            "skill": row["skill_name"],
            "priority": "differentiating",
            "reason": (
                "In demand for this role and comparatively uncommon among candidates "
                f"(differentiation score: {row['differentiation_score']:.2f}) -- "
                "learning this could help you stand out."
            ),
            "resources": get_resources(row["skill_name"])
        })

    return roadmap


def save_roadmap(roadmap, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(roadmap, f, indent=2)
    print(f"Roadmap saved to: {output_path}")
