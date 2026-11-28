"""
SQLAlchemy ORM models for the AI Career Guidance System.
Tables:
- User
- StudentProfile
- AssessmentQuestion
- AssessmentResponse
- CareerRecommendation
- AssessmentHistory
"""

from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    Text,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(String(50), default="student", nullable=False)  # 'student' or 'admin'
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    profile = relationship("StudentProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    assessment_histories = relationship("AssessmentHistory", back_populates="user", cascade="all, delete-orphan")
    responses = relationship("AssessmentResponse", back_populates="user", cascade="all, delete-orphan")


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    age = Column(Integer, nullable=True)
    education_level = Column(String(150), default="Bachelor of Technology")
    institution = Column(String(255), default="University / College")
    field_of_study = Column(String(150), default="Computer Science & Engineering")
    current_year = Column(String(50), default="3rd Year")
    bio = Column(Text, default="")
    strengths = Column(Text, default="Problem solving, Quick learner, Dedicated")
    weaknesses = Column(Text, default="Public speaking, Time management")
    career_preferences = Column(Text, default="Full-time Software Engineering / AI Research")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship
    user = relationship("User", back_populates="profile")


class AssessmentQuestion(Base):
    __tablename__ = "assessment_questions"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), nullable=False)  # 'technical', 'interest', 'personality', 'personal'
    question_text = Column(Text, nullable=False)
    question_type = Column(String(50), nullable=False)  # 'rating_scale', 'multiple_choice', 'checkbox'
    options_json = Column(Text, default="[]")  # JSON encoded list of options/labels
    dimension_key = Column(String(100), nullable=False)  # e.g., 'python', 'ai_interest', 'problem_solving'
    weight = Column(Float, default=1.0)
    order_num = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)

    # Relationship
    responses = relationship("AssessmentResponse", back_populates="question")


class AssessmentHistory(Base):
    __tablename__ = "assessment_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    completed_at = Column(DateTime, default=datetime.utcnow)
    top_career = Column(String(150), nullable=False)
    top_match_percentage = Column(Float, nullable=False)
    summary = Column(Text, default="")
    student_education_snapshot = Column(String(200), default="")

    # Relationships
    user = relationship("User", back_populates="assessment_histories")
    responses = relationship("AssessmentResponse", back_populates="history", cascade="all, delete-orphan")
    recommendations = relationship("CareerRecommendation", back_populates="history", cascade="all, delete-orphan")


class AssessmentResponse(Base):
    __tablename__ = "assessment_responses"

    id = Column(Integer, primary_key=True, index=True)
    history_id = Column(Integer, ForeignKey("assessment_history.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    question_id = Column(Integer, ForeignKey("assessment_questions.id"), nullable=True)
    category = Column(String(50), nullable=False)
    dimension_key = Column(String(100), nullable=False)
    response_value = Column(Text, nullable=False)  # Stringified value, option or JSON array
    numeric_score = Column(Float, default=0.0)     # Normalized 0.0 - 5.0

    # Relationships
    history = relationship("AssessmentHistory", back_populates="responses")
    user = relationship("User", back_populates="responses")
    question = relationship("AssessmentQuestion", back_populates="responses")


class CareerRecommendation(Base):
    __tablename__ = "career_recommendations"

    id = Column(Integer, primary_key=True, index=True)
    history_id = Column(Integer, ForeignKey("assessment_history.id", ondelete="CASCADE"), nullable=False, index=True)
    career_title = Column(String(150), nullable=False)
    match_percentage = Column(Float, nullable=False)
    rank = Column(Integer, nullable=False)
    explanation = Column(Text, nullable=False)
    required_skills = Column(Text, default="[]")       # JSON array of required skills
    skills_to_improve = Column(Text, default="[]")     # JSON array of missing/low skills
    roadmap_json = Column(Text, default="{}")          # JSON object with 3-tier roadmap
    suggested_projects = Column(Text, default="[]")    # JSON array of projects

    # Relationship
    history = relationship("AssessmentHistory", back_populates="recommendations")
