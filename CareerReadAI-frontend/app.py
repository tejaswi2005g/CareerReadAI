import sys
from pathlib import Path

import streamlit as st

# ============================================================
# BACKEND PATH
# ============================================================

BACKEND_DIR = Path(__file__).resolve().parent.parent / "CareerReadAI-backend"
BACKEND_SRC = BACKEND_DIR / "src"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

if str(BACKEND_SRC) not in sys.path:
    sys.path.insert(0, str(BACKEND_SRC))


# ============================================================
# BACKEND IMPORTS
# ============================================================

from src.generate_readiness_report import generate_report
from src.resume_reader import extract_resume_text

from components.liquid_chrome import liquid_chrome
from components.spotlight_card import spotlight_card_css
from components.preloader import show_preloader
from components.magic_bento import magic_bento


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="CareerReadAI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# SESSION STATE
# ============================================================

if "analysis_started" not in st.session_state:
    st.session_state["analysis_started"] = False

if "assessment_result" not in st.session_state:
    st.session_state["assessment_result"] = None

if "analysis_file" not in st.session_state:
    st.session_state["analysis_file"] = None

if "analysis_role" not in st.session_state:
    st.session_state["analysis_role"] = None


# ============================================================
# GLOBAL CSS
# ============================================================

st.html("""
<style>

/* ============================================================
   GLOBAL
   ============================================================ */

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    padding: 0;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 15% 10%,
            rgba(85, 35, 180, 0.12),
            transparent 35%
        ),
        radial-gradient(
            ellipse at 85% 45%,
            rgba(110, 50, 220, 0.10),
            transparent 38%
        ),
        #08070d;

    color: white;
}


/* ============================================================
   REMOVE STREAMLIT DEFAULT SPACING
   ============================================================ */

.block-container {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    padding-left: 0 !important;
    padding-right: 0 !important;

    width: 100% !important;
    max-width: none !important;

    margin: 0 !important;
}


/* ============================================================
   HIDE STREAMLIT DEFAULT UI
   ============================================================ */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}


/* ============================================================
   ASSESSMENT CONTENT
   ============================================================ */

.assessment-wrapper {
    width: min(1100px, 90%);
    max-width: 1100px;

    margin-left: auto;
    margin-right: auto;
}


/* ============================================================
   CENTER ALL ASSESSMENT COLUMNS
   ============================================================ */

[data-testid="stHorizontalBlock"] {
    width: min(1100px, 90%) !important;
    max-width: 1100px !important;

    margin-left: auto !important;
    margin-right: auto !important;

    align-items: stretch;
}


/* ============================================================
   ASSESSMENT INTRO
   ============================================================ */

.assessment-intro {
    padding-top: 78px;
    padding-bottom: 45px;

    text-align: center;
}

.assessment-label {
    color: #ad6cff;

    font-size: 12px;
    font-weight: 700;

    letter-spacing: 2px;
    text-transform: uppercase;

    margin-bottom: 12px;
}

.assessment-title {
    color: white;

    font-size: 42px;
    font-weight: 700;

    letter-spacing: -1.5px;
    line-height: 1.15;

    margin-bottom: 14px;
}

.assessment-description {
    color: rgba(255, 255, 255, 0.55);

    font-size: 16px;
    line-height: 1.6;

    max-width: 760px;

    margin-left: auto;
    margin-right: auto;
}


/* ============================================================
   INPUT HEADINGS
   ============================================================ */

.input-title {
    color: white;

    font-size: 19px;
    font-weight: 650;

    margin-bottom: 6px;

    text-align: center;
}

.input-description {
    color: rgba(255, 255, 255, 0.43);

    font-size: 13px;

    margin-bottom: 15px;

    text-align: center;
}


/* ============================================================
   RESUME UPLOADER
   ============================================================ */

[data-testid="stFileUploader"] {
    width: 100% !important;

    min-height: 220px;

    padding: 0 !important;

    border-radius: 24px !important;

    border:
        1px solid
        rgba(255, 255, 255, 0.10) !important;

    background:
        rgba(17, 15, 25, 0.90) !important;

    overflow: hidden;

    transition:
        border-color 0.3s ease,
        box-shadow 0.3s ease,
        transform 0.3s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color:
        rgba(177, 108, 255, 0.42) !important;

    box-shadow:
        0 0 45px
        rgba(145, 75, 255, 0.18);

    transform:
        translateY(-2px);
}


/* ============================================================
   UPLOAD DROPZONE
   ============================================================ */

[data-testid="stFileUploaderDropzone"] {
    width: 100% !important;

    min-height: 220px !important;

    padding: 25px !important;

    background:
        transparent !important;

    border:
        none !important;

    border-radius:
        24px !important;

    display: flex !important;

    align-items: center !important;

    justify-content: center !important;

    text-align: center !important;
}


/* ============================================================
   CENTER DROPZONE CONTENT
   ============================================================ */

[data-testid="stFileUploaderDropzone"] > div {
    width: 100% !important;

    display: flex !important;

    flex-direction: column !important;

    align-items: center !important;

    justify-content: center !important;

    text-align: center !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] {
    display: flex !important;

    flex-direction: column !important;

    align-items: center !important;

    justify-content: center !important;

    text-align: center !important;

    color:
        rgba(255, 255, 255, 0.68) !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] span {
    color:
        rgba(255, 255, 255, 0.65) !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] small {
    color:
        rgba(255, 255, 255, 0.40) !important;
}


/* ============================================================
   UPLOAD BUTTON
   ============================================================ */

[data-testid="stFileUploaderDropzone"] button {
    background:
        linear-gradient(
            135deg,
            #7540d8,
            #b86cff
        ) !important;

    color:
        white !important;

    border:
        none !important;

    border-radius:
        10px !important;

    font-weight:
        600 !important;

    padding:
        10px 20px !important;

    box-shadow:
        0 0 25px
        rgba(145, 75, 255, 0.25) !important;

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease !important;
}

[data-testid="stFileUploaderDropzone"] button:hover {
    transform:
        translateY(-1px);

    box-shadow:
        0 0 35px
        rgba(145, 75, 255, 0.50) !important;
}


/* ============================================================
   UPLOADED FILE
   ============================================================ */

[data-testid="stFileUploaderFile"] {
    background:
        rgba(100, 60, 160, 0.12) !important;

    border:
        1px solid
        rgba(177, 108, 255, 0.22) !important;

    border-radius:
        12px !important;
}


/* ============================================================
   TARGET ROLE CARD
   ============================================================ */

.role-card {
    width: 100%;

    min-height: 220px;

    box-sizing: border-box;

    background:
        rgba(17, 15, 25, 0.90);

    border:
        1px solid
        rgba(255, 255, 255, 0.10);

    border-radius:
        24px;

    padding:
        28px;

    text-align:
        center;

    display:
        flex;

    flex-direction:
        column;

    align-items:
        center;

    justify-content:
        center;

    transition:
        border-color 0.3s ease,
        box-shadow 0.3s ease,
        transform 0.3s ease;
}

.role-card:hover {
    border-color:
        rgba(177, 108, 255, 0.38);

    box-shadow:
        0 0 40px
        rgba(145, 75, 255, 0.15);

    transform:
        translateY(-2px);
}

.role-icon {
    font-size: 29px;

    margin-bottom: 10px;
}

.role-title {
    color:
        white;

    font-size:
        19px;

    font-weight:
        650;

    margin-bottom:
        8px;
}

.role-description {
    color:
        rgba(255, 255, 255, 0.45);

    font-size:
        13px;

    line-height:
        1.5;

    max-width:
        390px;

    margin-left:
        auto;

    margin-right:
        auto;

    margin-bottom:
        0;
}


/* ============================================================
   TARGET ROLE SELECTBOX
   ============================================================ */

div[data-baseweb="select"] {
    width: 100%;
}

div[data-baseweb="select"] > div {
    background:
        rgba(255, 255, 255, 0.045) !important;

    border:
        1px solid
        rgba(255, 255, 255, 0.12) !important;

    border-radius:
        12px !important;

    min-height:
        46px !important;
}

div[data-baseweb="select"] > div:hover {
    border-color:
        rgba(177, 108, 255, 0.40) !important;
}


/* ============================================================
   MORE CAREER PATHS
   ============================================================ */

.career-section {
    margin-top: 55px;

    padding: 28px;

    border-radius: 20px;

    border:
        1px solid
        rgba(255, 255, 255, 0.07);

    background:
        rgba(255, 255, 255, 0.018);

    text-align: center;
}

.career-section-title {
    color:
        rgba(255, 255, 255, 0.82);

    font-size:
        15px;

    font-weight:
        600;

    margin-bottom:
        6px;
}

.career-section-description {
    color:
        rgba(255, 255, 255, 0.40);

    font-size:
        13px;
}


/* ============================================================
   CAREER PATH CARDS
   ============================================================ */

.career-card {
    width: 100%;

    box-sizing: border-box;

    padding: 17px;

    border-radius: 16px;

    border:
        1px solid
        rgba(177, 108, 255, 0.14);

    background:
        rgba(130, 75, 220, 0.045);

    text-align:
        center;

    color:
        rgba(255, 255, 255, 0.55);

    font-size:
        14px;

    transition:
        border-color 0.3s ease,
        background 0.3s ease,
        transform 0.3s ease;
}

.career-card:hover {
    border-color:
        rgba(177, 108, 255, 0.35);

    background:
        rgba(130, 75, 220, 0.09);

    transform:
        translateY(-2px);
}


/* ============================================================
   ANALYZE BUTTON
   ============================================================ */

.analyze-space {
    height: 40px;
}

.stButton {
    display:
        flex;

    justify-content:
        center;
}

.stButton > button {
    width:
        600px !important;

    max-width:
        80% !important;

    min-height:
        54px !important;

    border-radius:
        13px !important;

    border:
        1px solid
        rgba(255, 255, 255, 0.12) !important;

    background:
        linear-gradient(
            135deg,
            #7540d8,
            #b86cff
        ) !important;

    color:
        white !important;

    font-size:
        15px !important;

    font-weight:
        650 !important;

    box-shadow:
        0 0 25px
        rgba(145, 75, 255, 0.25);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}

.stButton > button:hover {
    transform:
        translateY(-2px);

    box-shadow:
        0 0 40px
        rgba(145, 75, 255, 0.55);
}


/* ============================================================
   ALERTS
   ============================================================ */

div[data-testid="stAlert"] {
    width:
        min(600px, 80%);

    margin-left:
        auto;

    margin-right:
        auto;

    border-radius:
        12px;
}


/* ============================================================
   FOOTER
   ============================================================ */

.footer {
    margin-top:
        65px;

    margin-bottom:
        30px;

    padding:
        30px;

    text-align:
        center;

    color:
        rgba(255, 255, 255, 0.30);

    font-size:
        13px;

    border-top:
        1px solid
        rgba(255, 255, 255, 0.06);
}

.footer span {
    margin-left:
        6px;

    margin-right:
        6px;
}


/* ============================================================
   MOBILE
   ============================================================ */

@media (max-width: 800px) {

    .assessment-wrapper {
        width: 90%;
    }

    .assessment-title {
        font-size: 34px;
    }

    .assessment-description {
        font-size: 15px;
    }

    .role-card {
        min-height: 210px;
    }

    .stButton > button {
        max-width: 90% !important;
    }

}

/* =====================================================
       START AGAIN BUTTON
       ===================================================== */
    div.stButton > button {
        background: rgba(132, 0, 255, 0.10);

        color: rgba(216, 180, 254, 0.95);

        border: 1px solid rgba(132, 0, 255, 0.30);

        border-radius: 999px;

        padding: 10px 24px;

        font-size: 14px;

        font-weight: 600;

        transition: all 0.25s ease;
    }

    div.stButton > button:hover {
        background: rgba(132, 0, 255, 0.18);

        border-color: rgba(132, 0, 255, 0.55);

        color: white;

        transform: translateY(-2px);

        box-shadow:
            0 8px 25px
            rgba(132, 0, 255, 0.18);
    }

</style>
""")


