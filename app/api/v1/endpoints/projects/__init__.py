from fastapi import APIRouter
from .creation import router as creation_router
from .retrieval import router as retrieval_router
from .status import router as status_router
from .characters import router as characters_router

router = APIRouter()

# Merge all sub-routers
router.include_router(creation_router)
router.include_router(retrieval_router)
router.include_router(status_router)
router.include_router(characters_router)
