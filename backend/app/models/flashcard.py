"""
Model: flashcard

TODO: Define ORM schema for flashcard.
"""

from sqlalchemy import Column, DateTime, Integer, func

from database.base import Base


class Flashcard(Base):
    """TODO: Define columns and relationships for flashcard."""

    __tablename__ = "flashcards"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
