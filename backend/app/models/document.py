"""
Model: document

TODO: Define ORM schema for document.
"""

from sqlalchemy import Column, DateTime, Integer, func

from database.base import Base


class Document(Base):
    """TODO: Define columns and relationships for document."""

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
