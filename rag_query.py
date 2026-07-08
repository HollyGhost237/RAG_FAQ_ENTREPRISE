from langchain_ollama import OllamaEmbeddings, OllamaLLM
import chromadb

# ── 1. CONNEXION À LA COLLECTION OPTIMALE (v4) ─────────────────
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs_v4")
embeddings = OllamaEmbeddings(model="embeddinggemma")
llm = OllamaLLM(model="qwen3:1.7b")

print("✅ Système RAG DigiPlus prêt.")
print("   Collection : digiplus_docs_v4 (embeddinggemma + chunk 1000)")
print("   LLM        : qwen3:1.7b via Ollama")
print("   Tapez 'exit' pour quitter.\n")

while True:
    # ── 2. QUESTION DE L'UTILISATEUR ───────────────────────────
    question = input("❓ Votre question : ").strip()
    if question.lower() == "exit":
        print("Au revoir !")
        break
    if not question:
        continue

    # ── 3. VECTORISATION DE LA QUESTION ────────────────────────
    vecteur_question = embeddings.embed_query(question)

    # ── 4. RETRIEVAL — top 3 chunks les plus pertinents ────────
    resultats = collection.query(
        query_embeddings=[vecteur_question],
        n_results=3
    )

    # ── 5. CONSTRUCTION DU CONTEXTE ────────────────────────────
    # On assemble les chunks récupérés en un bloc de texte structuré
    contexte = ""
    sources = []
    for i, (doc, meta) in enumerate(zip(
        resultats['documents'][0],
        resultats['metadatas'][0]
    )):
        page = meta.get('page', '?')
        contexte += f"\n--- Document page {page} ---\n{doc}\n"
        sources.append(f"page {page}")

    # ── 6. PROMPT AUGMENTÉ ─────────────────────────────────────
    # C'est ici qu'on "ancre" qwen3:1.7b dans les documents
    prompt = f"""Tu es un assistant interne de DigiPlus Consulting.
Tu réponds aux questions des collaborateurs en te basant UNIQUEMENT
sur les extraits de documents fournis dans le contexte ci-dessous.

Règles strictes :
- Si la réponse est dans le contexte, réponds précisément et cite la page source.
- Si la réponse N'EST PAS dans le contexte, réponds exactement :
  "Je ne trouve pas cette information dans les documents disponibles."
- Ne complète jamais avec des connaissances extérieures aux documents.
- Réponds toujours en français.

CONTEXTE :
{contexte}

QUESTION : {question}

RÉPONSE :"""

    # ── 7. GÉNÉRATION PAR qwen3:1.7b ──────────────────────────────
    print("\n⏳ Recherche en cours...\n")
    reponse = llm.invoke(prompt)

    # ── 8. AFFICHAGE AVEC SOURCES ──────────────────────────────
    print(f"💬 Réponse :\n{reponse}")
    print(f"\n📎 Sources consultées : {', '.join(sources)}")
    print(f"\n{'─'*60}\n")