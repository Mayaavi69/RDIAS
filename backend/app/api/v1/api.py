from fastapi import APIRouter

api_router = APIRouter()

from app.api.v1.endpoints import auth, agents, documents
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
