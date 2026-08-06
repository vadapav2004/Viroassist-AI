from fastapi import FastAPI

app = FastAPI(
    title="ViroAssist API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Welcome to ViroAssist"}

@app.get("/health")
def health():
    return {"status": "healthy"}
