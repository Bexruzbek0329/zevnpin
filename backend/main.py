from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.api.routes import router as api_router
from backend.core.config import settings
from backend.database.init_db import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Prepare database before the API starts serving requests."""
    init_db()
    yield


app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

frontend_path = Path(settings.frontend_dir)
app.mount("/webapp", StaticFiles(directory=frontend_path, html=True), name="webapp")


@app.get("/")
def root() -> dict[str, str]:
    """Convenient landing endpoint for quick checks."""
    return {
        "message": "Telegram Donate Mini App backend ishlayapti",
        "mini_app_url": "/webapp/",
        "docs_url": "/docs",
    }
