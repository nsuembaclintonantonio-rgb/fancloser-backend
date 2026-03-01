from pydantic import BaseModel
from typing import Optional


class GenerateRequest(BaseModel):
    user_id: str
    prompt: str
    mode: Optional[str] = "coqueta"


class GenerateResponse(BaseModel):
    input: str
    output: str
    provider: str
