# styles.py - все стили CSS

import streamlit as st


def apply_styles():
    """Применяет все стили к странице"""

    styles = """
    <style>
    /* Скрываем сайдбар полностью */
    .css-1d391kg, .stSidebar, [data-testid="stSidebar"] {
        display: none !important;
    }

    /* Основной фон */
    .stApp {
        background: #1a1a2e !important;
    }

    /* Кнопки - правильные цвета! */
    div.stButton > button {
        background: #FFE66D !important;  /* Ярко-желтый фон */
        color: #1a1a2e !important;       /* Темный текст */
        border: 4px solid #FF6B6B !important;
        border-radius: 25px !important;
        padding: 25px !important;
        width: 100% !important;
        margin: 10px 0 !important;
        transition: all 0.3s !important;
        cursor: pointer !important;
    }

    /* Текст внутри кнопки - ТЕМНЫЙ И КРУПНЫЙ */
    div.stButton > button > div > p {
        font-size: 42px !important;
        font-weight: 900 !important;
        color: #1a1a2e !important;  /* Темный цвет */
        text-align: center !important;
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.4 !important;
    }

    /* При наведении */
    div.stButton > button:hover {
        background: #FF6B6B !important;
        transform: scale(1.05) !important;
        box-shadow: 0 0 50px rgba(255,200,0,0.5) !important;
    }

    div.stButton > button:hover > div > p {
        color: white !important;  /* Белый текст при наведении */
    }

    /* Заголовки - крупные и яркие */
    h1 {
        text-align: center;
        font-size: 50px !important;
        font-weight: 900 !important;
        color: #FFE66D !important;
        margin: 10px 0 !important;
        text-shadow: 2px 2px 10px rgba(255,200,0,0.3) !important;
    }

    .big-text {
        font-size: 46px !important;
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
        font-size: 38px !important;
        text-align: center !important;
        color: #FFE66D !important;
        font-weight: 900 !important;
        padding: 10px !important;
        margin: 8px 0 !important;
    }

    /* Поле ввода */
    .stTextInput > div > div > input {
        font-size: 34px !important;
        font-weight: 700 !important;
        padding: 20px !important;
        border-radius: 15px !important;
        background: white !important;
        color: #1a1a2e !important;
        border: 4px solid #FFE66D !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: #FF6B6B !important;
        box-shadow: 0 0 20px rgba(255,107,107,0.3) !important;
    }

    /* Предупреждения */
    .stAlert {
        font-size: 30px !important;
        font-weight: 700 !important;
        background: #FF6B6B !important;
        color: white !important;
        border-radius: 15px !important;
        padding: 18px !important;
        border: 3px solid #FFE66D !important;
    }

    .stAlert p {
        font-size: 30px !important;
        font-weight: 700 !important;
        color: white !important;
    }

    /* Уменьшаем отступы */
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 0.3rem !important;
        max-width: 800px !important;
        margin: 0 auto !important;
    }

    .stImage {
        margin-top: 5px !important;
        margin-bottom: 5px !important;
    }

    .row-widget.stColumns {
        gap: 12px !important;
    }
    </style>
    """

    st.markdown(styles, unsafe_allow_html=True)