
from fastapi import FastAPI

app = FastAPI(
    title="Multi-Agent Research Assistant",
    description="AI Research Assistant Application",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Research Assistant!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "Research Assistant"
    }
