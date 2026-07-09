from langchain_ollama import OllamaEmbeddings

from app.api.config import EMBEDDING_MODEL, OLLAMA_HOST

embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL,
    base_url=OLLAMA_HOST,
)