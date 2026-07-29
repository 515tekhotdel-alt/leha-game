# utils.py - вспомогательные функции

import streamlit as st
import os
import base64
from config import SOUNDS

def play_sound(hero):
    """Воспроизводит звук для выбранного героя"""
    sound_file = SOUNDS.get(hero)
    if sound_file and os.path.exists(sound_file):
        with open(sound_file, "rb") as f:
            data = f.read()
            b64 = base64.b64encode(data).decode()
            audio_html = f"""
                <audio autoplay>
                    <source src="data:audio/wav;base64,{b64}" type="audio/wav">
                </audio>
            """
            st.markdown(audio_html, unsafe_allow_html=True)

def show_image(image_path, text=""):
    """Показывает фото с подписью"""
    if not image_path or not os.path.exists(image_path):
        # Пробуем другие расширения
        extensions = ['.png', '.jpg', '.jpeg', '.PNG', '.JPG', '.JPEG']
        found = False
        for ext in extensions:
            test_path = image_path.replace('.jpg', ext) if image_path.endswith('.jpg') else image_path
            if os.path.exists(test_path):
                _display_image(test_path, text)
                found = True
                break
        if not found:
            st.warning(f"Нет фото: {image_path}")
    else:
        _display_image(image_path, text)

def _display_image(path, text):
    """Внутренняя функция для отображения фото"""
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image(path, width=400)
        if text:
            st.markdown(f"<h3 style='text-align: center; color: #FFE66D;'>{text}</h3>", unsafe_allow_html=True)

def set_step(step):
    """Устанавливает шаг игры"""
    st.session_state.step = step
    st.rerun()

def reset_game():
    """Сбрасывает игру в начальное состояние"""
    keys = ['step', 'hero', 'name', 'location', 'action', 'name_entered']
    for key in keys:
        if key in st.session_state:
            st.session_state[key] = None if key != 'step' else 'welcome'
    st.session_state.name = ''
    st.rerun()