import streamlit as st


def show_preloader(progress, text="Analyzing your resume..."):
    progress = max(0, min(100, int(progress)))

    st.html(f"""
    <style>
        .cr-preloader {{
            position: fixed;
            inset: 0;
            z-index: 999999;
            background:
                radial-gradient(
                    circle at 50% 45%,
                    rgba(112, 55, 210, 0.16),
                    transparent 42%
                ),
                #08070d;

            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;

            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;
        }}

        .cr-preloader-content {{
            width: min(520px, 80vw);
            text-align: center;
        }}

        .cr-preloader-percent {{
            font-size: clamp(72px, 11vw, 120px);
            line-height: 1;
            font-weight: 700;
            letter-spacing: -0.06em;
            color: #ffffff;

            text-shadow:
                0 0 35px rgba(168, 85, 247, 0.35);

            margin-bottom: 24px;
        }}

        .cr-preloader-text {{
            color: rgba(255,255,255,0.62);
            font-size: 15px;
            letter-spacing: 0.01em;
            margin-bottom: 28px;
        }}

        .cr-progress-track {{
            width: 100%;
            height: 3px;
            background: rgba(255,255,255,0.10);
            border-radius: 999px;
            overflow: hidden;
        }}

        .cr-progress-fill {{
            height: 100%;
            width: {progress}%;
            background: linear-gradient(
                90deg,
                #7c3aed,
                #a855f7,
                #c084fc
            );
            border-radius: 999px;

            box-shadow:
                0 0 18px rgba(168,85,247,0.7);

            transition: width 0.45s ease;
        }}

        .cr-preloader-brand {{
            position: fixed;
            bottom: 38px;

            color: rgba(255,255,255,0.32);
            font-size: 12px;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }}
    </style>

    <div class="cr-preloader">

        <div class="cr-preloader-content">

            <div class="cr-preloader-percent">
                {progress}%
            </div>

            <div class="cr-preloader-text">
                {text}
            </div>

            <div class="cr-progress-track">
                <div class="cr-progress-fill"></div>
            </div>

        </div>

        <div class="cr-preloader-brand">
            CareerReadAI
        </div>

    </div>
    """)