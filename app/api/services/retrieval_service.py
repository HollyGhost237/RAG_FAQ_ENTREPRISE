from fastapi import HTTPException

from app.api.config import TOP_K
from app.api.models.user import User
from app.api.rag.chroma_repository import ChromaRepository
from app.api.rag.embeddings import embeddings
from app.api.rag.llm import llm
from app.api.services.document_access import get_allowed_levels_for_role


class RetrievalService:
    def ask(self, question: str, current_user: User | None = None):
        question = question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="La question est vide.",
            )

        vecteur = embeddings.embed_query(question)
        repository = ChromaRepository()
        resultats = repository.search(vecteur, TOP_K)

        allowed_levels = get_allowed_levels_for_role(current_user.role.name if current_user else None)

        documents = resultats.get("documents", [[]])[0]
        metadatas = resultats.get("metadatas", [[]])[0]

        if not documents:
            return {
                "reponse": "Je ne trouve pas cette information dans les documents disponibles.",
                "sources": [],
                "statut": "ok",
            }

        contexte = ""
        sources = []

        for doc, meta in zip(documents, metadatas):
            access_level = meta.get("access_level", "all")
            if access_level not in allowed_levels:
                continue

            source = meta.get("source", "document")
            page = meta.get("page", "?")

            contexte += f"\n--- {source} page {page} ---\n{doc}\n"
            sources.append({"source": source, "page": page, "access_level": access_level})

        prompt = f"""
Tu es un assistant interne de DigiPlus Consulting.
Tu reponds aux questions des collaborateurs en te basant UNIQUEMENT
sur les extraits de documents fournis dans le contexte ci-dessous.

Regles strictes :
- Si la reponse est dans le contexte, reponds precisement et cite la page source.
- Si la reponse N'EST PAS dans le contexte, reponds exactement :
  "Je ne trouve pas cette information dans les documents disponibles."
- Ne complete jamais avec des connaissances exterieures aux documents.
- Reponds toujours en francais.

CONTEXTE :
{contexte}

QUESTION :
{question}

REPONSE :
"""

        reponse = llm.invoke(prompt)

        return {
            "reponse": reponse,
            "sources": sources,
            "statut": "ok",
        }
