import os
import glob
from backend.app.database.database import (
    SessionLocal
)

from backend.app.models.candidate_model import (
    Candidate
)


def add_candidate(candidate_data):

    db = SessionLocal()

    # Check if candidate already exists
    existing = (
        db.query(Candidate)
        .filter(Candidate.name == candidate_data["name"])
        .first()
    )

    if existing:
        existing.resume_score = candidate_data["resume_score"]
        existing.ats_score = candidate_data["ats_score"]
        existing.skills = ",".join(candidate_data.get("skills", []))
        existing.status = candidate_data["status"]

        db.commit()
        db.refresh(existing)
        db.close()

        return existing

    # Create new candidate
    candidate = Candidate(
        name=candidate_data["name"],
        resume_score=candidate_data["resume_score"],
        ats_score=candidate_data["ats_score"],
        skills=",".join(candidate_data.get("skills", [])),
        status=candidate_data["status"],
    )

    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    db.close()

    return candidate
def get_all_candidates():

    db = SessionLocal()

    candidates = db.query(
        Candidate
    ).all()

    db.close()

    return candidates

def get_candidate(candidate_id):

    db = SessionLocal()

    candidate = db.query(
        Candidate
    ).filter(
        Candidate.id == candidate_id
    ).first()

    db.close()

    return candidate


def delete_candidate(candidate_id):

    db = SessionLocal()

    candidate = (
        db.query(Candidate)
        .filter(Candidate.id == candidate_id)
        .first()
    )

    if not candidate:
        db.close()
        return {"message": "Candidate Not Found"}

    candidate_name = candidate.name.lower()

    # Delete evaluation JSON
    eval_file = f"uploads/evaluations/{candidate.id}.json"

    if os.path.exists(eval_file):
        os.remove(eval_file)

    # Delete uploaded PDF
    for pdf in glob.glob("uploads/candidates/*.pdf"):
        if candidate_name in os.path.basename(pdf).lower():
            os.remove(pdf)

    # Delete database record
    db.delete(candidate)
    db.commit()
    db.close()

    return {
        "message": "Candidate Deleted Successfully"
    }


def generate_candidate_id():

    db = SessionLocal()

    count = db.query(
        Candidate
    ).count()

    db.close()

    return count + 1