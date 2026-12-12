# CareerReadAI
### An Explainable, Market-Aware Career Readiness Framework Using Semantic Resume–Job Analysis

CareerReadAI is an AI-powered career readiness assessment framework that evaluates how well a candidate's resume aligns with the requirements of a target job role. Instead of simply matching resumes with job descriptions, it identifies skill gaps, distinguishes essential skills from differentiating skills, and prioritizes learning opportunities using employer demand and candidate-side skill availability.

The system generates an explainable career readiness report and a personalized learning roadmap to help candidates make informed upskilling decisions.

## Problem Statement

Traditional resume screening and job recommendation systems primarily focus on matching candidates with job openings. However, they often provide limited insight into:

- Which essential skills a candidate is missing.
- Which additional skills can improve their competitiveness.
- How current employer demand influences skill priorities.
- What candidates should learn to improve their career readiness.

CareerReadAI addresses these limitations by combining semantic resume–job analysis with market-aware skill prioritization and explainable readiness assessment.

## Key Features

- **Resume Analysis:** Extracts relevant technical skills from uploaded resumes.
- **Semantic Job Matching:** Compares resume content with job descriptions using semantic similarity rather than relying only on exact keyword matches.
- **Skill Gap Identification:** Identifies skills present in job requirements but missing from the candidate's resume.
- **Essential and Differentiating Skill Classification:** Separates baseline role requirements from skills that can provide an additional competitive advantage.
- **Market-Aware Skill Prioritization:** Evaluates employer demand and candidate-side skill availability.
- **Differentiation Score:** Prioritizes skills based on their demand and relative availability.
- **Career Readiness Assessment:** Combines essential skill coverage, differentiating skill coverage, and semantic similarity.
- **Explainable Reports:** Provides insights into skill matches, missing skills, and improvement areas.
- **Learning Roadmap:** Suggests learning priorities based on identified skill gaps.

## Methodology

CareerReadAI follows a modular pipeline:

1. **Resume Processing:** Extracts and preprocesses text from the candidate's resume.
2. **Skill Extraction:** Identifies technical skills and maps them to standardized skill names.
3. **Semantic Matching:** Uses Sentence-BERT embeddings and cosine similarity to compare resume content with target-role job descriptions.
4. **Skill Gap Analysis:** Identifies missing essential and differentiating skills.
5. **Demand Analysis:** Calculates how frequently each skill appears in relevant job descriptions.
6. **Supply Analysis:** Estimates the availability of skills across the resume dataset.
7. **Differentiation Scoring:** Prioritizes skills using the relationship between employer demand and candidate-side supply.
8. **Readiness Assessment:** Calculates an overall career readiness score.
9. **Report Generation:** Produces an explainable report and learning roadmap.

## Core Algorithms

### 1. Semantic Similarity

CareerReadAI uses the Sentence Transformer model `all-MiniLM-L6-v2` to generate text embeddings.

Cosine similarity is used to compare the resume embedding with the aggregated job-description representation.

This enables contextual matching beyond exact keyword overlap.

### 2. Demand and Supply Analysis

For each skill \(s\):

**Employer Demand**

Demand(s) = Number of job postings containing skill s / Total relevant job postings

**Candidate-Side Supply**

Supply(s) = Number of resumes containing skill s / Total resumes

### 3. Differentiation Score

The Differentiation Score identifies skills that have relatively high employer demand and lower candidate-side availability.

DS(s) = Demand(s) × (1 − Supply(s))

A higher score indicates a potentially valuable skill to prioritize for upskilling.

### 4. Career Readiness Score

The framework combines three components:

- Essential Skill Coverage: 50%
- Differentiating Skill Coverage: 30%
- Semantic Similarity: 20%

**Readiness Score**

Readiness = (0.5 × Essential Coverage) + (0.3 × Differentiating Coverage) + (0.2 × Semantic Similarity)

The weights represent the framework's scoring design parameters.

## Technology Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| NLP and Text Processing | spaCy, NLTK |
| Semantic Embeddings | Sentence-BERT |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Similarity Measurement | Cosine Similarity |
| Data Format | CSV |

## Project Structure

```text
CareerReadAI/
│
├── CareerReadAI-backend/
│   ├── data/
│   │   └── processed/
│   │       ├── cs_skills.csv
│   │       ├── differentiation_scores.csv
│   │       ├── skill_demand.csv
│   │       ├── skill_supply.csv
│   │       ├── technical_skill_demand.csv
│   │       └── role_profiles/
│   │
│   ├── src/
│   │   ├── differentiation_score.py
│   │   ├── explainable_report.py
│   │   ├── generate_readiness_report.py
│   │   ├── learning_roadmap.py
│   │   ├── resume_reader.py
│   │   ├── resume_skill_extraction.py
│   │   ├── semantic_similarity.py
│   │   ├── skill_matcher.py
│   │   ├── skill_normalization.py
│   │   └── ...
│   │
│   ├── requirements.txt
│   └── README.MD
│
├── CareerReadAI-frontend/
│   ├── components/
│   └── app.py
│
├── desktop/
│   ├── launcher.py
│   └── streamlit_server.py
│
├── CareerReadAI.spec
└── .gitignore
```

## Installation and Execution

### Prerequisites

- Python 3.10 or later (use a version compatible with the listed dependencies).
- Git.
- pip.

### 1. Clone the repository

```bash
git clone https://github.com/tejaswi2005g/CareerReadAI.git
cd CareerReadAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r CareerReadAI-backend/requirements.txt
```

### 4. Run the application

```bash
streamlit run CareerReadAI-frontend/app.py
```

The application should open in your browser at the local Streamlit address displayed in the terminal.

## Dataset Information

The project uses structured datasets for resume skill extraction, employer skill demand, candidate-side skill supply, and role-specific skill profiles.

The original job-description CSV corpus is excluded from this public repository because it contains recruiter and company contact information and its redistribution permissions have not been established.

To reproduce the full report-generation workflow, provide an appropriately licensed job-description dataset in:

```text
CareerReadAI-backend/data/processed/role_jds/
```

The role-specific CSV files must contain a `description` column and follow the role naming conventions expected by the application.

The preprocessed skill-demand, skill-supply, differentiation, and role-profile files are included in the repository.

## Applications

- Career guidance and readiness assessment.
- Resume improvement and skill-gap analysis.
- Placement preparation for students and graduates.
- Market-aware upskilling recommendations.
- Career development and learning platforms.

## Future Enhancements

- Integration with regularly updated job-market datasets.
- Expanded occupation and skill coverage.
- Improved evaluation of readiness-score reliability.
- More personalized learning recommendations.
- Additional visualizations for skill demand and supply trends.

## Project Information

**Project:** CareerReadAI  
**Category:** Artificial Intelligence | Natural Language Processing | Career Analytics  
**Focus:** Explainable AI, Semantic Analysis, Skill-Gap Identification and Market-Aware Career Readiness

---

*CareerReadAI aims to bridge the gap between candidate capabilities and evolving industry requirements through explainable, data-driven career readiness assessment.*