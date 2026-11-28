"""
Career Assessment & Questionnaire REST API routes.
"""

import json
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import (
    User,
    AssessmentQuestion,
    AssessmentHistory,
    AssessmentResponse,
    CareerRecommendation,
    StudentProfile
)
from app.schemas import (
    QuestionResponse,
    AssessmentSubmission,
    CareerRecommendationResponse,
    AssessmentHistorySummary,
    AssessmentHistoryDetail
)
from app.auth import get_current_user
from app.engine import recommendation_engine

router = APIRouter(prefix="/api/assessment", tags=["Career Assessment"])


@router.get("/questions", response_model=List[QuestionResponse])
def get_assessment_questions(db: Session = Depends(get_db)):
    """Retrieves all active assessment questions organized by category and sequence."""
    questions = db.query(AssessmentQuestion).filter(
        AssessmentQuestion.is_active == True
    ).order_by(AssessmentQuestion.order_num.asc()).all()
    return questions


@router.post("/submit", response_model=List[CareerRecommendationResponse])
def submit_assessment(
    submission: AssessmentSubmission,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Evaluates assessment responses through the AI Recommendation Engine.
    Persists results, updates student profile snapshot, and returns ranked career options.
    """
    tech_dict = submission.technical_skills.model_dump()
    interest_dict = submission.interests.model_dump()
    personality_dict = submission.personality.model_dump()
    personal = submission.personal_details

    # Update or sync student profile
    profile = current_user.profile
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)

    profile.age = personal.age
    profile.education_level = personal.education
    profile.current_year = personal.current_year
    if personal.strengths:
        profile.strengths = personal.strengths
    if personal.weaknesses:
        profile.weaknesses = personal.weaknesses
    if personal.career_preferences:
        profile.career_preferences = personal.career_preferences

    # Execute AI Recommendation Engine
    recommendations = recommendation_engine.recommend(
        tech=tech_dict,
        interests=interest_dict,
        personality=personality_dict
    )

    if not recommendations:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate recommendations from input data."
        )

    top_rec = recommendations[0]
    second_rec = recommendations[1] if len(recommendations) > 1 else top_rec

    summary_text = (
        f"Top Match: {top_rec['career_title']} ({top_rec['match_percentage']}%). "
        f"Secondary Pathway: {second_rec['career_title']} ({second_rec['match_percentage']}%)."
    )
    edu_snapshot = f"{personal.current_year} - {personal.education}"

    # Create Assessment History Record
    history = AssessmentHistory(
        user_id=current_user.id,
        top_career=top_rec["career_title"],
        top_match_percentage=top_rec["match_percentage"],
        summary=summary_text,
        student_education_snapshot=edu_snapshot
    )
    db.add(history)
    db.commit()
    db.refresh(history)

    # Persist Career Recommendations
    persisted_recs = []
    for rec in recommendations:
        db_rec = CareerRecommendation(
            history_id=history.id,
            career_title=rec["career_title"],
            match_percentage=rec["match_percentage"],
            rank=rec["rank"],
            explanation=rec["explanation"],
            required_skills=json.dumps(rec["required_skills"]),
            skills_to_improve=json.dumps(rec["skills_to_improve"]),
            roadmap_json=json.dumps(rec["roadmap"]),
            suggested_projects=json.dumps(rec["suggested_projects"])
        )
        db.add(db_rec)
        persisted_recs.append(rec)

    # Persist Individual Responses for Analytics and Audit
    for key, val in tech_dict.items():
        db.add(AssessmentResponse(
            history_id=history.id,
            user_id=current_user.id,
            category="technical",
            dimension_key=key,
            response_value=str(val),
            numeric_score=float(val)
        ))

    for key, val in interest_dict.items():
        db.add(AssessmentResponse(
            history_id=history.id,
            user_id=current_user.id,
            category="interest",
            dimension_key=key,
            response_value=str(val),
            numeric_score=float(val)
        ))

    for key, val in personality_dict.items():
        db.add(AssessmentResponse(
            history_id=history.id,
            user_id=current_user.id,
            category="personality",
            dimension_key=key,
            response_value=str(val),
            numeric_score=float(val)
        ))

    db.commit()

    return persisted_recs


@router.get("/history", response_model=List[AssessmentHistorySummary])
def get_user_assessment_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieves all past assessment summaries for the authenticated student."""
    histories = db.query(AssessmentHistory).filter(
        AssessmentHistory.user_id == current_user.id
    ).order_by(AssessmentHistory.completed_at.desc()).all()
    return histories


@router.get("/history/{history_id}", response_model=AssessmentHistoryDetail)
def get_assessment_history_detail(
    history_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieves detailed breakdown of a specific past assessment."""
    history = db.query(AssessmentHistory).filter(
        AssessmentHistory.id == history_id
    ).first()

    if not history:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assessment not found")

    # Authorize access: either owner or admin
    if history.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    recs = db.query(CareerRecommendation).filter(
        CareerRecommendation.history_id == history.id
    ).order_by(CareerRecommendation.rank.asc()).all()

    formatted_recs = []
    for r in recs:
        formatted_recs.append(CareerRecommendationResponse(
            id=r.id,
            career_title=r.career_title,
            match_percentage=r.match_percentage,
            rank=r.rank,
            explanation=r.explanation,
            required_skills=json.loads(r.required_skills or "[]"),
            skills_to_improve=json.loads(r.skills_to_improve or "[]"),
            roadmap=json.loads(r.roadmap_json or "{}"),
            suggested_projects=json.loads(r.suggested_projects or "[]")
        ))

    # Fetch stored responses
    responses_dict: Dict[str, Any] = {"technical": {}, "interest": {}, "personality": {}}
    stored_responses = db.query(AssessmentResponse).filter(
        AssessmentResponse.history_id == history.id
    ).all()
    for resp in stored_responses:
        cat = resp.category
        if cat in responses_dict:
            responses_dict[cat][resp.dimension_key] = resp.numeric_score

    return AssessmentHistoryDetail(
        id=history.id,
        completed_at=history.completed_at,
        top_career=history.top_career,
        top_match_percentage=history.top_match_percentage,
        summary=history.summary or "",
        student_education_snapshot=history.student_education_snapshot or "",
        user_name=history.user.full_name if history.user else "Student",
        user_email=history.user.email if history.user else "",
        recommendations=formatted_recs,
        responses=responses_dict
    )
