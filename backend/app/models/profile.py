from sqlalchemy import Column, Integer, String, ForeignKey

from backend.app.database.base import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    name = Column(String, nullable=False)

    department = Column(String, nullable=False)

    year = Column(Integer, nullable=False)

    college = Column(String, nullable=False)