from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.services.usage import get_usage
from app.routers.generate import get_current_user

router = APIRouter(tags=["users"])


@router.get("/me")
def get_me(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "plan": current_user.plan,
        "usage": get_usage(db, current_user)
    }


@router.post("/admin/set-premium/{user_id}")
def set_premium(user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        return {"error": "User not found"}

    user.plan = "premium"
    db.commit()

    return {"message": f"User {user_id} is now premium"}
