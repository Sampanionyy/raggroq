import os
import streamlit as st

from config import MAX_HISTORY, PDF_PATH, WELCOME_MESSAGE
from llm import appeler_groq, construire_prompt
from rag import charger_pdf, creer_embeddings, decouper_texte, rechercher
from ui import (
    afficher_bouton_reset,
    afficher_historique,
    afficher_loader,
    inject_styles,
)


# =========================
# CONFIG PAGE
# =========================

st.set_page_config(page_title="TypeScript RAG", layout="centered")
inject_styles()


# =========================
# VALIDATION
# =========================

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY introuvable dans le fichier .env")
    st.stop()

if not os.path.exists(PDF_PATH):
    st.error(f"Fichier `{PDF_PATH}` introuvable dans le dossier courant.")
    st.stop()


# =========================
# CHARGEMENT (mis en cache)
# =========================

@st.cache_resource(show_spinner=False)
def init_rag():
    texte = charger_pdf(PDF_PATH)
    chunks = decouper_texte(texte)
    model, embeddings = creer_embeddings(chunks)
    return chunks, embeddings, model


placeholder = afficher_loader()
chunks, embeddings, embed_model = init_rag()
placeholder.empty()


# =========================
# SESSION STATE
# =========================

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": WELCOME_MESSAGE}]

if "history" not in st.session_state:
    st.session_state.history = []


# =========================
# UI
# =========================

st.title("Assistant TypeScript")
st.caption(f"RAG · {len(chunks)} chunks · Groq")
st.divider()

afficher_historique(st.session_state.messages)

if question := st.chat_input("Pose ta question sur TypeScript..."):

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    contexte = rechercher(question, chunks, embeddings, embed_model)
    prompt = construire_prompt(question, contexte, st.session_state.history)
    reponse = appeler_groq(prompt)

    with st.chat_message("assistant"):
        st.markdown(reponse)

    st.session_state.messages.append({"role": "assistant", "content": reponse})
    st.session_state.history.extend([("Utilisateur", question), ("Assistant", reponse)])

    if len(st.session_state.history) > MAX_HISTORY:
        st.session_state.history = st.session_state.history[-MAX_HISTORY:]

if len(st.session_state.messages) > 1:
    if afficher_bouton_reset():
        st.session_state.messages = [{"role": "assistant", "content": WELCOME_MESSAGE}]
        st.session_state.history = []
        st.rerun()