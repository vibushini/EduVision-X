"""
Model: chat_history

TODO: Define ORM schema for chat history.
"""

from sqlalchemy import Column, DateTime, Integer, func

from database.base import Base


class ChatHistory(Base):
    """TODO: Define columns and relationships for chat history."""

    __tablename__ = "chat_historys"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
