from backend.app.database.database import (
    Base,
    engine
)

from backend.app.models.candidate_model import (
    Candidate
)

Base.metadata.create_all(
    bind=engine
)

print("Database Created")