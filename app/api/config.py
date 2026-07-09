from pathlib import Path
import os

# Racine du projet
BASE_DIR = Path(__file__).resolve().parents[2]

# Dossiers
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CHROMA_PATH = DATA_DIR / "chroma_db"

# Chroma
COLLECTION_NAME = "digiplus_docs_v4"

# Ollama — hôte configurable via l'env (utile en Docker)
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
LLM_MODEL = "qwen2.5:0.5b"
EMBEDDING_MODEL = "embeddinggemma"

# Chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
SEPARATORS = ["\n\n", "\n", ".", " "]

TOP_K = 3
ALLOWED_EXTENSIONS = [".pdf"]

# JWT — SEC-01 : clé secrète lue depuis l'environnement, jamais hardcodée
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise ValueError(
        "SECRET_KEY n'est pas défini dans l'environnement. "
        "Ajoutez SECRET_KEY=<valeur_aléatoire> dans votre fichier .env"
    )
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60