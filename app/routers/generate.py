from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.schemas import GenerateRequest
from app.services.generator import generate_text
from app.services.usage import can_use, register_use, get_usage
from app.database import get_db
from app.models.user import User
from app.services.auth import decode_access_token

router = APIRouter()

# 🔐 Esto define que usamos Bearer Token
security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    payload = decode_access_token(token)

    user = db.query(User).filter(User.id == payload["user_id"]).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


@router.post("/generate")
def generate(
    req: GenerateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not can_use(db, current_user):
        raise HTTPException(
            status_code=429,
            detail="Has alcanzado el límite diario. Hazte premium."
        )

    result = generate_text(
        user_id=str(current_user.id),
        prompt=req.prompt,
        mode=req.mode
    )

    register_use(db, current_user)

    result["usage"] = get_usage(db, current_user)

    return result
