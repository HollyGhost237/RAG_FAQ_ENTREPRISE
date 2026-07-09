import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs")

print(f"Nombre total de chunks : {collection.count()}\n")

# ── 1. Chercher le texte "14 €" littéralement dans tous les chunks ──
print("🔎 Recherche du texte '14 €' dans tous les chunks stockés...")
tous = collection.get()  # récupère tout, sans recherche vectorielle
trouve = False
for i, doc in enumerate(tous['documents']):
    if "14 €" in doc or "9 180" in doc:
        print(f"\n✅ Trouvé dans {tous['ids'][i]} (page {tous['metadatas'][i].get('page')}) :")
        print(f"   {doc[:200]}")
        trouve = True

if not trouve:
    print("❌ Le texte '14 €' n'apparaît dans AUCUN chunk de la base.")

# ── 2. Afficher quelques chunks au hasard pour voir leur qualité ──
print(f"\n{'='*60}")
print("📄 Aperçu de 3 chunks pris au hasard (pour évaluer la qualité d'extraction) :")
print('='*60)
for i in [0, 30, 60]:
    if i < len(tous['documents']):
        print(f"\n--- chunk_{i} (page {tous['metadatas'][i].get('page')}) ---")
        print(repr(tous['documents'][i][:200]))