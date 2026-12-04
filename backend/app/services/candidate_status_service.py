
import logging

from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError

from backend.app.database.database import SessionLocal

from backend.app.models.candidate_model import Candidate


logger = logging.getLogger(__name__)


ALLOWED_STATUSES = {
    "Pending",
    "Shortlisted",
    "Interview Scheduled",
    "Hired",
    "Rejected",
}


def get_candidate_status(candidate_id: int):

    with SessionLocal() as db:

        candidate = db.get(Candidate, candidate_id)

        if candidate is None:

            raise HTTPException(
                status_code=404,
                detail="Candidate not found",
            )

        return {
            "candidate_id": candidate.id,
            "candidate_name": candidate.name,
            "status": candidate.status,
        }


def update_candidate_status(
    candidate_id: int,
    status: str,
):

    if status not in ALLOWED_STATUSES:

        raise HTTPException(
            status_code=400,
            detail="Invalid candidate status",
        )

    with SessionLocal() as db:

        try:

            candidate = db.get(Candidate, candidate_id)

            if candidate is None:

                raise HTTPException(
                    status_code=404,
                    detail="Candidate not found",
                )

            candidate.status = status

            db.commit()

            db.refresh(candidate)

            return {
                "message": "Candidate status updated successfully",
                "candidate_id": candidate.id,
                "candidate_name": candidate.name,
                "status": candidate.status,
            }

        except SQLAlchemyError:

            db.rollback()

            logger.exception(
                "Status update failed for candidate ID=%s",
                candidate_id,
            )

            raise HTTPException(
                status_code=500,
                detail="Unable to update candidate status",
            )
