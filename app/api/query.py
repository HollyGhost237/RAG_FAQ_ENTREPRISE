from langchain_ollama import OllamaEmbeddings
import chromadb


# ── 1. CONNEXION À LA BASE EXISTANTE ───────────────────────────
print("🔌 Connexion...")
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs")
print(f"   → {collection.count()} chunks disponibles dans la base")

# ── 2. INITIALISATION DE L'EMBEDDING (même modèle qu'à l'indexation) ──
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# ── 3. LA QUESTION DE L'UTILISATEUR ────────────────────────────
question = "Combien coûte le serveur par mois ?"
print(f"\n❓ Question posée : {question}")

# ── 4. VECTORISATION DE LA QUESTION ────────────────────────────
print("\n🔢 Vectorisation de la question...")
vecteur_question = embeddings.embed_query(question)
print(f"   → Vecteur de {len(vecteur_question)} dimensions généré")

# ── 5. RECHERCHE PAR SIMILARITÉ ────────────────────────────────
print("\n🔍 Recherche des chunks les plus proches...")
resultats = collection.query(
    query_embeddings=[vecteur_question],
    n_results=3   # on récupère les 3 chunks les plus pertinents (top-K)
)

# ── 6. AFFICHAGE DES RÉSULTATS ──────────────────────────────────
print(f"\n📋 {len(resultats['documents'][0])} chunks trouvés :\n")
for i, (doc, distance, meta) in enumerate(zip(
    resultats['documents'][0],
    resultats['distances'][0],
    resultats['metadatas'][0]
)):
    print(f"{'─'*60}")
    print(f"Résultat {i+1} — page {meta.get('page', '?')} — distance : {distance:.4f}")
    print(f"{'─'*60}")
    print(doc[:300])
    print()