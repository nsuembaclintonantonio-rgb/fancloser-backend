from fastapi import FastAPI

from app.database import engine, Base
from app.models import user, usage
from app.routers import generate, auth
from app.routers import users

app = FastAPI()

# Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

# Incluir routers
app.include_router(auth.router)
app.include_router(generate.router)
app.include_router(users.router)