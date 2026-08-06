from fastapi import FastAPI

from app.core.logging import setup_logging
from app.core.settings import settings

logger = setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered Clinical Decision Support System",
)


@app.on_event("startup")
async def startup():
    logger.info("Starting ViroAssist...")


@app.get("/")
async def root():
    return {
        "project": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
