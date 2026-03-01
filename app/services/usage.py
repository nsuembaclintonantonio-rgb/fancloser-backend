from datetime import date
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.usage import Usage

DAILY_LIMIT = 20


def can_use(db: Session, user: User) -> bool:

    # PREMIUM → ilimitado
    if user.plan == "premium":
        return True

    today = date.today()

    usage = (
        db.query(Usage)
        .filter(Usage.user_id == user.id, Usage.date == today)
        .first()
    )

    if not usage:
        return True

    return usage.count < DAILY_LIMIT


def register_use(db: Session, user: User):

    if user.plan == "premium":
        return

    today = date.today()

    usage = (
        db.query(Usage)
        .filter(Usage.user_id == user.id, Usage.date == today)
        .first()
    )

    if not usage:
        usage = Usage(user_id=user.id, date=today, count=1)
        db.add(usage)
    else:
        usage.count += 1

    db.commit()


def get_usage(db: Session, user: User):

    if user.plan == "premium":
        return {
            "plan": "premium",
            "used_today": None,
            "remaining_today": "unlimited",
            "daily_limit": None
        }

    today = date.today()

    usage = (
        db.query(Usage)
        .filter(Usage.user_id == user.id, Usage.date == today)
        .first()
    )

    used = usage.count if usage else 0

    return {
        "plan": "free",
        "used_today": used,
        "remaining_today": DAILY_LIMIT - used,
        "daily_limit": DAILY_LIMIT
    }
