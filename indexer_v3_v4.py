from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
import chromadb

# ── Chargement et chunking (partagés par v3 et v4) ─────────────
print("📄 Chargement du document...")
loader = PyPDFLoader("data/raw/DigiPlus_consulting_automatisation.pdf")
pages = loader.load()

print("\n✂️  Découpage chunk_size=1000, overlap=150...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    separators=["\n\n", "\n", ".", " "]
)
chunks = splitter.split_documents(pages)
print(f"   → {len(chunks)} chunks (contre 106 avec chunk_size=500)")

client = chromadb.PersistentClient(path="data/chroma_db")

# ── V3 : nomic-embed-text + chunk=1000 ─────────────────────────
print("\n── V3 : nomic-embed-text ──")
emb_nomic = OllamaEmbeddings(model="nomic-embed-text")
col_v3 = client.get_or_create_collection(name="digiplus_docs_v3")
for i, chunk in enumerate(chunks):
    col_v3.add(
        ids=[f"chunk_{i}"],
        embeddings=[emb_nomic.embed_query(chunk.page_content)],
        documents=[chunk.page_content],
        metadatas=[{"page": chunk.metadata.get("page", 0)}]
    )
    if (i + 1) % 10 == 0:
        print(f"   → {i+1}/{len(chunks)} indexés...")
print(f"✅ V3 terminée : {col_v3.count()} chunks")

# ── V4 : embeddinggemma + chunk=1000 ───────────────────────────
print("\n── V4 : embeddinggemma ──")
emb_gemma = OllamaEmbeddings(model="embeddinggemma")
col_v4 = client.get_or_create_collection(name="digiplus_docs_v4")
for i, chunk in enumerate(chunks):
    col_v4.add(
        ids=[f"chunk_{i}"],
        embeddings=[emb_gemma.embed_query(chunk.page_content)],
        documents=[chunk.page_content],
        metadatas=[{"page": chunk.metadata.get("page", 0)}]
    )
    if (i + 1) % 10 == 0:
        print(f"   → {i+1}/{len(chunks)} indexés...")
print(f"✅ V4 terminée : {col_v4.count()} chunks")