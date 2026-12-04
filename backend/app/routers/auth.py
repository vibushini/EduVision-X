
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from backend.app.dependencies.db import get_db
from backend.app.dependencies.recruiter_dependency import (
    get_authenticated_account,
    get_user_role
)

from backend.app.schemas.user_schema import UserCreate
from backend.app.models.user import User

from backend.app.services.security import (
    hash_password,
    verify_password
)

from backend.app.services.jwt_service import create_access_token


router = APIRouter()


@router.get("/test")
def test():
    return {
        "message": "Auth Router Working"
    }


# User Registration
@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    hashed_password = hash_password(user.password)

    new_user = User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User Registered Successfully",
        "user_id": new_user.id
    }


# User Login
@router.post("/login")
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        form_data.password,
        existing_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token(
        {
            "user_id": existing_user.id,
            "email": existing_user.email
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# Authenticated User Information
@router.get("/me")
def get_me(
    user: User = Depends(get_authenticated_account)
):

    return {
        "message": "Protected Route Access Granted",
        "user": {
            "user_id": user.id,
            "username": user.username,
            "email": user.email,
            "role": get_user_role(user)
        }
    }