# ============================================================
# RESUME UPLOAD STYLING
# ============================================================

spotlight_card_css()


# ============================================================
# ANALYSIS PRELOADER
# ============================================================

if st.session_state["analysis_started"]:

    uploaded_file = st.session_state["analysis_file"]
    target_role = st.session_state["analysis_role"]

    show_preloader(
        10,
        "Preparing your resume..."
    )

    try:

        # ----------------------------------------------------
        # SAVE RESUME TEMPORARILY
        # ----------------------------------------------------

        temp_dir = Path("temp")
        temp_dir.mkdir(exist_ok=True)

        resume_path = temp_dir / uploaded_file.name

        with open(resume_path, "wb") as f:
            f.write(uploaded_file.getbuffer())


        # ----------------------------------------------------
        # EXTRACT RESUME TEXT
        # ----------------------------------------------------

        show_preloader(
            25,
            "Reading your resume..."
        )

        resume_text = extract_resume_text(
            str(resume_path)
        )


        # ----------------------------------------------------
        # RUN AI ASSESSMENT
        # ----------------------------------------------------

        show_preloader(
            45,
            "Analyzing your skills..."
        )

        result = generate_report(
            resume_text,
            target_role,
            resume_id=uploaded_file.name
        )


        # ----------------------------------------------------
        # STORE RESULT
        # ----------------------------------------------------

        st.session_state["assessment_result"] = result


        # ----------------------------------------------------
        # COMPLETE
        # ----------------------------------------------------

        show_preloader(
            100,
            "Resume successfully analyzed."
        )

        import time
        time.sleep(1)

        st.session_state["analysis_started"] = False

        st.rerun()


    except Exception as e:

        st.session_state["analysis_started"] = False

        st.error(
            f"Something went wrong: {e}"
        )

        st.stop()

