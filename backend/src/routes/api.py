from fastapi import APIRouter

from src.routes.healthy import router as healthy_router
from src.routes.auth import router as auth_router

router = APIRouter(prefix="/api/v1")
router.include_router(healthy_router)
router.include_router(auth_router) 

