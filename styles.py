# styles.py - все стили CSS

import streamlit as st


def apply_styles():
    """Применяет все стили к странице"""

    styles = """
    <style>
    /* Скрываем сайдбар */
    .css-1d391kg, .stSidebar, [data-testid="stSidebar"] {
        display: none !important;
    }

    .stApp {
        background: #1a1a2e !important;
    }

    /* === КНОПКИ - ТЕКСТ ЧЕРНЫЙ И КРУПНЫЙ === */
    .stButton > button {
        background: #FFE66D !important;
        border: 4px solid #FF6B6B !important;
        border-radius: 25px !important;
        padding: 20px !important;
        width: 100% !important;
        margin: 8px 0 !important;
        height: auto !important;
        min-height: 80px !important;
        transition: all 0.3s !important;
    }

    /* ТЕКСТ ВНУТРИ КНОПКИ - ЧЕРНЫЙ, 48px, ЖИРНЫЙ */
    .stButton > button p {
        font-size: 48px !important;
        font-weight: 900 !important;
        color: #000000 !important;
        margin: 0 !important;
        padding: 0 !important;
        text-align: center !important;
    }

    /* При наведении - фон красный, текст белый */
    .stButton > button:hover {
        background: #FF6B6B !important;
        transform: scale(1.03) !important;
        box-shadow: 0 0 40px rgba(255,200,0,0.4) !important;
    }

    .stButton > button:hover p {
        color: #FFFFFF !important;
    }

    /* === ЗАГОЛОВКИ === */
    h1 {
        text-align: center;
        font-size: 48px !important;
        font-weight: 900 !important;
        color: #FFE66D !important;
        margin: 10px 0 !important;
    }

    .big-text {
        font-size: 44px !important;
        text-align: center !important;
        color: #FFE66D !important;
        font-weight: 900 !important;
        margin: 8px 0 !important;
    }

    .welcome-text {
        font-size: 40px !important;
        text-align: center !important;
        color: #4ECDC4 !important;
        font-weight: 900 !important;
        margin: 8px 0 !important;
    }

    .question-text {
        font-size: 36px !important;
        text-align: center !important;
        color: #FFE66D !important;
        font-weight: 900 !important;
        padding: 10px !important;
        margin: 8px 0 !important;
    }

    /* === ПОЛЕ ВВОДА === */
    .stTextInput > div > div > input {
        font-size: 32px !important;
        font-weight: 700 !important;
        padding: 18px !important;
        border-radius: 15px !important;
        background: #FFFFFF !important;
        color: #1a1a2e !important;
        border: 4px solid #FFE66D !important;
    }

    /* === ПРЕДУПРЕЖДЕНИЯ === */
    .stAlert {
        font-size: 28px !important;
        font-weight: 700 !important;
        background: #FF6B6B !important;
        color: #FFFFFF !important;
        border-radius: 15px !important;
        padding: 15px !important;
    }

    .stAlert p {
        font-size: 28px !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
    }

    /* === ОТСТУПЫ === */
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 0.3rem !important;
    }

    .stImage {
        margin-top: 5px !important;
        margin-bottom: 5px !important;
    }

    .row-widget.stColumns {
        gap: 10px !important;
    }
    </style>
    """

    st.markdown(styles, unsafe_allow_html=True)