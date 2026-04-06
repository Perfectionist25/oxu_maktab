from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database import engine
from .models import Base
from .routers.auth import router as auth_router

app = FastAPI(title="Osiyo School Backend", version="1.0.0")

@app.on_event("startup")
async def startup_event():
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as exc:
        import logging
        logging.warning("Database initialization skipped: %s", exc)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origin_patterns,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Osiyo School Backend API"}