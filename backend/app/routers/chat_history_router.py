from fastapi import APIRouter

from backend.app.services.chat_history_service import (
    create_session,
    save_message,
    get_history,
    get_sessions,
)

router = APIRouter(
    prefix="/chat",
    tags=["Chat History"],
)


@router.post("/session")
def new_chat_session(
    candidate_id: int,
    chat_type: str,
    title: str = "New Chat",
):
    return create_session(
        candidate_id,
        chat_type,
        title,
    )


@router.post("/message")
def add_message(
    session_id: int,
    role: str,
    message: str,
):
    return save_message(
        session_id,
        role,
        message,
    )


@router.get("/history/{session_id}")
def chat_history(session_id: int):
    return get_history(session_id)


@router.get("/sessions/{candidate_id}")
def chat_sessions(candidate_id: int):
    return get_sessions(candidate_id)