from langchain_ollama import OllamaEmbeddings
import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")
collection_v1 = client.get_or_create_collection(name="digiplus_docs")       # nomic-embed-text
collection_v2 = client.get_or_create_collection(name="digiplus_docs_v2")    # embeddinggemma

embeddings_v1 = OllamaEmbeddings(model="nomic-embed-text")
embeddings_v2 = OllamaEmbeddings(model="embeddinggemma")

questions = [
    "Combien coûte le serveur par mois ?",
    "Quel modèle IA est utilisé pour les comptes rendus de réunion ?",
    "Qui valide les publications sur les réseaux sociaux ?",
]

for question in questions:
    print(f"\n{'='*70}")
    print(f"❓ {question}")
    print('='*70)

    # Recherche avec nomic-embed-text
    vec1 = embeddings_v1.embed_query(question)
    res1 = collection_v1.query(query_embeddings=[vec1], n_results=1)
    print(f"\n  [nomic-embed-text]  distance: {res1['distances'][0][0]:.4f}")
    print(f"  {res1['documents'][0][0][:150]}")

    # Recherche avec embeddinggemma
    vec2 = embeddings_v2.embed_query(question)
    res2 = collection_v2.query(query_embeddings=[vec2], n_results=1)
    print(f"\n  [embeddinggemma]     distance: {res2['distances'][0][0]:.4f}")
    print(f"  {res2['documents'][0][0][:150]}")