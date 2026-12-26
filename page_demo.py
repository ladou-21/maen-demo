"""Page « Démonstration », protégée par un mot de passe."""

import hmac
import json
from pathlib import Path

import streamlit as st

FICHIER_CAS = Path(__file__).parent / "cas.json"


def lire_mot_de_passe_attendu():
    """Renvoie le secret, ou une chaîne vide s'il est absent."""
    try:
        return str(st.secrets["MOT_DE_PASSE"])
    except (KeyError, FileNotFoundError):
        return ""


st.write("Maen est un assistant qui répond à des questions d'urbanisme et de patrimoine à Lannion.")
st.write("Il cite le document, la page et l'article de chaque règle.")
st.write("Choisissez un des quatre bâtiments publics ci-dessous.")

attendu = lire_mot_de_passe_attendu()
if not attendu.strip():
    st.error("La démonstration n'est pas configurée.")
    st.stop()

if not st.session_state.get("acces_autorise", False):
    saisi = st.text_input("Mot de passe", type="password")
    if saisi:
        if hmac.compare_digest(saisi.encode("utf-8"), attendu.encode("utf-8")):
            # Seul le résultat est gardé, jamais le mot de passe.
            st.session_state["acces_autorise"] = True
            st.rerun()
        else:
            st.error("Mot de passe incorrect.")
    st.stop()

cas = json.loads(FICHIER_CAS.read_text(encoding="utf-8"))
cas_par_nom = {c["nom"]: c for c in cas}

nom_choisi = st.selectbox("Bâtiment public", list(cas_par_nom))
cas_choisi = cas_par_nom[nom_choisi]

st.write(f"Zone : {cas_choisi['zone']}")
st.write(f"Secteur : {cas_choisi['secteur']}")
st.write(f"Type : {cas_choisi['type']}")
st.write("Les cas d'essai sont en cours de vérification.")
