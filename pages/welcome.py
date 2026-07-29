# pages/welcome.py - выбор героя

import streamlit as st
from utils import play_sound, set_step
from config import HERO_IMAGES
from utils import show_image


def render():
    st.markdown('<p class="welcome-text">🌟 Кто будет твоим другом?</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🐕 СОБАКА", use_container_width=True):
            st.session_state.hero = 'Собака'
            play_sound('Собака')
            set_step('name')

    with col2:
        if st.button("🦆 ГУСЬ", use_container_width=True):
            st.session_state.hero = 'Гусь'
            play_sound('Гусь')
            set_step('name')