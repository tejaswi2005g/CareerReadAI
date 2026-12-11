from pathlib import Path

import pandas as pd
import spacy
from skill_normalization import normalize_skill
from spacy.matcher import PhraseMatcher

RESUME_PATH = Path("data/raw/resume/Resume/Resume.csv")
SKILLS_PATH = Path("data/processed/cs_skills.csv")
OUTPUT_PATH = Path("data/processed/resume_skills.csv")


print("Loading resume dataset...")
resumes = pd.read_csv(RESUME_PATH)

print("Loading CS skill vocabulary...")
skills = pd.read_csv(SKILLS_PATH)


if "Resume_str" not in resumes.columns:
    raise ValueError(
        "Resume dataset must contain 'Resume_str'"
    )

if "Workplace Example" not in skills.columns:
    raise ValueError(
        "CS skills dataset must contain 'Workplace Example'"
    )


print("Loading spaCy model...")
nlp = spacy.load("en_core_web_sm")


# ============================================================
# BUILD MATCHING VOCABULARY
# ============================================================

skill_variants = {}


# Original O*NET names
for skill in (
    skills["Workplace Example"]
    .dropna()
    .astype(str)
    .str.strip()
    .drop_duplicates()
):

    canonical = normalize_skill(skill)

    skill_variants[skill] = canonical


# Add explicit resume variants
resume_aliases = {
    "React.js": "React",
    "ReactJS": "React",

    "NodeJS": "Node.js",
    "Node JS": "Node.js",

    "TypeScript": "TypeScript",

    "NumPy": "NumPy",

    "REST API": "RESTful API",
    "REST APIs": "RESTful API",
    "RESTful API": "RESTful API",

    "Spring Framework": "Spring Framework",
    "Spring Boot": "Spring Framework",
    "Spring MVC": "Spring Framework",
    "Spring Cloud": "Spring Framework",
}


for variant, canonical in resume_aliases.items():
    skill_variants[variant] = canonical


# ============================================================
# ENSURE CANONICAL SKILL NAMES ARE ALWAYS MATCHABLE
# ============================================================
#
# cs_skills.csv often only contains long O*NET phrasing (e.g.
# "Structured query language SQL", "Oracle Java", "Microsoft
# Azure software", "Amazon Web Services AWS software"), while
# resumes almost always use the short canonical form ("SQL",
# "Java", "Azure", "AWS"). Without this step, PhraseMatcher can
# only match the long O*NET phrase literally, and will never
# match the common short form that resumes actually use --
# causing widely-used skills to silently show zero supply even
# when they appear in many resumes.
#
# This adds every unique canonical skill name as its own
# matcher pattern (mapping to itself), so the short form is
# always matchable in addition to any longer O*NET phrasing.

for canonical in set(skill_variants.values()):

    if canonical not in skill_variants:

        skill_variants[canonical] = canonical


# ============================================================
# CREATE PHRASE MATCHER
# ============================================================

matcher = PhraseMatcher(
    nlp.vocab,
    attr="LOWER"
)

patterns = []

for variant in skill_variants:

    patterns.append(
        nlp.make_doc(variant)
    )


matcher.add(
    "TECH_SKILL",
    patterns
)


print(
    f"Skill variants loaded: {len(patterns):,}"
)


# ============================================================
# EXTRACT SKILLS
# ============================================================

results = []

print("Extracting skills from resumes...")


for _, row in resumes.iterrows():

    resume_id = row["ID"]

    resume_text = str(
        row["Resume_str"]
    )

    doc = nlp(resume_text)

    matches = matcher(doc)

    found_skills = set()


    for match_id, start, end in matches:

        matched_text = (
            doc[start:end]
            .text
            .strip()
        )

        canonical_skill = skill_variants.get(
            matched_text
        )

        if canonical_skill is None:

            # Case-insensitive fallback
            for variant, canonical in skill_variants.items():

                if variant.lower() == matched_text.lower():

                    canonical_skill = canonical
                    break


        if canonical_skill:

            found_skills.add(
                normalize_skill(canonical_skill)
            )


    for skill in found_skills:

        results.append(
            {
                "resume_id": resume_id,
                "skill_name": skill
            }
        )


# ============================================================
# CREATE DATAFRAME
# ============================================================

resume_skills = pd.DataFrame(
    results
)


if not resume_skills.empty:

    resume_skills = (
        resume_skills
        .drop_duplicates(
            subset=[
                "resume_id",
                "skill_name"
            ]
        )
    )


# ============================================================
# SAVE
# ============================================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

resume_skills.to_csv(
    OUTPUT_PATH,
    index=False
)


# ============================================================
# RESULTS
# ============================================================

print()

print(
    "===== RESUME SKILL EXTRACTION ====="
)

print(
    f"Resumes processed : {len(resumes):,}"
)

print(
    f"Skills extracted  : {len(resume_skills):,}"
)

if not resume_skills.empty:

    print(
        f"Unique resumes    : "
        f"{resume_skills['resume_id'].nunique():,}"
    )

    print(
        f"Unique skills     : "
        f"{resume_skills['skill_name'].nunique():,}"
    )

else:

    print("Unique resumes    : 0")
    print("Unique skills     : 0")


print()
print("Sample results:")

if not resume_skills.empty:

    print(
        resume_skills
        .head(20)
        .to_string(index=False)
    )

else:

    print("No skills were extracted.")


print()
print(
    f"Saved to: {OUTPUT_PATH}"
)