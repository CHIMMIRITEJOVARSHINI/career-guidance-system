"""
Pydantic schemas for data validation and API serialization.
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
import re
from pydantic import BaseModel, Field, field_validator


# ==================== User & Auth Schemas ====================

class UserRegister(BaseModel):
    email: str = Field(..., description="Valid email address")
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters")
    full_name: str = Field(..., min_length=2, description="Full name of student/admin")
    role: Optional[str] = "student"
    education_level: Optional[str] = "Bachelor of Technology"
    institution: Optional[str] = "Engineering University"
    field_of_study: Optional[str] = "Computer Science"
    current_year: Optional[str] = "3rd Year"
    age: Optional[int] = 20

    @field_validator("email")
    def validate_email_format(cls, v: str) -> str:
        v = v.strip().lower()
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", v):
            raise ValueError("Invalid email format")
        return v


class UserLogin(BaseModel):
    email: str
    password: str

    @field_validator("email")
    def validate_email_format(cls, v: str) -> str:
        return v.strip().lower()


class StudentProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    age: Optional[int] = None
    education_level: Optional[str] = None
    institution: Optional[str] = None
    field_of_study: Optional[str] = None
    current_year: Optional[str] = None
    bio: Optional[str] = None
    strengths: Optional[str] = None
    weaknesses: Optional[str] = None
    career_preferences: Optional[str] = None


class StudentProfileResponse(BaseModel):
    id: int
    user_id: int
    age: Optional[int]
    education_level: str
    institution: str
    field_of_study: str
    current_year: str
    bio: Optional[str]
    strengths: Optional[str]
    weaknesses: Optional[str]
    career_preferences: Optional[str]
    updated_at: datetime

    class Config:
        from_attributes = True


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    created_at: datetime
    profile: Optional[StudentProfileResponse] = None

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# ==================== Assessment Schemas ====================

class QuestionResponse(BaseModel):
    id: int
    category: str
    question_text: str
    question_type: str
    options_json: str
    dimension_key: str
    weight: float
    order_num: int

    class Config:
        from_attributes = True


class TechnicalSkillsInput(BaseModel):
    python: int = Field(1, ge=1, le=5)
    java: int = Field(1, ge=1, le=5)
    c_programming: int = Field(1, ge=1, le=5)
    sql: int = Field(1, ge=1, le=5)
    html_css: int = Field(1, ge=1, le=5)
    javascript: int = Field(1, ge=1, le=5)
    data_analysis: int = Field(1, ge=1, le=5)


class InterestsInput(BaseModel):
    artificial_intelligence: int = Field(1, ge=1, le=5)
    web_development: int = Field(1, ge=1, le=5)
    cybersecurity: int = Field(1, ge=1, le=5)
    data_science: int = Field(1, ge=1, le=5)
    software_development: int = Field(1, ge=1, le=5)
    cloud_computing: int = Field(1, ge=1, le=5)
    networking: int = Field(1, ge=1, le=5)


class PersonalityInput(BaseModel):
    problem_solving: int = Field(1, ge=1, le=5)
    creativity: int = Field(1, ge=1, le=5)
    logical_thinking: int = Field(1, ge=1, le=5)
    communication: int = Field(1, ge=1, le=5)
    teamwork: int = Field(1, ge=1, le=5)
    leadership: int = Field(1, ge=1, le=5)


class PersonalDetailsInput(BaseModel):
    full_name: str
    age: int = Field(..., ge=15, le=80)
    education: str
    current_year: str
    strengths: Optional[str] = "Analytical thinking, fast learner"
    weaknesses: Optional[str] = "Time estimation"
    career_preferences: Optional[str] = "High-growth tech roles"


class AssessmentSubmission(BaseModel):
    personal_details: PersonalDetailsInput
    technical_skills: TechnicalSkillsInput
    interests: InterestsInput
    personality: PersonalityInput
    additional_answers: Optional[Dict[str, Any]] = None


# ==================== Recommendation & Roadmap Schemas ====================

class RoadmapTier(BaseModel):
    milestones: List[str]
    estimated_time: str
    key_objectives: List[str]


class LearningRoadmap(BaseModel):
    career_title: str
    beginner: RoadmapTier
    intermediate: RoadmapTier
    advanced: RoadmapTier
    important_languages: List[str]
    recommended_tools: List[str]
    practical_projects: List[Dict[str, str]]
    learning_resources: List[Dict[str, str]]


class CareerRecommendationResponse(BaseModel):
    id: Optional[int] = None
    career_title: str
    match_percentage: float
    rank: int
    explanation: str
    required_skills: List[str]
    skills_to_improve: List[str]
    roadmap: Dict[str, Any]
    suggested_projects: List[str]


class AssessmentHistorySummary(BaseModel):
    id: int
    completed_at: datetime
    top_career: str
    top_match_percentage: float
    summary: str
    student_education_snapshot: Optional[str]

    class Config:
        from_attributes = True


class AssessmentHistoryDetail(BaseModel):
    id: int
    completed_at: datetime
    top_career: str
    top_match_percentage: float
    summary: str
    student_education_snapshot: Optional[str]
    user_name: str
    user_email: str
    recommendations: List[CareerRecommendationResponse]
    responses: Dict[str, Any]

    class Config:
        from_attributes = True


# ==================== Admin Dashboard Schemas ====================

class AdminDashboardStats(BaseModel):
    total_registered_students: int
    total_assessments: int
    popular_careers: List[Dict[str, Any]]
    recent_student_activity: List[Dict[str, Any]]
    skill_averages: Dict[str, float]
    interest_averages: Dict[str, float]
    assessment_trends: List[Dict[str, Any]]
