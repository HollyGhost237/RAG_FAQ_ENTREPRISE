from pathlib import Path

# Racine du projet
BASE_DIR = Path(__file__).resolve().parents[2]

# Dossiers
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CHROMA_PATH = DATA_DIR / "chroma_db"

# Chroma
COLLECTION_NAME = "digiplus_docs_v4"

# Ollama
LLM_MODEL = "qwen2.5:0.5b"
EMBEDDING_MODEL = "embeddinggemma"

# Chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
SEPARATORS = ["\n\n", "\n", ".", " "]

TOP_K = 3
ALLOWED_EXTENSIONS = [".pdf"]

# JWT
SECRET_KEY = "long_random_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60