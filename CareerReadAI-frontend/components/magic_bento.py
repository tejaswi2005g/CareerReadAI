import streamlit as st
import html
import json


def _safe(value):
    """Safely convert backend values to HTML text."""
    return html.escape(str(value))


def _skill_pills(skills, missing=False):
    if not skills:
        return '<span class="empty-text">None detected</span>'

    result = ""

    for skill in skills:
        css_class = "skill-pill missing" if missing else "skill-pill"

        result += f"""
        <span class="{css_class}">
            {_safe(skill)}
        </span>
        """

    return result


def _roadmap(roadmap):
    if not roadmap:
        return """
        <div class="empty-roadmap">
            Your current profile does not have additional
            learning recommendations.
        </div>
        """

    result = ""

    for index, item in enumerate(roadmap, 1):

        skill = _safe(item.get("skill", "Skill"))
        priority = _safe(item.get("priority", "Recommended"))
        reason = _safe(item.get("reason", ""))

        priority_lower = priority.lower()

        if priority_lower == "essential":
            badge_class = "essential"
        else:
            badge_class = "differentiating"

        result += f"""
        <div class="roadmap-item">

            <div class="roadmap-number">
                {index:02d}
            </div>

            <div class="roadmap-content">

                <div class="roadmap-top">

                    <span class="roadmap-skill">
                        {skill}
                    </span>

                    <span class="roadmap-badge {badge_class}">
                        {priority}
                    </span>

                </div>

                <div class="roadmap-reason">
                    {reason}
                </div>

            </div>

        </div>
        """

    return result


