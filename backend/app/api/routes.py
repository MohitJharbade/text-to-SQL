
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class SQLRequest(BaseModel):
    question: str


@router.post("/generate-sql")
def generate_sql(request: SQLRequest):
    return {
        "success": True,
        "question": request.question,
        "generated_sql": None,
        "message": "SQL generation engine is not implemented yet."
    }

