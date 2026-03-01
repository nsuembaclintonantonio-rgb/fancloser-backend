from app.database import SessionLocal
from app.models.user import User

db = SessionLocal()

user = User(
    email="test@test.com",
    password="1234",
    plan="free"
)

db.add(user)
db.commit()
db.refresh(user)

print("User creado con ID:", user.id)
