
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.dependencies.db import get_db

from backend.app.dependencies.recruiter_dependency import (
    get_authenticated_account,
    get_user_role
)

from backend.app.models.profile import Profile
from backend.app.models.user import User
from backend.app.schemas.profile_schema import ProfileCreate


router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


# Create User Profile
@router.post("/")
def create_profile(
    profile: ProfileCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_authenticated_account)
):

    new_profile = Profile(
        user_id=user.id,
        name=profile.name,
        department=profile.department,
        year=profile.year,
        college=profile.college
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return {
        "message": "Profile Created Successfully",
        "profile_id": new_profile.id
    }


# Retrieve Authenticated User Profile
@router.get("/me")
@router.get("/profile/me")
def get_my_profile(
    user: User = Depends(get_authenticated_account),
    db: Session = Depends(get_db)
):

    profile = db.query(Profile).filter(
        Profile.user_id == user.id
    ).first()

    return {
        "id": user.id,
        "username": user.username,
        "name": profile.name if profile else user.username,
        "email": user.email,
        "role": get_user_role(user),
        "department": profile.department if profile else None,
        "year": profile.year if profile else None,
        "college": profile.college if profile else None
    }
