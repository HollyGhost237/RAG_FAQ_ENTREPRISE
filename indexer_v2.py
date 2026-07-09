from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
import chromadb

# ── 1. CHARGEMENT (identique à avant) ──────────────────────────
print("📄 Chargement du document...")
loader = PyPDFLoader("data/raw/DigiPlus_consulting_automatisation.pdf")
pages = loader.load()
print(f"   → {len(pages)} pages chargées")

# ── 2. CHUNKING (identique à avant, pour comparer sur des bases égales) ──
print("\n✂️  Découpage en chunks...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    separators=["\n\n", "\n", ".", " "]
)
chunks = splitter.split_documents(pages)
print(f"   → {len(chunks)} chunks créés")

# ── 3. EMBEDDINGS — CHANGEMENT ICI ─────────────────────────────
print("\n🔢 Initialisation du modèle d'embedding embeddinggemma...")
embeddings = OllamaEmbeddings(model="embeddinggemma")

vecteur_test = embeddings.embed_query(chunks[0].page_content)
print(f"   → Vecteur généré : {len(vecteur_test)} dimensions")

# ── 4. STOCKAGE DANS UNE NOUVELLE COLLECTION ───────────────────
print("\n💾 Stockage dans ChromaDB (collection séparée)...")
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs_v2")

for i, chunk in enumerate(chunks):
    vecteur = embeddings.embed_query(chunk.page_content)
    collection.add(
        ids=[f"chunk_{i}"],
        embeddings=[vecteur],
        documents=[chunk.page_content],
        metadatas=[{"source": chunk.metadata.get("source", ""), 
                    "page": chunk.metadata.get("page", 0)}]
    )
    if (i + 1) % 10 == 0:
        print(f"   → {i+1}/{len(chunks)} chunks indexés...")

print(f"\n✅ Indexation terminée ! {collection.count()} chunks dans 'digiplus_docs_v2'")