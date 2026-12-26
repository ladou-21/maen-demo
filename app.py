"""Point d'entrée de la démonstration publique de Maen."""

import streamlit as st

st.set_page_config(
    page_title="Maen, démonstration",
    initial_sidebar_state="expanded",
)

st.title("Maen, démonstration")
st.caption(
    "Aucune donnée personnelle n'est demandée. "
    "Cette page présente des systèmes d'intelligence artificielle. "
    "Voir Mentions légales et confidentialité."
)

pg = st.navigation(
    [
        st.Page("page_demo.py", title="Démonstration", default=True),
        st.Page("page_mentions.py", title="Mentions légales et confidentialité"),
    ]
)
pg.run()
