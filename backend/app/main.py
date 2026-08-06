from fastapi import FastAPI

app = FastAPI(
    title="ViroAssist API",
    description="AI-powered Clinical Decision Support System for Transparent Viral Disease Reasoning",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "project": "ViroAssist",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
