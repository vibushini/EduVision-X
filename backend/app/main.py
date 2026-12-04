


# 1. Standard Library Imports
import os
import re

# 2. Third-party Imports
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# 3. Database Imports
from backend.app.database.base import Base
from backend.app.database.engine import engine

# 4. Models
from backend.app.models.user import User
from backend.app.models.profile import Profile
from backend.app.models.candidate_model import Candidate
from backend.app.models.chat_session_model import ChatSession
from backend.app.models.chat_message_model import ChatMessage

# 5. Security Dependencies
from backend.app.dependencies.recruiter_dependency import require_recruiter

# 6. Routers
from backend.app.routers.auth import router as auth_router
from backend.app.routers.profile import router as profile_router
from backend.app.routers.document import router as document_router
from backend.app.routers.chatbot import router as chatbot_router
from backend.app.routers.candidate_status_router import router as candidate_status_router
from backend.app.routers.candidate_router import router as candidate_router
from backend.app.routers.candidate_ranking_router import router as candidate_ranking_router
from backend.app.routers.candidate_upload_router import router as candidate_upload_router
from backend.app.routers.resume_chatbot_router import router as resume_chatbot_router
from backend.app.routers.chat_history_router import router as chat_history_router
from backend.app.routers.rag_router import router as rag_router
from backend.app.routers.candidate_evaluation_router import router as candidate_evaluation_router
from backend.app.routers.hiring_decision_router import router as hiring_decision_router
from backend.app.routers.resume_assistant_router import router as resume_assistant_router
from backend.app.routers.hiring_assistant_router import router as hiring_assistant_router
from backend.app.routers import candidate_portal_router

# ==================================================
# Database Initialization
# ==================================================

Base.metadata.create_all(bind=engine)


# ==================================================
# FastAPI Application
# ==================================================

app = FastAPI(
    title="EduVision-X API",
    version="1.0.0",
    description="AI-Powered Recruitment Intelligence Platform"
)


# ==================================================
# Middleware
# ==================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8001",
        "http://127.0.0.1:8001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================================================
# Authentication and Profile Routers
# ==================================================

app.include_router(auth_router)
app.include_router(profile_router)


# ==================================================
# Recruiter Authorization
# ==================================================

recruiter_dependencies = [
    Depends(require_recruiter)
]


# ==================================================
# Protected Recruitment and AI Routers
# ==================================================

app.include_router(
    document_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    chatbot_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    chat_history_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    candidate_status_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    candidate_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    candidate_ranking_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    candidate_upload_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    resume_chatbot_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    resume_assistant_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    rag_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    candidate_evaluation_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    hiring_decision_router,
    dependencies=recruiter_dependencies
)

app.include_router(
    hiring_assistant_router,
    dependencies=recruiter_dependencies
)
app.include_router(candidate_portal_router.router)


# ==================================================
# Static Frontend
# ==================================================

_current_dir = os.path.dirname(
    os.path.abspath(__file__)
)

FRONTEND_DIST = os.path.normpath(
    os.path.join(
        _current_dir,
        "..",
        "..",
        "frontend",
        "dist"
    )
)

if not os.path.isdir(FRONTEND_DIST):

    FRONTEND_DIST = os.path.abspath(
        os.path.join("frontend", "dist")
    )

FRONTEND_DIST = os.path.realpath(FRONTEND_DIST)


if os.path.isdir(FRONTEND_DIST):

    app.mount(
        "/assets",
        StaticFiles(
            directory=os.path.join(
                FRONTEND_DIST,
                "assets"
            )
        ),
        name="assets"
    )

    @app.get("/")
    def serve_root():

        return FileResponse(
            os.path.join(
                FRONTEND_DIST,
                "index.html"
            )
        )


    @app.get("/{full_path:path}")
    def serve_frontend(full_path: str):

        # Allow specific React frontend routes
        if (
            full_path == "chatbot"
            or re.fullmatch(r"candidate/[1-9][0-9]*", full_path)
        ):
            return FileResponse(
                os.path.join(
                    FRONTEND_DIST,
                    "index.html"
                )
            )

        # Prevent unknown API paths from serving HTML
        api_prefixes = (
            "candidates",
            "candidate",
            "candidate-evaluation",
            "hiring-decision",
            "candidate-ranking",
            "candidate-upload",
            "document",
            "chatbot",
            "chat",
            "rag-chat",
            "resume-chatbot",
            "resume-assistant",
            "hiring-assistant",
            "users",
            "test",
            "me",
            "candidate-portal"
        )

        if any(
            full_path == prefix
            or full_path.startswith(prefix + "/")
            for prefix in api_prefixes
        ):

            raise HTTPException(
                status_code=404,
                detail="Not Found"
            )

        # Resolve the requested file path
        static_file = os.path.realpath(
            os.path.join(
                FRONTEND_DIST,
                full_path
            )
        )

        # Prevent access outside frontend/dist
        try:

            if os.path.commonpath(
                [FRONTEND_DIST, static_file]
            ) != FRONTEND_DIST:

                raise HTTPException(
                    status_code=404,
                    detail="Not Found"
                )

        except ValueError:

            raise HTTPException(
                status_code=404,
                detail="Not Found"
            )

        if os.path.isfile(static_file):

            return FileResponse(static_file)

        # React Router fallback
        return FileResponse(
            os.path.join(
                FRONTEND_DIST,
                "index.html"
            )
        )


else:

    @app.get("/")
    def home():

        return {
            "message": "Welcome to EduVision-X API. Frontend not found."
        }
