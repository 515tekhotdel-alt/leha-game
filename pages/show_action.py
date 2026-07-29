# pages/show_action.py - показ действия

import streamlit as st
from utils import play_sound, show_image, reset_game
from config import ACTION_IMAGES, ACTION_TEXTS, ACTION_EMOJIS


def render():
    hero = st.session_state.hero
    name = st.session_state.name
    action = st.session_state.action

    st.markdown(f'<p class="big-text">🌟 {name} {ACTION_TEXTS[action]}!</p>', unsafe_allow_html=True)

    if st.button("🔄 Начать заново", use_container_width=True):
        reset_game()

    play_sound(hero)

    # Показываем фото действия
    image_path = ACTION_IMAGES.get(hero, {}).get(action)
    show_image(image_path, f'{name} {action}!')