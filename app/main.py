from fastapi import FastAPI
import logging

from app.api.routes import health, users, llm
from app.db.database import Base, engine
from fastapi.responses import FileResponse
from app.api.routes.images import router as images_router

# Import models so SQLAlchemy registers them
from app.models.user import User

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="AI Knowledge Hub",
    description="Gemini AI Assistant with Google Search",
    version="2.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(health.router)
app.include_router(users.router)
app.include_router(llm.router)
app.include_router(images_router)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse("app/static/chat.html")


@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy",
        "application": "AI Knowledge Hub"
    }