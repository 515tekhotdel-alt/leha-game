# pages/location.py - выбор места

import streamlit as st
from utils import play_sound, set_step, show_image
from config import HERO_IMAGES


def render():
    hero = st.session_state.hero
    name = st.session_state.name

    st.markdown(f'<p class="welcome-text">🏠 Куда пойдет {name}?</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🏢 КВАРТИРА", use_container_width=True):
            st.session_state.location = 'Квартира'
            play_sound(hero)
            set_step('action')

    with col2:
        if st.button("🌳 ДАЧА", use_container_width=True):
            st.session_state.location = 'Дача'
            play_sound(hero)
            set_step('action')

    show_image(HERO_IMAGES.get(hero), f'👋 {name} ждет!')