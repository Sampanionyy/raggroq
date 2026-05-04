"""
ui.py — Composants HTML/CSS réutilisables pour Streamlit
"""

import streamlit as st


STYLES = """
<style>
    .stChatInputContainer { padding-top: 10px; }
    footer { visibility: hidden; }
    .assistant-bubble pre {
        background: #2d2d2d;
        border-radius: 8px;
        padding: 10px;
        overflow-x: auto;
        font-size: 0.85rem;
    }
</style>
"""

LOADER_HTML = """
<div style="
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 60vh;
    text-align: center;
    gap: 24px;
">
    <h1 style="font-size: 2rem; font-weight: 700; margin: 0;">
        On est content de vous voir pour apprendre TypeScript
    </h1>
    <p style="font-size: 1.1rem; color: gray; margin: 0;">
        Veuillez patienter... on arrive avec de bons cours pour vous
    </p>
    <div style="
        width: 48px;
        height: 48px;
        border: 4px solid #e0e0e0;
        border-top-color: #1e3a5f;
        border-radius: 50%;
        animation: spin 0.9s linear infinite;
    "></div>
</div>
<style>
    @keyframes spin { to { transform: rotate(360deg); } }
</style>
"""


def inject_styles() -> None:
    st.markdown(STYLES, unsafe_allow_html=True)


def afficher_loader() -> st.delta_generator.DeltaGenerator:
    """Affiche le loader pleine page et retourne le placeholder pour le vider ensuite."""
    placeholder = st.empty()
    placeholder.markdown(LOADER_HTML, unsafe_allow_html=True)
    return placeholder


def afficher_historique(messages: list[dict]) -> None:
    for msg in messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])


def afficher_bouton_reset() -> bool:
    st.divider()
    return st.button("Réinitialiser la conversation")