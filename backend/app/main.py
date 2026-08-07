from fastapi import FastAPI

from app.api.routes.reasoning import router as reasoning_router
from app.api.routes.upload import router as upload_router
from app.core.logging import setup_logging
from app.core.settings import settings

logger = setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered Clinical Decision Support System for Transparent Viral Disease Reasoning",
)

# Register API routes
app.include_router(
    upload_router,
    prefix=settings.API_PREFIX,
)
app.include_router(reasoning_router)

@app.on_event("startup")
async def startup():
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")


@app.get("/")
async def root():
    return {
        "project": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
