
from fastapi import FastAPI

app = FastAPI(
    title="RAG Document Intelligence",
    description="AI-powered document question-answering system",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "RAG Document Intelligence API is running!",
        "status": "healthy"
    }


@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "project": "RAG Document Intelligence"
    }

from backend.app.api.documents import router as documents_router

app.include_router(
    documents_router,
    prefix="/documents",
    tags=["Documents"]
)