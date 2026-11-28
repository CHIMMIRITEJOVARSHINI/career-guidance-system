"""
Authentication & User Profile REST API routes.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, StudentProfile
from app.schemas import (
    UserRegister,
    UserLogin,
    TokenResponse,
    UserResponse,
    StudentProfileUpdate,
    StudentProfileResponse
)
from app.auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user
)

router = APIRouter(prefix="/api/auth", tags=["Authentication & Profile"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    """Registers a new student or admin account and generates an access token."""
    existing_user = db.query(User).filter(User.email == user_data.email.lower()).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with this email address already exists."
        )

    # Disallow unauthorized admin creation if desired, or allow role specification
    role = "admin" if user_data.role and user_data.role.lower() == "admin" else "student"

    hashed_pw = hash_password(user_data.password)
    user = User(
        email=user_data.email.lower(),
        hashed_password=hashed_pw,
        full_name=user_data.full_name.strip(),
        role=role,
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    # Create associated student profile
    profile = StudentProfile(
        user_id=user.id,
        age=user_data.age,
        education_level=user_data.education_level or "Bachelor of Technology",
        institution=user_data.institution or "University",
        field_of_study=user_data.field_of_study or "Computer Science",
        current_year=user_data.current_year or "3rd Year",
        bio="",
        strengths="Fast learner, Problem solver",
        weaknesses="Time management",
        career_preferences="High-growth tech roles"
    )
    db.add(profile)
    db.commit()
    db.refresh(user)

    token = create_access_token(user_id=user.id, role=user.role)
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user
    }


@router.post("/login", response_model=TokenResponse)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Validates student/admin credentials and returns access token."""
    user = db.query(User).filter(User.email == credentials.email.lower()).first()
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account has been deactivated. Please contact an administrator."
        )

    token = create_access_token(user_id=user.id, role=user.role)
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user
    }


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """Returns profile and account details for the authenticated user."""
    return current_user


@router.put("/profile", response_model=StudentProfileResponse)
def update_profile(
    profile_update: StudentProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Updates student profile information."""
    if profile_update.full_name:
        current_user.full_name = profile_update.full_name.strip()

    profile = current_user.profile
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)

    if profile_update.age is not None:
        profile.age = profile_update.age
    if profile_update.education_level is not None:
        profile.education_level = profile_update.education_level
    if profile_update.institution is not None:
        profile.institution = profile_update.institution
    if profile_update.field_of_study is not None:
        profile.field_of_study = profile_update.field_of_study
    if profile_update.current_year is not None:
        profile.current_year = profile_update.current_year
    if profile_update.bio is not None:
        profile.bio = profile_update.bio
    if profile_update.strengths is not None:
        profile.strengths = profile_update.strengths
    if profile_update.weaknesses is not None:
        profile.weaknesses = profile_update.weaknesses
    if profile_update.career_preferences is not None:
        profile.career_preferences = profile_update.career_preferences

    db.commit()
    db.refresh(profile)
    return profile
