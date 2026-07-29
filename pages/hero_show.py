# pages/hero_show.py - показ героя с именем

import streamlit as st
from utils import play_sound, set_step, show_image
from config import HERO_IMAGES


def render():
    hero = st.session_state.hero
    name = st.session_state.name

    st.markdown(f'<p class="welcome-text">🎉 Знакомьтесь - {name}! 🎉</p>', unsafe_allow_html=True)

    if st.button("👉 ДАЛЬШЕ", use_container_width=True):
        play_sound(hero)
        set_step('location')

    play_sound(hero)
    show_image(HERO_IMAGES.get(hero), f'👋 Это {name} - твой друг {hero}!')