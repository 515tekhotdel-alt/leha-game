# game.py - главный файл игры

import streamlit as st
from config import GAME_TITLE
from styles import apply_styles
import pages.welcome
import pages.name_input
import pages.hero_show
import pages.location
import pages.action
import pages.show_action

# Настройка страницы - убираем сайдбар
st.set_page_config(
    page_title="Игра для Леши",
    page_icon="🎮",
    layout="centered",
    initial_sidebar_state="collapsed"  # Сайдбар свернут по умолчанию
)

# Применяем стили
apply_styles()

# Инициализация данных
if 'step' not in st.session_state:
    st.session_state.step = 'welcome'
if 'hero' not in st.session_state:
    st.session_state.hero = None
if 'name' not in st.session_state:
    st.session_state.name = ''
if 'location' not in st.session_state:
    st.session_state.location = None
if 'action' not in st.session_state:
    st.session_state.action = None
if 'name_entered' not in st.session_state:
    st.session_state.name_entered = False

# Заголовок
st.markdown(f"<h1>{GAME_TITLE}</h1>", unsafe_allow_html=True)

# Роутинг по шагам
if st.session_state.step == 'welcome':
    pages.welcome.render()
elif st.session_state.step == 'name':
    pages.name_input.render()
elif st.session_state.step == 'show_hero_with_name':
    pages.hero_show.render()
elif st.session_state.step == 'location':
    pages.location.render()
elif st.session_state.step == 'action':
    pages.action.render()
elif st.session_state.step == 'show_action':
    pages.show_action.render()