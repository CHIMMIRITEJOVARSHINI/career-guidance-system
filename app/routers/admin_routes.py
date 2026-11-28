"""
Admin Analytics & Platform Monitoring REST API routes.
"""

from typing import Dict, Any, List
from collections import Counter
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import User, AssessmentHistory, AssessmentResponse, CareerRecommendation, StudentProfile
from app.auth import get_current_admin
from app.schemas import AdminDashboardStats

router = APIRouter(prefix="/api/admin", tags=["Admin Analytics"])


@router.get("/stats", response_model=AdminDashboardStats)
def get_admin_dashboard_metrics(
    admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    Computes system-wide aggregate metrics for the administrator:
    - Total students
    - Total completed assessments
    - Top popular career recommendations
    - Real-time student activity feed
    - Average technical skill scores across students
    - Average interest ratings
    """
    total_students = db.query(User).filter(User.role == "student").count()
    total_assessments = db.query(AssessmentHistory).count()

    # Popular career recommendations breakdown
    top_careers_query = db.query(
        AssessmentHistory.top_career,
        func.count(AssessmentHistory.id).label("count")
    ).group_by(AssessmentHistory.top_career).order_by(func.count(AssessmentHistory.id).desc()).all()

    popular_careers = []
    for career_name, count in top_careers_query:
        pct = round((count / total_assessments * 100), 1) if total_assessments > 0 else 0
        popular_careers.append({
            "career": career_name,
            "count": count,
            "percentage": pct
        })

    # Recent student activity feed (latest 10 assessments and new registrations)
    recent_histories = db.query(AssessmentHistory).order_by(
        AssessmentHistory.completed_at.desc()
    ).limit(8).all()

    recent_activity = []
    for h in recent_histories:
        recent_activity.append({
            "type": "assessment_completed",
            "student_name": h.user.full_name if h.user else "Anonymous Student",
            "student_email": h.user.email if h.user else "",
            "details": f"Completed career assessment. Top match: {h.top_career} ({h.top_match_percentage}%)",
            "timestamp": h.completed_at.strftime("%Y-%m-%d %H:%M")
        })

    # Average Skill Scores
    skill_rows = db.query(
        AssessmentResponse.dimension_key,
        func.avg(AssessmentResponse.numeric_score).label("avg_score")
    ).filter(AssessmentResponse.category == "technical").group_by(AssessmentResponse.dimension_key).all()

    skill_averages = {row[0]: round(float(row[1]), 2) for row in skill_rows}

    # Average Interest Scores
    interest_rows = db.query(
        AssessmentResponse.dimension_key,
        func.avg(AssessmentResponse.numeric_score).label("avg_score")
    ).filter(AssessmentResponse.category == "interest").group_by(AssessmentResponse.dimension_key).all()

    interest_averages = {row[0]: round(float(row[1]), 2) for row in interest_rows}

    # Assessment volume trend (by completed dates)
    trend_rows = db.query(
        func.date(AssessmentHistory.completed_at).label("dt"),
        func.count(AssessmentHistory.id).label("cnt")
    ).group_by(func.date(AssessmentHistory.completed_at)).order_by("dt").limit(14).all()

    assessment_trends = [{"date": str(r[0]), "count": r[1]} for r in trend_rows]

    return {
        "total_registered_students": total_students,
        "total_assessments": total_assessments,
        "popular_careers": popular_careers,
        "recent_student_activity": recent_activity,
        "skill_averages": skill_averages,
        "interest_averages": interest_averages,
        "assessment_trends": assessment_trends
    }


@router.get("/students")
def get_all_students_directory(
    admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Returns directory of all registered students with profile summaries and career match."""
    students = db.query(User).filter(User.role == "student").order_by(User.created_at.desc()).all()

    result = []
    for s in students:
        latest_assessment = db.query(AssessmentHistory).filter(
            AssessmentHistory.user_id == s.id
        ).order_by(AssessmentHistory.completed_at.desc()).first()

        assessment_count = db.query(AssessmentHistory).filter(
            AssessmentHistory.user_id == s.id
        ).count()

        result.append({
            "id": s.id,
            "full_name": s.full_name,
            "email": s.email,
            "created_at": s.created_at.strftime("%Y-%m-%d"),
            "education": s.profile.education_level if s.profile else "N/A",
            "field_of_study": s.profile.field_of_study if s.profile else "N/A",
            "current_year": s.profile.current_year if s.profile else "N/A",
            "total_assessments": assessment_count,
            "top_recommended_career": latest_assessment.top_career if latest_assessment else "Not yet assessed",
            "top_match_percentage": latest_assessment.top_match_percentage if latest_assessment else None,
            "last_active": latest_assessment.completed_at.strftime("%Y-%m-%d %H:%M") if latest_assessment else s.created_at.strftime("%Y-%m-%d")
        })

    return result
