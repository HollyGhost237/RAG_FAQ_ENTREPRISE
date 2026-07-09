from pathlib import Path
import shutil
import uuid

from fastapi import HTTPException, UploadFile
from langchain_community.document_loaders import PyPDFLoader

from app.api.config import ALLOWED_EXTENSIONS, RAW_DATA_DIR
from app.api.rag.chroma_repository import ChromaRepository
from app.api.rag.embeddings import embeddings
from app.api.rag.splitter import splitter


class DocumentIndexingService:
    def index_pdf(self, fichier: UploadFile):
        repository = ChromaRepository()
        chemin = self.save_file(fichier)
        pages = self.load_document(chemin)
        chunks = self.split_document(pages)
        document_id = self.index_chunks(fichier.filename, chunks)

        return {
            "statut": "indexe",
            "document_id": document_id,
            "fichier": fichier.filename,
            "chunks": len(chunks),
            "total_base": repository.count(),
        }

    def save_file(self, fichier: UploadFile):
        filename = Path(fichier.filename).name
        extension = Path(filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Type de fichier non autorise.",
            )

        RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
        destination = RAW_DATA_DIR / filename

        with open(destination, "wb") as buffer:
            shutil.copyfileobj(fichier.file, buffer)

        return destination

    def load_document(self, chemin: Path):
        loader = PyPDFLoader(str(chemin))
        return loader.load()

    def split_document(self, pages):
        return splitter.split_documents(pages)

    def index_chunks(self, filename: str, chunks):
        document_id = str(uuid.uuid4())
        repository = ChromaRepository()

        for index, chunk in enumerate(chunks):
            vecteur = embeddings.embed_query(chunk.page_content)
            repository.add_chunks(
                ids=[f"{document_id}_{index}"],
                embeddings=[vecteur],
                documents=[chunk.page_content],
                metadatas=[
                    {
                        "document_id": document_id,
                        "source": filename,
                        "page": chunk.metadata.get("page", 0),
                        "chunk": index,
                    }
                ],
            )

        return document_id