# ============================================================
# RESULTS PAGE
# ============================================================

if st.session_state["assessment_result"] is not None:

    magic_bento(
        st.session_state["assessment_result"]
    )
    left, center, right = st.columns([1, 1, 1])

    with center:
        start_again = st.button(
            "↻  Start Again",
            key="start_again",
        )

    if start_again:

        st.session_state["assessment_result"] = None
        st.session_state["analysis_started"] = False
        st.session_state["analysis_file"] = None
        st.session_state["analysis_role"] = None

        st.rerun()

    st.stop()

# ============================================================
# LANDING PAGE
# ============================================================

liquid_chrome(
    height=900,

    base_color=(
        0.075,
        0.055,
        0.18,
    ),

    speed=0.30,

    amplitude=0.30,

    frequency_x=3.0,

    frequency_y=3.0,

    interactive=True,
)


# ============================================================
# SCROLL TARGET
# ============================================================

st.html("""
<div id="resume"></div>
""")


# ============================================================
# ASSESSMENT INTRO
# ============================================================

st.html("""
<div class="assessment-wrapper">

    <div class="assessment-intro">

        <div class="assessment-label">
            START YOUR ASSESSMENT
        </div>

        <div class="assessment-title">
            Discover your career readiness
        </div>

        <div class="assessment-description">
            Upload your resume and choose your target role.
            CareerReadAI analyzes your skills, compares them
            with role requirements, and identifies the skills
            you need to strengthen.
        </div>

    </div>

</div>
""")


