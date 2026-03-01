from app.database import SessionLocal
from app.models.user import User

db = SessionLocal()

users = db.query(User).all()

for u in users:
    print(u.id, u.email, u.plan)
