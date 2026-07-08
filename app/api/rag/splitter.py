from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.api.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    SEPARATORS
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=SEPARATORS
)