from langchain_ollama import OllamaEmbeddings
import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")

# Les 4 collections
configs = [
    {"nom": "v1 — nomic  + chunk 500",  "collection": "digiplus_docs",    "modele": "nomic-embed-text"},
    {"nom": "v2 — gemma  + chunk 500",  "collection": "digiplus_docs_v2", "modele": "embeddinggemma"},
    {"nom": "v3 — nomic  + chunk 1000", "collection": "digiplus_docs_v3", "modele": "nomic-embed-text"},
    {"nom": "v4 — gemma  + chunk 1000", "collection": "digiplus_docs_v4", "modele": "embeddinggemma"},
]

questions = [
    {
        "texte": "Combien coûte le serveur par mois ?",
        "mot_cle": "14 €"   # ce mot doit apparaître dans le bon chunk
    },
    {
        "texte": "Quel modèle IA est utilisé pour les comptes rendus de réunion ?",
        "mot_cle": "qwen3"
    },
    {
        "texte": "Qui valide les publications sur les réseaux sociaux ?",
        "mot_cle": "validation"
    },
]

# Cache des embeddings pour ne pas recalculer deux fois le même modèle
cache_emb = {}

print("="*70)
print("COMPARAISON FINALE — 4 configurations × 3 questions")
print("Indicateur : RANG du bon chunk dans le top 5 (1 = parfait, ✗ = absent)")
print("="*70)

for question in questions:
    print(f"\n❓ {question['texte']}")
    print(f"   (mot-clé attendu dans le bon chunk : '{question['mot_cle']}')")
    print(f"   {'─'*60}")

    for config in configs:
        # Récupérer ou créer l'embedding model
        modele = config["modele"]
        if modele not in cache_emb:
            cache_emb[modele] = OllamaEmbeddings(model=modele)
        emb = cache_emb[modele]

        collection = client.get_or_create_collection(name=config["collection"])
        vecteur = emb.embed_query(question["texte"])
        resultats = collection.query(query_embeddings=[vecteur], n_results=5)

        # Chercher le rang du bon chunk
        rang = "✗ absent"
        meilleure_distance = resultats['distances'][0][0]
        for i, doc in enumerate(resultats['documents'][0]):
            if question["mot_cle"].lower() in doc.lower():
                rang = f"#{i+1}"
                break

        print(f"   [{config['nom']}]  rang: {rang}  — meilleure distance: {meilleure_distance:.4f}")

print(f"\n{'='*70}")
print("CONCLUSION")
print("="*70)
print("La meilleure configuration est celle qui obtient le rang #1")
print("sur le plus grand nombre de questions.")