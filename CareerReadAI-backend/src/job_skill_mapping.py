import pandas as pd

# Load job-skill dataset
job_skills = pd.read_csv(
    "data/raw/jd/jobs/job_skills.csv"
)

# Load skill mapping dataset
skill_mapping = pd.read_csv(
    "data/raw/jd/mappings/skills.csv"
)

# Convert skill abbreviations into skill names
standardized = job_skills.merge(
    skill_mapping,
    on="skill_abr",
    how="left"
)

print("===== STANDARDIZED JOB SKILLS =====")
print(standardized.head(10))

print()
print("Columns:")
print(standardized.columns)

# Calculate skill demand
skill_demand = (
    standardized
    .groupby("skill_name")["job_id"]
    .nunique()
    .reset_index(name="job_count")
)

# Sort from highest demand to lowest
skill_demand = skill_demand.sort_values(
    by="job_count",
    ascending=False
)

print()
print("===== SKILL DEMAND =====")
print(skill_demand)

# Total number of unique jobs
total_jobs = standardized["job_id"].nunique()

# Calculate demand score
skill_demand["demand_score"] = (
    skill_demand["job_count"] / total_jobs
)

print()
print("===== SKILL DEMAND SCORE =====")
print(skill_demand)

# Save skill demand data
skill_demand.to_csv(
    "data/processed/skill_demand.csv",
    index=False
)

print()
print("Skill demand data saved successfully.")