"""
Career Knowledge Base & Learning Roadmaps REST API routes.
"""

from typing import List, Dict, Any
from fastapi import APIRouter, HTTPException, status
from app.engine import CAREER_PROFILES

router = APIRouter(prefix="/api/recommendations", tags=["Career Roadmaps & Catalog"])


@router.get("/careers")
def get_all_career_profiles():
    """Returns overview of all 10 supported tech career tracks."""
    catalog = []
    for key, data in CAREER_PROFILES.items():
        catalog.append({
            "career_title": data["title"],
            "category": data["category"],
            "description": data["description"],
            "required_skills": data["required_skills"],
            "important_languages": data["roadmap"]["important_languages"],
            "recommended_tools": data["roadmap"]["recommended_tools"]
        })
    return catalog


@router.get("/career/{career_title}")
def get_career_roadmap(career_title: str):
    """Retrieves comprehensive 3-tier learning roadmap and projects for a designated career."""
    # Find matching career case-insensitively
    target_data = None
    for key, data in CAREER_PROFILES.items():
        if key.lower() == career_title.lower() or data["title"].lower() == career_title.lower():
            target_data = data
            break

    if not target_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Career track '{career_title}' not found."
        )

    return target_data
