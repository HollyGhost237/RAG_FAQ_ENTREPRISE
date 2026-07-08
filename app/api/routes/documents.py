from fastapi import APIRouter, Depends, File, UploadFile

from app.api.auth.dependencies import get_current_user, require_roles
from app.api.config import RAW_DATA_DIR
from app.api.models.user import User
from app.api.rag.chroma_repository import ChromaRepository
from app.api.services.DocumentIndexingService import DocumentIndexingService


router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"],
)

indexing_service = DocumentIndexingService()


@router.get("")
def list_documents(
    current_user: User = Depends(get_current_user),
):
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    documents = [
        {
            "filename": path.name,
            "size": path.stat().st_size,
            "updated_at": path.stat().st_mtime,
        }
        for path in RAW_DATA_DIR.glob("*.pdf")
    ]

    return {
        "documents": sorted(
            documents,
            key=lambda document: document["updated_at"],
            reverse=True,
        )
    }


@router.get("/stats")
def document_stats(
    current_user: User = Depends(get_current_user),
):
    repository = ChromaRepository()
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    return {
        "documents": len(list(RAW_DATA_DIR.glob("*.pdf"))),
        "chunks": repository.count(),
    }

@router.post("/index")
def index_document(
    file: UploadFile = File(...),
    current_user: User = Depends(require_roles("admin")),
):
    return indexing_service.index_pdf(file)
