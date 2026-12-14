from core.config import get_settings
from fastapi import FastAPI
from router import router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    debug=settings.debug,
)

app.include_router(router)
