from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.db import Base, engine
import database.models

# Routers
from api.register import router as register_router
from api.dashboard import router as dashboard_router
from api.mission import router as mission_router
from api.evaluate import router as evaluate_router
from api.history import router as history_router
from api.achievements import router as achievements_router
from api.leaderboard import router as leaderboard_router
from api.profile import router as profile_router
from api.recommendation import router as recommendation_router
from api.camera import router as camera_router
app = FastAPI(
    title="CareerQuest API",
    version="1.0.0",
    description="AI-Powered Career Exploration Toy"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Register
app.include_router(
    register_router,
    tags=["Register"]
)

# Dashboard
app.include_router(
    dashboard_router,
    prefix="/dashboard",
    tags=["Dashboard"]
)

# Mission
app.include_router(
    mission_router,
    tags=["Mission"]
)

# Evaluate
app.include_router(
    evaluate_router,
    tags=["Evaluate"]
)
app.include_router(
    history_router,
    tags=["History"]
)
app.include_router(
    achievements_router,
    tags=["Achievements"]
)
app.include_router(
    leaderboard_router,
    tags=["Leaderboard"]
)

# Profile
app.include_router(
    profile_router,
    tags=["Profile"]
)

# Recommendation
app.include_router(
    recommendation_router,
    tags=["Recommendation"]
)
app.include_router(
    camera_router,
    tags=["Camera"]
)

@app.get("/")
def home():
    return {
        "message": "CareerQuest Backend Running 🚀",
        "version": "1.0.0",
        "docs": "/docs"
    }