from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ChatInput(BaseModel):
    username: str
    message: str

@router.post("/chat")
def chat(input: ChatInput):
    return {
        "reply": f"Recibido: {input.message}"
    }
