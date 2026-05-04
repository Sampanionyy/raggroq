"""
config.py — Constantes et chargement de l'environnement
"""

import os
from dotenv import load_dotenv

load_dotenv()

# --- Groq ---
GROQ_API_KEY: str | None = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.1-8b-instant"

# --- PDF ---
PDF_PATH = "typescript.pdf"

# --- Chunking ---
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# --- Recherche ---
TOP_K = 3

# --- Historique ---
MAX_HISTORY = 6  # nb de tuples (role, msg) conservés

# --- UI ---
WELCOME_MESSAGE = (
    "Bonjour ! Je suis votre assistant TypeScript. "
    "Posez-moi vos questions sur le langage, les types, "
    "les interfaces, les classes... je suis là pour vous aider."
)