def magic_bento(result):

    report = result.get("report", {})
    comparison = result.get("comparison", {})
    roadmap = result.get("roadmap", [])
    resume_skills = result.get("resume_skills", [])

    # ========================================================
    # DATA
    # ========================================================

    score = float(report.get("readiness_score", 0))

    target_role = report.get(
        "target_role",
        "Target Role"
    )

    resume_id = report.get(
        "resume_id",
        "Uploaded Resume"
    )

    essential_matched = comparison.get(
        "essential_matched",
        []
    )

    essential_missing = comparison.get(
        "essential_missing",
        []
    )

    differentiating_matched = comparison.get(
        "differentiating_matched",
        []
    )

    # The current backend roadmap contains the differentiating
    # skills recommended for learning.
    differentiating_missing = [
        item.get("skill")
        for item in roadmap
        if item.get("priority", "").lower()
        == "differentiating"
    ]

    # Remove duplicates while preserving order.
    differentiating_missing = list(
        dict.fromkeys(
            skill
            for skill in differentiating_missing
            if skill
        )
    )

    essential_total = (
        len(essential_matched)
        + len(essential_missing)
    )

    coverage = (
        round(
            len(essential_matched)
            / essential_total
            * 100
        )
        if essential_total
        else 0
    )

    # ========================================================
    # SCORE LABEL
    # ========================================================

    if score >= 80:
        score_label = "Excellent readiness"
    elif score >= 60:
        score_label = "Strong foundation"
    elif score >= 40:
        score_label = "Developing readiness"
    else:
        score_label = "Needs improvement"

    # ========================================================
    # SAFE DATA
    # ========================================================

    score_text = f"{score:.1f}"
    role_text = _safe(target_role)
    resume_text = _safe(resume_id)

    # ========================================================
    # MAGIC BENTO
    # ========================================================

    st.html(f"""
    <style>

    /* ========================================================
       MAGIC BENTO — CAREERREADAI
       ======================================================== */

    .cr-bento-section {{
        width: min(1100px, 90%);
        margin: 0 auto;
        padding: 70px 0 80px;

        color: white;

        --glow-color:
            132, 0, 255;

        --background-dark:
            #120F17;

        --border-color:
            #2F293A;
    }}


    /* ========================================================
       HEADER
       ======================================================== */

    .cr-bento-header {{
        text-align: center;
        margin-bottom: 40px;
    }}

    .cr-bento-label {{
        font-size: 20px;
        font-weight: 700;
        letter-spacing: 2.5px;
        text-transform: uppercase;

        color:
            rgba(190, 140, 255, 0.85);

        margin-bottom: 12px;
    }}

    .cr-bento-title {{
        font-size: 50px;
        font-weight: 700;
        letter-spacing: -1.5px;
        line-height: 1.15;

        color: white;

        margin-bottom: 12px;
    }}

    .cr-bento-subtitle {{
        font-size: 20px;

        color:
            rgba(255,255,255,0.45);

        line-height: 1.6;
    }}

    .cr-bento-role {{
        color:
            rgba(255,255,255,0.82);

        font-weight: 600;
    }}


    /* ========================================================
       GRID
       ======================================================== */

    .cr-bento-grid {{
        display: grid;

        grid-template-columns:
            1.15fr
            1fr
            1fr;

        grid-template-rows:
            260px
            260px;

        gap: 8px;

        width: 100%;
    }}


    /* ========================================================
       CARD
       ======================================================== */

    .cr-bento-card {{
        position: relative;

        overflow: hidden;

        min-width: 0;

        padding: 25px;

        border:
            1px solid
            rgba(47,41,58,0.95);

        border-radius: 18px;

        background:
            #120F17;

        box-sizing: border-box;

        isolation: isolate;

        transition:
            transform 0.3s ease,
            border-color 0.3s ease,
            box-shadow 0.3s ease;
    }}

    .cr-bento-card::before {{
        content: "";

        position: absolute;

        inset: 0;

        background:
            radial-gradient(
                circle at var(--mouse-x, 50%) var(--mouse-y, 50%),
                rgba(
                    132,
                    0,
                    255,
                    var(--glow-intensity,0)
                ),
                transparent
                var(--glow-radius,300px)
            );

        pointer-events: none;

        z-index: -1;
    }}

    .cr-bento-card::after {{
        content: "";

        position: absolute;

        inset: 0;

        border-radius: inherit;

        padding: 1px;

        background:
            radial-gradient(
                circle at
                var(--mouse-x, 50%)
                var(--mouse-y, 50%),
                rgba(132,0,255,0.85),
                transparent 38%
            );

        -webkit-mask:
            linear-gradient(#fff 0 0)
            content-box,
            linear-gradient(#fff 0 0);

        -webkit-mask-composite:
            xor;

        mask-composite:
            exclude;

        opacity:
            var(--glow-intensity, 0);

        pointer-events: none;

        transition:
            opacity 0.25s ease;
    }}

    .cr-bento-card:hover {{
        transform:
            translateY(-2px);

        border-color:
            rgba(132,0,255,0.35);

        box-shadow:
            0 15px 45px
            rgba(55,20,90,0.20);
    }}


    /* ========================================================
       CARD HEADER
       ======================================================== */

    .cr-card-label {{
        color:
            rgba(255,255,255,0.38);

        font-size:
            12px;

        font-weight:
            700;

        letter-spacing:
            1.5px;

        text-transform:
            uppercase;

        margin-bottom:
            12px;
    }}

    .cr-card-title {{
        color:
            white;

        font-size:
            22px;

        font-weight:
            650;

        line-height:
            1.3;

        margin-bottom:
            8px;
    }}

    .cr-card-description {{
        color:
            rgba(255,255,255,0.45);

        font-size:
            14px;

        line-height:
            1.55;

        margin-bottom:
            14px;
    }}


    /* ========================================================
       SCORE CARD
       ======================================================== */

    .cr-score-card {{
        grid-row:
            span 2;

        display:
            flex;

        flex-direction:
            column;

        justify-content:
            center;

        align-items:
            center;

        text-align:
            center;

        background:
            radial-gradient(
                circle at 50% 45%,
                rgba(132,0,255,0.16),
                transparent 60%
            ),
            #120F17;
    }}

    .cr-score {{
        color:
            white;

        font-size:
            88px;

        font-weight:
            750;

        letter-spacing:
            -6px;

        line-height:
            0.95;

        text-shadow:
            0 0 40px
            rgba(132,0,255,0.30);
    }}

    .cr-score-max {{
        color:
            rgba(255,255,255,0.32);

        font-size:
            13px;

        margin-top:
            8px;
    }}

    .cr-score-status {{
        margin-top:
            20px;

        padding:
            7px 13px;

        border-radius:
            999px;

        background:
            rgba(132,0,255,0.09);

        border:
            1px solid
            rgba(132,0,255,0.20);

        color:
            rgba(216,180,254,0.88);

        font-size:
            14px;
    }}


    /* ========================================================
       SUMMARY
       ======================================================== */

    .cr-summary-row {{
        display:
            flex;

        flex-wrap:
            wrap;

        gap:
            7px;

        margin-bottom:
            14px;
    }}

    .cr-summary {{
        padding:
            6px 9px;

        border-radius:
            7px;

        background:
            rgba(255,255,255,0.04);

        border:
            1px solid
            rgba(255,255,255,0.06);

        color:
            rgba(255,255,255,0.62);

        font-size:
            12px;
    }}

    .cr-summary.missing {{
        color:
            rgba(216,180,254,0.90);

        border-color:
            rgba(132,0,255,0.18);

        background:
            rgba(132,0,255,0.08);
    }}


    /* ========================================================
       SKILLS
       ======================================================== */

    .cr-skill-pills {{
        display:
            flex;

        flex-wrap:
            wrap;

        gap:
            6px;

        max-height:
            112px;

        overflow:
            hidden;
    }}

    .skill-pill {{
        display:
            inline-flex;

        align-items:
            center;

        padding:
            6px 10px;

        border-radius:
            999px;

        background:
            rgba(255,255,255,0.045);

        border:
            1px solid
            rgba(255,255,255,0.07);

        color:
            rgba(255,255,255,0.67);

        font-size:
            13px;

        line-height:
            1.2;
    }}

    .skill-pill.missing {{
        background:
            rgba(132,0,255,0.10);

        border-color:
            rgba(132,0,255,0.22);

        color:
            rgba(216,180,254,0.92);
    }}

    .empty-text {{
        color:
            rgba(255,255,255,0.28);

        font-size:
            13px;
    }}


    /* ========================================================
       STANDOUT
       ======================================================== */

    .cr-standout-card {{
        background:
            radial-gradient(
                circle at 90% 10%,
                rgba(132,0,255,0.15),
                transparent 48%
            ),
            #120F17;
    }}

    .cr-standout-note {{
        color:
            rgba(255,255,255,0.45);

        font-size:
            14px;

        line-height:
            1.55;

        margin-bottom:
            14px;
    }}


    /* ========================================================
       ROADMAP
       ======================================================== */

    .cr-roadmap-section {{
        margin-top:
            65px;
    }}

    .cr-roadmap-header {{
        text-align:
            center;

        margin-bottom:
            28px;
    }}

    .cr-roadmap-title {{
        color:
            white;

        font-size:
            34px;

        font-weight:
            700;

        letter-spacing:
            -0.6px;

        line-height:
            1.2;

        margin-bottom:
            8px;
    }}

    .cr-roadmap-description {{
        color:
            rgba(255,255,255,0.42);

        font-size:
            14px;

        line-height:
            1.5;
    }}

    .cr-roadmap {{
        border:
            1px solid
            rgba(255,255,255,0.07);

        border-radius:
            18px;

        background:
            rgba(18,15,23,0.80);

        overflow:
            hidden;
    }}

    .roadmap-item {{
        display:
            flex;

        gap:
            17px;

        padding:
            20px 22px;

        border-bottom:
            1px solid
            rgba(255,255,255,0.05);

        transition:
            background 0.25s ease;
    }}

    .roadmap-item:hover {{
        background:
            rgba(132,0,255,0.045);
    }}

    .roadmap-item:last-child {{
        border-bottom:
            none;
    }}

    .roadmap-number {{
        width:
            34px;

        min-width:
            34px;

        height:
            34px;

        display:
            flex;

        align-items:
            center;

        justify-content:
            center;

        border-radius:
            9px;

        background:
            rgba(132,0,255,0.08);

        border:
            1px solid
            rgba(132,0,255,0.15);

        color:
            rgba(216,180,254,0.78);

        font-size:
            11px;

        font-weight:
            700;
    }}

    .roadmap-content {{
        flex:
            1;
    }}

    .roadmap-top {{
        display:
            flex;

        align-items:
            center;

        gap:
            9px;

        margin-bottom:
            6px;
    }}

    .roadmap-skill {{
        color:
            white;

        font-size:
            17px;

        font-weight:
            650;

        line-height:
            1.3;
    }}

    .roadmap-badge {{
        padding:
            4px 8px;

        border-radius:
            999px;

        font-size:
            10px;

        font-weight:
            700;

        letter-spacing:
            0.6px;

        text-transform:
            uppercase;

        line-height:
            1.2;
    }}

    .roadmap-badge.essential {{
        background:
            rgba(239,68,68,0.08);

        border:
            1px solid
            rgba(239,68,68,0.13);

        color:
            rgba(252,165,165,0.85);
    }}

    .roadmap-badge.differentiating {{
        background:
            rgba(132,0,255,0.08);

        border:
            1px solid
            rgba(132,0,255,0.16);

        color:
            rgba(216,180,254,0.85);
    }}

    .roadmap-reason {{
        color:
            rgba(255,255,255,0.42);

        font-size:
            14px;

        line-height:
            1.6;
    }}

    .empty-roadmap {{
        padding:
            30px;

        text-align:
            center;

        color:
            rgba(255,255,255,0.30);

        font-size:
            14px;
    }}


    /* ========================================================
       RESUME INFO
       ======================================================== */

    .cr-resume-info {{
        text-align:
            center;

        margin-top:
            28px;

        color:
            rgba(255,255,255,0.25);

        font-size:
            13px;
    }}


    /* ========================================================
       MOBILE
       ======================================================== */

    @media (max-width: 800px) {{

        .cr-bento-section {{
            width:
                90%;
        }}

        .cr-bento-title {{
            font-size:
                34px;
        }}

        .cr-bento-label {{
            font-size:
                14px;
        }}

        .cr-bento-subtitle {{
            font-size:
                16px;
        }}

        .cr-bento-grid {{
            grid-template-columns:
                1fr;

            grid-template-rows:
                auto;
        }}

        .cr-score-card {{
            grid-row:
                auto;

            min-height:
                280px;
        }}

        .cr-score {{
            font-size:
                72px;
        }}

        .cr-card-title {{
            font-size:
                20px;
        }}

        .cr-card-description {{
            font-size:
                14px;
        }}

        .cr-roadmap-title {{
            font-size:
                28px;
        }}

        .roadmap-skill {{
            font-size:
                16px;
        }}

        .roadmap-reason {{
            font-size:
                13px;
        }}

    }}

    </style>


    <div class="cr-bento-section">

        <!-- ==================================================
             HEADER
             ================================================== -->

        <div class="cr-bento-header">

            <div class="cr-bento-label">
                CAREERREADAI ASSESSMENT
            </div>

            <div class="cr-bento-title">
                Your career readiness
            </div>

            <div class="cr-bento-subtitle">
                Assessment for
                <span class="cr-bento-role">
                    {role_text}
                </span>
            </div>

        </div>


        <!-- ==================================================
             BENTO GRID
             ================================================== -->

        <div class="cr-bento-grid">


            <!-- ==================================================
                 SCORE
                 ================================================== -->

            <div
                class="cr-bento-card cr-score-card"
                onmousemove="crBentoMove(event, this)"
                onclick="crBentoClick(event, this)"
            >

                <div class="cr-card-label">
                    Readiness Score
                </div>

                <div class="cr-score">
                    {score_text}
                </div>

                <div class="cr-score-max">
                    out of 100
                </div>

                <div class="cr-score-status">
                    {score_label}
                </div>

            </div>


            <!-- ==================================================
                 ESSENTIAL SKILLS
                 ================================================== -->

            <div
                class="cr-bento-card"
                onmousemove="crBentoMove(event, this)"
                onclick="crBentoClick(event, this)"
            >

                <div class="cr-card-label">
                    Essential Skills
                </div>

                <div class="cr-card-title">
                    Core role requirements
                </div>

                <div class="cr-card-description">
                    Skills considered essential for
                    your selected career path.
                </div>

                <div class="cr-summary-row">

                    <span class="cr-summary">
                        ✓ {len(essential_matched)} matched
                    </span>

                    <span class="cr-summary missing">
                        ✕ {len(essential_missing)} missing
                    </span>

                    <span class="cr-summary">
                        {coverage}% coverage
                    </span>

                </div>

                <div class="cr-skill-pills">

                    {_skill_pills(essential_matched)}

                </div>

            </div>


            <!-- ==================================================
                 YOUR SKILLS
                 ================================================== -->

            <div
                class="cr-bento-card"
                onmousemove="crBentoMove(event, this)"
                onclick="crBentoClick(event, this)"
            >

                <div class="cr-card-label">
                    Resume Analysis
                </div>

                <div class="cr-card-title">
                    Your Skills
                </div>

                <div class="cr-card-description">
                    Skills detected from your uploaded resume.
                </div>

                <div class="cr-skill-pills">

                    {_skill_pills(resume_skills)}

                </div>

            </div>


            <!-- ==================================================
                 MISSING SKILLS
                 ================================================== -->

            <div
                class="cr-bento-card"
                onmousemove="crBentoMove(event, this)"
                onclick="crBentoClick(event, this)"
            >

                <div class="cr-card-label">
                    Skill Gaps
                </div>

                <div class="cr-card-title">
                    Skills to Develop
                </div>

                <div class="cr-card-description">
                    Essential skills currently missing
                    from your resume.
                </div>

                <div class="cr-skill-pills">

                    {_skill_pills(
                        essential_missing,
                        missing=True
                    )}

                </div>

            </div>


            <!-- ==================================================
                 STANDOUT
                 ================================================== -->

            <div
                class="cr-bento-card cr-standout-card"
                onmousemove="crBentoMove(event, this)"
                onclick="crBentoClick(event, this)"
            >

                <div class="cr-card-label">
                    Differentiation
                </div>

                <div class="cr-card-title">
                    Skills to Stand Out
                </div>

                <div class="cr-standout-note">
                    In-demand skills that could strengthen
                    your profile and help differentiate you
                    from other candidates.
                </div>

                <div class="cr-skill-pills">

                    {_skill_pills(
                        differentiating_missing,
                        missing=True
                    )}

                </div>

            </div>

        </div>


        <!-- ==================================================
             LEARNING ROADMAP
             ================================================== -->

        <div class="cr-roadmap-section">

            <div class="cr-roadmap-header">

                <div class="cr-roadmap-title">
                    Your Learning Roadmap
                </div>

                <div class="cr-roadmap-description">
                    A prioritized path based on your current
                    career readiness gaps.
                </div>

            </div>

            <div class="cr-roadmap">

                {_roadmap(roadmap)}

            </div>

        </div>


        <!-- ==================================================
             RESUME INFO
             ================================================== -->

        <div class="cr-resume-info">
            Analyzed resume: {resume_text}
        </div>

    </div>


    <!-- ======================================================
         INTERACTIONS
         ====================================================== -->

    <script>

    function crBentoMove(event, card) {{

        const rect =
            card.getBoundingClientRect();

        const x =
            ((event.clientX - rect.left)
            / rect.width) * 100;

        const y =
            ((event.clientY - rect.top)
            / rect.height) * 100;

        card.style.setProperty(
            "--mouse-x",
            x + "%"
        );

        card.style.setProperty(
            "--mouse-y",
            y + "%"
        );

        card.style.setProperty(
            "--glow-intensity",
            "1"
        );

        card.style.setProperty(
            "--glow-radius",
            "300px"
        );
    }}


    function crBentoClick(event, card) {{

        const ripple =
            document.createElement("div");

        const rect =
            card.getBoundingClientRect();

        const x =
            event.clientX - rect.left;

        const y =
            event.clientY - rect.top;

        const size =
            Math.max(
                rect.width,
                rect.height
            ) * 2;

        ripple.style.position =
            "absolute";

        ripple.style.width =
            size + "px";

        ripple.style.height =
            size + "px";

        ripple.style.left =
            (x - size / 2) + "px";

        ripple.style.top =
            (y - size / 2) + "px";

        ripple.style.borderRadius =
            "50%";

        ripple.style.pointerEvents =
            "none";

        ripple.style.background =
            "radial-gradient(circle, rgba(132,0,255,0.25), transparent 65%)";

        ripple.style.transform =
            "scale(0)";

        ripple.style.opacity =
            "1";

        ripple.style.transition =
            "transform 0.8s ease, opacity 0.8s ease";

        card.appendChild(ripple);

        requestAnimationFrame(() => {{

            ripple.style.transform =
                "scale(1)";

            ripple.style.opacity =
                "0";

        }});

        setTimeout(() => {{

            ripple.remove();

        }}, 850);

    }}

    </script>
    """)