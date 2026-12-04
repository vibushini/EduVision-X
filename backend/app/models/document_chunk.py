"""
Model: document_chunk

TODO: Define ORM schema for document chunk.
"""

from sqlalchemy import Column, DateTime, Integer, func

from database.base import Base


class DocumentChunk(Base):
    """TODO: Define columns and relationships for document chunk."""

    __tablename__ = "document_chunks"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
