from fastapi import FastAPI

from app.api.routes import health, users
from app.db.database import Base, engine

# Import models so SQLAlchemy registers them
from app.models.user import User

app = FastAPI(
    title="AI Knowledge Hub",
    description="Backend API for AI and RAG learning project",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(health.router)
app.include_router(users.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to AI Knowledge Hub"
    }