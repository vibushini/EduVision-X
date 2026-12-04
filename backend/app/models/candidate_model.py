from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from backend.app.database.base import Base

class Candidate(Base):

    __tablename__ = "candidates"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String
    )

    resume_score = Column(
        Integer
    )

    ats_score = Column(
        Integer
    )

    skills = Column(
        String
    )

    status = Column(
        String,
        default="Pending"
    )