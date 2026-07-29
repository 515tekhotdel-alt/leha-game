# pages/action.py - выбор действия

import streamlit as st
from utils import play_sound, set_step, show_image
from config import LOCATION_IMAGES


def render():
    hero = st.session_state.hero
    name = st.session_state.name
    location = st.session_state.location

    st.markdown(f'<p class="welcome-text">🎯 Что будет делать {name}?</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🎮 ИГРАТЬ", use_container_width=True):
            st.session_state.action = 'играет'
            play_sound(hero)
            set_step('show_action')

    with col2:
        if st.button("🍕 КОРМИТЬ", use_container_width=True):
            st.session_state.action = 'кушает'
            play_sound(hero)
            set_step('show_action')

    with col3:
        if st.button("👕 ОДЕТЬ", use_container_width=True):
            st.session_state.action = 'оделся'
            play_sound(hero)
            set_step('show_action')

    # Показываем фото локации
    location_text = "в квартире" if location == 'Квартира' else "на даче"
    image_path = LOCATION_IMAGES.get(hero, {}).get(location)
    show_image(image_path, f'{name} {location_text}')