
import os

from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.dependencies.auth_dependency import get_current_user
from backend.app.dependencies.db import get_db
from backend.app.models.user import User


load_dotenv()


# Identify the actual user role
def get_user_role(user: User) -> str:

    recruiter_email = os.getenv(
        "DEMO_RECRUITER_EMAIL", ""
    ).strip()

    if recruiter_email and user.email == recruiter_email:
        return "recruiter"

    return "user"


# Retrieve authenticated user from database
def get_authenticated_account(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user_id = current_user.get("user_id")

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid user account"
        )

    return user


# Verify recruiter authorization
def require_recruiter(
    user: User = Depends(get_authenticated_account)
):

    recruiter_email = os.getenv(
        "DEMO_RECRUITER_EMAIL", ""
    ).strip()

    if not recruiter_email:
        raise HTTPException(
            status_code=503,
            detail="Recruiter access is not configured"
        )

    if get_user_role(user) != "recruiter":
        raise HTTPException(
            status_code=403,
            detail="Recruiter access required"
        )

    return {
        "user_id": user.id,
        "email": user.email,
        "role": "recruiter"
    }
