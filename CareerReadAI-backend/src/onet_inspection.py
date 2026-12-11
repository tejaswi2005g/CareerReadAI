from pathlib import Path

import pandas as pd

# =========================
# FILE PATHS
# =========================

ONET_PATH = Path(
    "data/raw/onet/software_skills.csv"
)

OUTPUT_PATH = Path(
    "data/processed/cs_skills.csv"
)


# =========================
# CS / SOFTWARE OCCUPATIONS
# =========================

CS_CODES = {
    "15-1211.00",  # Computer Systems Analysts
    "15-1212.00",  # Information Security Analysts
    "15-1221.00",  # Computer and Information Research Scientists
    "15-1231.00",  # Computer Network Support Specialists
    "15-1232.00",  # Computer User Support Specialists
    "15-1241.00",  # Computer Network Architects
    "15-1242.00",  # Database Administrators
    "15-1243.00",  # Database Architects
    "15-1251.00",  # Computer Programmers
    "15-1252.00",  # Software Developers
    "15-1253.00",  # Software Quality Assurance Analysts and Testers
    "15-1254.00",  # Web Developers
    "15-1255.00",  # Web and Digital Interface Designers
    "15-1299.05",  # Information Security Engineers
    "15-1299.08",  # Computer Systems Engineers/Architects
    "15-2051.00",  # Data Scientists
}


# =========================
# NON-TECHNICAL / LOW-VALUE SKILLS
# =========================

EXCLUDED_SKILLS = {
    "Microsoft Word",
    "Microsoft Excel",
    "Microsoft PowerPoint",
    "Microsoft Outlook",
    "Microsoft Access",
    "Microsoft Visio",
    "Microsoft Project",
    "Microsoft SharePoint",
    "Facebook",
    "Microsoft Office software",
}


# =========================
# LOAD DATA
# =========================

print("Loading O*NET Software Skills...")

onet = pd.read_csv(
    ONET_PATH
)


# =========================
# FILTER CS OCCUPATIONS
# =========================

cs_skills = onet[
    onet["O*NET-SOC Code"].isin(CS_CODES)
].copy()


# =========================
# FILTER HOT / IN-DEMAND
# =========================

important_tech = cs_skills[
    (cs_skills["Hot Technology"] == "Y") |
    (cs_skills["In Demand"] == "Y")
].copy()


# =========================
# CREATE SKILL VOCABULARY
# =========================

skills = (
    important_tech[
        [
            "Workplace Example",
            "Hot Technology",
            "In Demand"
        ]
    ]
    .dropna(subset=["Workplace Example"])
)


# =========================
# REMOVE UNWANTED SKILLS
# =========================

skills = skills[
    ~skills["Workplace Example"].isin(
        EXCLUDED_SKILLS
    )
]


# =========================
# COMBINE DUPLICATE SKILLS
# =========================

skills = (
    skills
    .groupby(
        "Workplace Example",
        as_index=False
    )
    .agg(
        hot_technology=(
            "Hot Technology",
            lambda x: "Y" if (x == "Y").any() else "N"
        ),
        in_demand=(
            "In Demand",
            lambda x: "Y" if (x == "Y").any() else "N"
        )
    )
    .sort_values("Workplace Example")
    .reset_index(drop=True)
)


# =========================
# SAVE
# =========================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

skills.to_csv(
    OUTPUT_PATH,
    index=False
)


# =========================
# RESULTS
# =========================

print()
print("===== CS SKILL VOCABULARY =====")

print(
    f"CS occupation records : {len(cs_skills):,}"
)

print(
    f"Hot/In-Demand records  : {len(important_tech):,}"
)

print(
    f"Excluded skills        : "
    f"{len(EXCLUDED_SKILLS):,}"
)

print(
    f"Final unique skills    : "
    f"{len(skills):,}"
)

print()
print("Sample:")

print(
    skills.head(30).to_string(index=False)
)

print()
print(f"Saved to: {OUTPUT_PATH}")