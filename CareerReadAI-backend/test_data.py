import pandas as pd

# Resume dataset
resume = pd.read_csv("data/raw/resume/Resume/Resume.csv")

print("===== RESUME DATASET =====")
print(resume.columns)
print()
print(resume.head())
print()
print(resume.info())

print("\n" + "="*80 + "\n")


# Skill mapping dataset
skills = pd.read_csv("data/raw/jd/mappings/skills.csv")

print("===== SKILL MAPPING DATASET =====")
print(skills.columns)
print()
print(skills.head(20))
print()
print(skills.info())