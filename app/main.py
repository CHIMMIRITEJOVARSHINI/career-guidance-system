"""
FastAPI application entry point for the AI Career Guidance System.
Serves REST APIs and the responsive frontend web application.
"""

import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.database import engine, Base, SessionLocal
from app.seed_data import seed_database
from app.routers import auth_routes, assessment_routes, recommendation_routes, admin_routes

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initializes database schema and populates seed data on application startup."""
    # Create all database tables
    Base.metadata.create_all(bind=engine)

    # Populate seed data (questions, demo accounts, baseline history)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()

    yield


# FastAPI Application instance
app = FastAPI(
    title="AI Career Guidance System",
    description="Intelligent career recommendation platform with multi-factor scoring, roadmap generator, and student-admin portals.",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Routers
app.include_router(auth_routes.router)
app.include_router(assessment_routes.router)
app.include_router(recommendation_routes.router)
app.include_router(admin_routes.router)

# Mount Static Files
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/api/health", tags=["Health"])
def health_check():
    """Health check endpoint to verify backend service status."""
    return {"status": "online", "system": "AI Career Guidance System", "version": "1.0.0"}


@app.get("/", include_in_schema=False)
def serve_index():
    """Serves the primary Single Page Application interface."""
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {"message": "AI Career Guidance System API is running. UI index file not found."}
