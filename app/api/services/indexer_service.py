from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
import chromadb

# ── 1. CHARGEMENT ──────────────────────────────────────────────
print("📄 Chargement du document...")
loader = PyPDFLoader("data/raw/DigiPlus_consulting_automatisation.pdf")
pages = loader.load()
print(f"   → {len(pages)} pages chargées")

# ── 2. CHUNKING ────────────────────────────────────────────────
print("\n✂️  Découpage en chunks...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,       # taille max d'un chunk en caractères
    chunk_overlap=150,     # chevauchement entre chunks consécutifs
    separators=["\n\n", "\n", ".", " "]  # ordre de priorité des coupures
)
chunks = splitter.split_documents(pages)
print(f"   → {len(chunks)} chunks créés")
print(f"   → Exemple chunk n°1 :\n{'─'*40}")
print(chunks[0].page_content[:300])
print('─'*40)

# ── 3. EMBEDDINGS ──────────────────────────────────────────────
print("\n🔢 Initialisation du modèle d'embedding...")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Test sur un seul chunk pour vérifier
vecteur_test = embeddings.embed_query(chunks[0].page_content)
print(f"   → Vecteur généré : {len(vecteur_test)} dimensions")

# ── 4. STOCKAGE DANS CHROMADB ──────────────────────────────────
print("\n💾 Stockage dans ChromaDB...")
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs")

# Indexation chunk par chunk avec barre de progression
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

print(f"\n✅ Indexation terminée ! {collection.count()} chunks stockés dans ChromaDB")

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
import chromadb

# ── 1. CHARGEMENT ──────────────────────────────────────────────
print("📄 Chargement du document...")
loader = PyPDFLoader("data/raw/DigiPlus_consulting_automatisation.pdf")
pages = loader.load()
print(f"   → {len(pages)} pages chargées")

# ── 2. CHUNKING ────────────────────────────────────────────────
print("\n✂️  Découpage en chunks...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,       # taille max d'un chunk en caractères
    chunk_overlap=50,     # chevauchement entre chunks consécutifs
    separators=["\n\n", "\n", ".", " "]  # ordre de priorité des coupures
)
chunks = splitter.split_documents(pages)
print(f"   → {len(chunks)} chunks créés")
print(f"   → Exemple chunk n°1 :\n{'─'*40}")
print(chunks[0].page_content[:300])
print('─'*40)

# ── 3. EMBEDDINGS ──────────────────────────────────────────────
print("\n🔢 Initialisation du modèle d'embedding...")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Test sur un seul chunk pour vérifier
vecteur_test = embeddings.embed_query(chunks[0].page_content)
print(f"   → Vecteur généré : {len(vecteur_test)} dimensions")

# ── 4. STOCKAGE DANS CHROMADB ──────────────────────────────────
print("\n💾 Stockage dans ChromaDB...")
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="digiplus_docs")

# Indexation chunk par chunk avec barre de progression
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

print(f"\n✅ Indexation terminée ! {collection.count()} chunks stockés dans ChromaDB")