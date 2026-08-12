from pathlib import Path
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent

LOGO_PATH = BASE_DIR / "assets" / "logo.png"


def mostrar_logo(largura=320):
    _, col_centro, _ = st.columns([1, 2, 1])

    with col_centro:
        st.image(
            LOGO_PATH,
            width=largura
        )
