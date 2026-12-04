"""
Model: quiz

TODO: Define ORM schema for quiz.
"""

from sqlalchemy import Column, DateTime, Integer, func

from database.base import Base


class Quiz(Base):
    """TODO: Define columns and relationships for quiz."""

    __tablename__ = "quizs"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
