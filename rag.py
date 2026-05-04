"""
rag.py — Chargement PDF, chunking, embeddings, recherche
"""

import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from config import CHUNK_OVERLAP, CHUNK_SIZE, TOP_K


def charger_pdf(chemin: str) -> str:
    reader = PdfReader(chemin)
    texte = ""
    for page in reader.pages:
        contenu = page.extract_text()
        if contenu:
            texte += contenu + "\n"
    return texte


def decouper_texte(texte: str) -> list[str]:
    chunks = []
    debut = 0
    while debut < len(texte):
        chunks.append(texte[debut : debut + CHUNK_SIZE])
        debut += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks


def creer_embeddings(chunks: list[str]):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks, show_progress_bar=False)
    return model, embeddings


def rechercher(
    question: str,
    chunks: list[str],
    embeddings,
    model,
) -> list[str]:
    q_emb = model.encode([question])
    scores = cosine_similarity(q_emb, embeddings)[0]
    indices = np.argsort(scores)[-TOP_K:][::-1]
    return [chunks[i] for i in indices]