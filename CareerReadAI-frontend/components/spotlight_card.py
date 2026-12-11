import streamlit as st


def spotlight_card_css():

    st.html("""
    <style>

    /* =========================================================
       RESUME UPLOAD CARD
       ========================================================= */

    [data-testid="stFileUploader"] {
        position: relative;

        width: 100%;
        min-height: 220px;

        padding: 0 !important;

        border-radius: 24px !important;

        border: 1px solid
            rgba(255, 255, 255, 0.10) !important;

        background:
            rgba(17, 15, 25, 0.92) !important;

        overflow: hidden;

        transition:
            border-color 0.3s ease,
            box-shadow 0.3s ease,
            transform 0.3s ease;
    }


    /* =========================================================
       HOVER EFFECT
       ========================================================= */

    [data-testid="stFileUploader"]:hover {

        border-color:
            rgba(177, 108, 255, 0.45) !important;

        box-shadow:
            0 0 45px
            rgba(145, 75, 255, 0.20);

        transform:
            translateY(-2px);
    }


    /* =========================================================
       DROPZONE
       ========================================================= */

    [data-testid="stFileUploaderDropzone"] {

        width: 100% !important;

        min-height: 220px !important;

        padding: 35px !important;

        display: flex !important;

        align-items: center !important;

        justify-content: center !important;

        background:
            transparent !important;

        border:
            none !important;

        border-radius:
            24px !important;

        box-sizing:
            border-box !important;
    }


    /* =========================================================
       UPLOAD BUTTON
       ========================================================= */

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
            10px 18px !important;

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


    /* =========================================================
       UPLOAD INSTRUCTIONS
       ========================================================= */

    [data-testid="stFileUploaderDropzoneInstructions"] {

        color:
            rgba(255, 255, 255, 0.70) !important;
    }


    [data-testid="stFileUploaderDropzoneInstructions"] span {

        color:
            rgba(255, 255, 255, 0.65) !important;
    }


    /* =========================================================
       FILE SIZE / SUPPORT TEXT
       ========================================================= */

    [data-testid="stFileUploaderDropzoneInstructions"] small {

        color:
            rgba(255, 255, 255, 0.40) !important;
    }


    /* =========================================================
       UPLOADED FILE
       ========================================================= */

    [data-testid="stFileUploaderFile"] {

        background:
            rgba(100, 60, 160, 0.12) !important;

        border:
            1px solid
            rgba(177, 108, 255, 0.22) !important;

        border-radius:
            12px !important;
    }


    /* =========================================================
       FILE NAME
       ========================================================= */

    [data-testid="stFileUploaderFile"] span {

        color:
            rgba(255, 255, 255, 0.85) !important;
    }


    /* =========================================================
       REMOVE BUTTON
       ========================================================= */

    [data-testid="stFileUploaderFile"] button {

        color:
            rgba(255, 255, 255, 0.60) !important;
    }


    [data-testid="stFileUploaderFile"] button:hover {

        color:
            white !important;
    }


    </style>
    """)