"""
Model: learning_progress

TODO: Define ORM schema for learning progress.
"""

from sqlalchemy import Column, DateTime, Integer, func

from database.base import Base


class LearningProgress(Base):
    """TODO: Define columns and relationships for learning progress."""

    __tablename__ = "learning_progresss"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
