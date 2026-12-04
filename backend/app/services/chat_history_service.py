from backend.app.database.database import SessionLocal
from backend.app.models.chat_session_model import ChatSession
from backend.app.models.chat_message_model import ChatMessage


def create_session(candidate_id: int, chat_type: str, title: str = "New Chat"):

    db = SessionLocal()

    session = ChatSession(
        candidate_id=candidate_id,
        chat_type=chat_type,
        title=title,
    )

    db.add(session)
    db.commit()
    db.refresh(session)
    db.close()

    return session


def save_message(session_id: int, role: str, message: str):

    db = SessionLocal()

    chat = ChatMessage(
        session_id=session_id,
        role=role,
        message=message,
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)
    db.close()

    return chat


def get_history(session_id: int):

    db = SessionLocal()

    messages = (
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.id.asc())
        .all()
    )

    db.close()

    return messages


def get_sessions(candidate_id: int):

    db = SessionLocal()

    sessions = (
        db.query(ChatSession)
        .filter(ChatSession.candidate_id == candidate_id)
        .order_by(ChatSession.updated_at.desc())
        .all()
    )

    db.close()

    return sessions