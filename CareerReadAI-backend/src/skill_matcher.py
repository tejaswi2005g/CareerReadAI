import spacy
from spacy.matcher import PhraseMatcher

from skill_normalization import normalize_skill


# ============================================================
# RESUME SKILL ALIASES
# ============================================================

RESUME_ALIASES = {
    "React.js": "React",
    "ReactJS": "React",
    "React JS": "React",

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


# ============================================================
# BUILD SKILL MATCHER
# ============================================================

def build_skill_matcher(skills_df, nlp=None):

    # --------------------------------------------------------
    # IMPORTANT:
    # Use a blank English spaCy pipeline instead of
    # spacy.load("en_core_web_sm").
    #
    # CareerReadAI only needs:
    #   1. PhraseMatcher
    #   2. sentence boundaries for evidence
    #
    # It does NOT need POS tagging, dependency parsing,
    # NER, or any other en_core_web_sm component.
    # --------------------------------------------------------

    if nlp is None:

        print(
            "DEBUG: Creating lightweight spaCy pipeline...",
            flush=True,
        )

        nlp = spacy.blank("en")

        # Required because extract_skills_with_evidence()
        # uses span.sent
        nlp.add_pipe("sentencizer")

        print(
            "DEBUG: Lightweight spaCy pipeline ready",
            flush=True,
        )

    # --------------------------------------------------------
    # BUILD SKILL VARIANTS
    # --------------------------------------------------------

    skill_variants = {}

    for skill in (
        skills_df["Workplace Example"]
        .dropna()
        .astype(str)
        .str.strip()
        .drop_duplicates()
    ):

        canonical = normalize_skill(skill)

        skill_variants[skill] = canonical

    # --------------------------------------------------------
    # ADD RESUME ALIASES
    # --------------------------------------------------------

    for variant, canonical in RESUME_ALIASES.items():

        skill_variants[variant] = canonical

    # --------------------------------------------------------
    # ADD CANONICAL SKILLS
    # --------------------------------------------------------

    for canonical in set(skill_variants.values()):

        if canonical not in skill_variants:

            skill_variants[canonical] = canonical

    # --------------------------------------------------------
    # BUILD PHRASE MATCHER
    # --------------------------------------------------------

    print(
        "DEBUG: Building PhraseMatcher...",
        flush=True,
    )

    matcher = PhraseMatcher(
        nlp.vocab,
        attr="LOWER",
    )

    patterns = [
        nlp.make_doc(variant)
        for variant in skill_variants
    ]

    matcher.add(
        "TECH_SKILL",
        patterns,
    )

    print(
        f"DEBUG: PhraseMatcher ready with "
        f"{len(patterns)} patterns",
        flush=True,
    )

    return (
        nlp,
        matcher,
        skill_variants,
    )


# ============================================================
# EXTRACT SKILLS WITH EVIDENCE
# ============================================================

def extract_skills_with_evidence(
    nlp,
    matcher,
    skill_variants,
    text,
):

    doc = nlp(text)

    matches = matcher(doc)

    found = {}

    for match_id, start, end in matches:

        span = doc[start:end]

        matched_text = span.text.strip()

        canonical_skill = skill_variants.get(
            matched_text
        )

        # ----------------------------------------------------
        # CASE-INSENSITIVE FALLBACK
        # ----------------------------------------------------

        if canonical_skill is None:

            matched_lower = matched_text.lower()

            for variant, canonical in (
                skill_variants.items()
            ):

                if variant.lower() == matched_lower:

                    canonical_skill = canonical

                    break

        # ----------------------------------------------------
        # STORE EVIDENCE
        # ----------------------------------------------------

        if canonical_skill:

            canonical_skill = normalize_skill(
                canonical_skill
            )

            if canonical_skill not in found:

                found[canonical_skill] = (
                    span.sent.text.strip()
                )

    return found