# ============================================================
# RESUME + TARGET ROLE
# ============================================================

left_column, right_column = st.columns(
    [1, 1],
    gap="large",
)


# ============================================================
# LEFT — RESUME UPLOAD
# ============================================================

with left_column:

    st.html("""
    <div class="input-title">
         Upload your resume
    </div>

    <div class="input-description">
        Upload your latest resume to begin your assessment.
    </div>
    """)

    uploaded_file = st.file_uploader(
        "Upload resume",

        type=[
            "pdf",
            "docx",
        ],

        label_visibility="collapsed",

        key="resume_uploader",
    )


# ============================================================
# RIGHT — TARGET ROLE
# ============================================================

with right_column:

    st.html("""
    <div class="role-card">

        <div class="role-icon">
            🎯
        </div>

        <div class="role-title">
            Choose your target role
        </div>

        <div class="role-description">
            Select the career role you want CareerReadAI
            to evaluate your resume against.
        </div>

    </div>
    """)

    target_role = st.selectbox(
        "Target role",

        [
            "Data Scientist",
            "Data Analyst",
            "Backend Developer",
            "Frontend Developer",
            "DevOps Engineer",
        ],

        label_visibility="collapsed",

        key="target_role",
    )


# ============================================================
# MORE CAREER PATHS
# ============================================================

st.html("""
<div class="assessment-wrapper">

    <div class="career-section">

        <div class="career-section-title">
            ✦ More career paths coming soon
        </div>

        <div class="career-section-description">
            We're expanding CareerReadAI beyond technology roles.
        </div>

    </div>

</div>
""")


# ============================================================
# CAREER PATH CARDS
# ============================================================

career_col1, career_col2, career_col3 = st.columns(
    3,
    gap="medium",
)


with career_col1:

    st.html("""
    <div class="career-card">
        📢 &nbsp; Marketing
    </div>
    """)


with career_col2:

    st.html("""
    <div class="career-card">
        💰 &nbsp; Finance
    </div>
    """)


with career_col3:

    st.html("""
    <div class="career-card">
        🤝 &nbsp; Sales
    </div>
    """)


# ============================================================
# ANALYZE BUTTON SPACING
# ============================================================

st.html("""
<div class="analyze-space"></div>
""")


# ============================================================
# ANALYZE BUTTON
# ============================================================

button_left, button_center, button_right = st.columns(
    [1, 2, 1],
)

with button_center:

    analyze = st.button(
        "✨ Analyze My Resume →",
        use_container_width=True,
    )


# ============================================================
# START ANALYSIS
# ============================================================

if analyze:

    if uploaded_file is None:

        st.warning(
            "Please upload your resume before starting the assessment."
        )

    else:

        st.session_state["analysis_started"] = True

        st.session_state["analysis_file"] = uploaded_file

        st.session_state["analysis_role"] = target_role

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.html("""
<div class="assessment-wrapper">

    <div class="footer">

        ✦ CareerReadAI

        <span>•</span>

        AI-Powered Career Readiness Assessment

    </div>

</div>
""")