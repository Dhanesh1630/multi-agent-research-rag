from fastapi import FastAPI

from backend.api.documents import router as documents_router
from backend.api.research import router as research_router
from backend.api.evaluation import router as evaluation_router

app = FastAPI(
    title="Multi-Agent Research Assistant",
    description="AI Research Assistant Application",
    version="1.0.0"
)

# Connect API routers
app.include_router(documents_router)
app.include_router(research_router)
app.include_router(evaluation_router)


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