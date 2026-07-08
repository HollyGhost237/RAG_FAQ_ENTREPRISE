from langchain_ollama import OllamaEmbeddings
import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Plusieurs formulations à tester, de la plus éloignée à la plus proche du texte source
questions = [
    "Combien coûte le serveur par mois ?",          # vocabulaire éloigné
    "Quel est le prix du VPS ?",                     # vocabulaire intermédiaire
    "Prix mensuel de référence du VPS Contabo",      # vocabulaire quasi identique au document
]

for question in questions:
    print(f"\n{'='*70}")
    print(f"❓ Question : {question}")
    print('='*70)

    vecteur_question = embeddings.embed_query(question)
    resultats = collection.query(
        query_embeddings=[vecteur_question],
        n_results=2
    )

    for i, (doc, distance, meta) in enumerate(zip(
        resultats['documents'][0],
        resultats['distances'][0],
        resultats['metadatas'][0]
    )):
        print(f"\n  Résultat {i+1} — page {meta.get('page')} — distance : {distance:.4f}")
        print(f"  {doc[:150]}")