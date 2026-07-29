# pages/name_input.py - ввод имени

import streamlit as st
from utils import play_sound, set_step, show_image
from config import HERO_IMAGES


def render():
    hero = st.session_state.hero
    st.markdown(f'<p class="welcome-text">✨ Ты выбрал {hero}!</p>', unsafe_allow_html=True)

    play_sound(hero)

    st.markdown('<p class="question-text">📝 Как зовут твоего друга?</p>', unsafe_allow_html=True)

    name_input = st.text_input('', placeholder='Напиши имя...', label_visibility='collapsed')

    if st.button("✅ Готово!", use_container_width=True):
        if name_input:
            st.session_state.name = name_input
            st.session_state.name_entered = True
            play_sound(hero)
            set_step('show_hero_with_name')
        else:
            st.warning("Напиши имя друга!")

    # Показываем фото героя
    show_image(HERO_IMAGES.get(hero))