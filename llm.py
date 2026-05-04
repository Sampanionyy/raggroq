"""
llm.py — Construction du prompt et appel Groq
"""

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL


client = Groq(api_key=GROQ_API_KEY)


def construire_prompt(
    question: str,
    contexte: list[str],
    history: list[tuple[str, str]],
) -> str:
    contexte_str = "\n\n---\n\n".join(contexte)
    history_str = (
        "\n".join(f"{role} : {msg}" for role, msg in history)
        if history
        else "Aucun historique."
    )

    return f"""Tu es un assistant expert en TypeScript. Tu t'appuies exclusivement sur le contexte fourni.

Historique :
{history_str}

Contexte du document :
{contexte_str}

Question : {question}

Règles :
- Réponds uniquement avec ce qui est dans le contexte
- Si tu n'as pas l'info → "Je ne suis pas en capacité de répondre à cette question avec les informations dont je dispose."
- Si on te demande qui tu es → "Je suis un assistant expert en TypeScript."
- Pour les exemples de code, utilise des blocs ```typescript
- Sois concis et précis

Réponse :"""


def appeler_groq(prompt: str) -> str:
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return response.choices[0].message.content