from fastapi import FastAPI
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth.dependencies import get_current_user
from app.api.models.user import User
from app.api.routes.auth import router as auth_router
from app.api.routes.documents import router as documents_router
from app.api.routes.users import router as users_router
from app.api.schemas.query import QueryRequest
from app.api.services.retrieval_service import RetrievalService


app = FastAPI(title="DigiPlus RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

retrieval_service = RetrievalService()

app.include_router(auth_router)
app.include_router(documents_router)
app.include_router(users_router)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/query")
def poser_question(
    body: QueryRequest,
    current_user: User = Depends(get_current_user),
):
    return retrieval_service.ask(body.question, current_user=current_user)
