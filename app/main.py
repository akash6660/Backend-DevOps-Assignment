from fastapi import FastAPI

from app.db.database import engine, Base
from app.db import models
from app.api.jobs import router as jobs_router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Transaction Processing Pipeline",
    version="1.0.0"
)

app.include_router(
    jobs_router,
    prefix="/jobs",
    tags=["Jobs"]
)


@app.get("/")
def home():
    return {
        "message": "Backend Running"
    }