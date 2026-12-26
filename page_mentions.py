"""Page « Mentions légales et confidentialité », jamais protégée."""

from pathlib import Path

import streamlit as st

texte = (Path(__file__).parent / "mentions.md").read_text(encoding="utf-8")

if "À COMPLÉTER" in texte:
    st.warning("Page non finalisée. Ne pas partager le lien.")

st.markdown(texte)
