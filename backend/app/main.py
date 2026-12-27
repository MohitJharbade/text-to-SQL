
from fastapi import FastAPI

app = FastAPI(
    title="Text-to-SQL API",
    description="AI-powered Natural Language to SQL Query Generator",
    version="0.1.0"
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
