
from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Text-to-SQL API",
    description="AI-powered Natural Language to SQL Query Generator",
    version="0.2.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Text-to-SQL API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(router, prefix="/api", tags=["SQL Generation"])

