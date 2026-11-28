"""
Database seed script.
Populates standard assessment questions, career catalog reference data,
and initial demo admin and student accounts.
"""

import json
from sqlalchemy.orm import Session
from app.models import User, StudentProfile, AssessmentQuestion, AssessmentHistory, CareerRecommendation, AssessmentResponse
from app.auth import hash_password
from app.engine import recommendation_engine


DEFAULT_QUESTIONS = [
    # Technical Skills (Rating 1 - 5)
    {
        "category": "technical",
        "question_text": "How proficient are you in Python programming (syntax, data structures, libraries)?",
        "question_type": "rating_scale",
        "dimension_key": "python",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 1
    },
    {
        "category": "technical",
        "question_text": "Rate your comfort level with Java programming and Object-Oriented principles:",
        "question_type": "rating_scale",
        "dimension_key": "java",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 2
    },
    {
        "category": "technical",
        "question_text": "How comfortable are you with C / C++ programming (memory management, pointers)?",
        "question_type": "rating_scale",
        "dimension_key": "c_programming",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 3
    },
    {
        "category": "technical",
        "question_text": "Rate your skills in SQL (writing queries, joins, indexes, schema design):",
        "question_type": "rating_scale",
        "dimension_key": "sql",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 4
    },
    {
        "category": "technical",
        "question_text": "How skilled are you in HTML5 and CSS3 (layouts, responsive styling, Flexbox/Grid)?",
        "question_type": "rating_scale",
        "dimension_key": "html_css",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 5
    },
    {
        "category": "technical",
        "question_text": "Rate your JavaScript proficiency (DOM, modern ES6+, async/await, frameworks):",
        "question_type": "rating_scale",
        "dimension_key": "javascript",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 6
    },
    {
        "category": "technical",
        "question_text": "How proficient are you in Data Analysis (Pandas, Excel formulas, charting, statistics)?",
        "question_type": "rating_scale",
        "dimension_key": "data_analysis",
        "options_json": json.dumps(["1 - Novice", "2 - Basic", "3 - Intermediate", "4 - Advanced", "5 - Expert"]),
        "weight": 1.0,
        "order_num": 7
    },

    # Interests (Rating 1 - 5)
    {
        "category": "interest",
        "question_text": "How interested are you in Artificial Intelligence & Generative AI?",
        "question_type": "rating_scale",
        "dimension_key": "artificial_intelligence",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 8
    },
    {
        "category": "interest",
        "question_text": "How interested are you in Web Development (building web apps, interactive UIs)?",
        "question_type": "rating_scale",
        "dimension_key": "web_development",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 9
    },
    {
        "category": "interest",
        "question_text": "How interested are you in Cybersecurity (ethical hacking, security audits, defense)?",
        "question_type": "rating_scale",
        "dimension_key": "cybersecurity",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 10
    },
    {
        "category": "interest",
        "question_text": "How interested are you in Data Science & Statistical modeling?",
        "question_type": "rating_scale",
        "dimension_key": "data_science",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 11
    },
    {
        "category": "interest",
        "question_text": "How interested are you in Core Software Development (building systems, backend services)?",
        "question_type": "rating_scale",
        "dimension_key": "software_development",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 12
    },
    {
        "category": "interest",
        "question_text": "How interested are you in Cloud Computing (AWS/Azure, serverless, scalable clouds)?",
        "question_type": "rating_scale",
        "dimension_key": "cloud_computing",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 13
    },
    {
        "category": "interest",
        "question_text": "How interested are you in Networking (TCP/IP, routing, distributed nodes)?",
        "question_type": "rating_scale",
        "dimension_key": "networking",
        "options_json": json.dumps(["1 - Not at all", "2 - Slight interest", "3 - Moderate", "4 - High", "5 - Passionate"]),
        "weight": 1.0,
        "order_num": 14
    },

    # Personality and Working Preferences (Rating 1 - 5)
    {
        "category": "personality",
        "question_text": "How would you rate your Problem-Solving Ability when tackling novel, ambiguous bugs?",
        "question_type": "rating_scale",
        "dimension_key": "problem_solving",
        "options_json": json.dumps(["1 - Needs Guidance", "2 - Fair", "3 - Competent", "4 - Strong", "5 - Exceptional"]),
        "weight": 1.0,
        "order_num": 15
    },
    {
        "category": "personality",
        "question_text": "Rate your Creativity and visual flair when creating designs or thinking outside the box:",
        "question_type": "rating_scale",
        "dimension_key": "creativity",
        "options_json": json.dumps(["1 - Low", "2 - Moderate", "3 - Good", "4 - High", "5 - Very Creative"]),
        "weight": 1.0,
        "order_num": 16
    },
    {
        "category": "personality",
        "question_text": "Rate your Logical Thinking and systematic breakdown of complex math/algorithmic problems:",
        "question_type": "rating_scale",
        "dimension_key": "logical_thinking",
        "options_json": json.dumps(["1 - Low", "2 - Moderate", "3 - Good", "4 - High", "5 - Razor Sharp"]),
        "weight": 1.0,
        "order_num": 17
    },
    {
        "category": "personality",
        "question_text": "How comfortable are you in Communication (explaining ideas to technical & non-tech peers)?",
        "question_type": "rating_scale",
        "dimension_key": "communication",
        "options_json": json.dumps(["1 - Shy/Hesitant", "2 - Developing", "3 - Clear", "4 - Articulate", "5 - Inspiring Speaker"]),
        "weight": 1.0,
        "order_num": 18
    },
    {
        "category": "personality",
        "question_text": "Rate your Teamwork and cross-functional collaboration orientation:",
        "question_type": "rating_scale",
        "dimension_key": "teamwork",
        "options_json": json.dumps(["1 - Solo Worker", "2 - Occasional Pair", "3 - Cooperative", "4 - High Collaborator", "5 - Community Builder"]),
        "weight": 1.0,
        "order_num": 19
    },
    {
        "category": "personality",
        "question_text": "Rate your Leadership initiative and drive to guide team directions:",
        "question_type": "rating_scale",
        "dimension_key": "leadership",
        "options_json": json.dumps(["1 - Follower", "2 - Contributor", "3 - Project Lead", "4 - Confident Mentor", "5 - Visionary Leader"]),
        "weight": 1.0,
        "order_num": 20
    }
]


def seed_database(db: Session):
    """Inserts initial assessment questions and demo accounts if they don't already exist."""
    # 1. Seed Questions
    existing_q_count = db.query(AssessmentQuestion).count()
    if existing_q_count == 0:
        for q_data in DEFAULT_QUESTIONS:
            q = AssessmentQuestion(**q_data)
            db.add(q)
        db.commit()

    # 2. Seed Admin User
    admin = db.query(User).filter(User.email == "admin@careerguidance.ai").first()
    if not admin:
        admin = User(
            email="admin@careerguidance.ai",
            hashed_password=hash_password("Admin@1234"),
            full_name="System Administrator",
            role="admin",
            is_active=True
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)

        # Admin profile
        admin_profile = StudentProfile(
            user_id=admin.id,
            age=32,
            education_level="Master of Science",
            institution="Indian Institute of Technology",
            field_of_study="Artificial Intelligence",
            current_year="Faculty / Admin",
            bio="Platform administrator overseeing student career advisory.",
            strengths="System Architecture, Mentorship, Strategic Planning",
            weaknesses="Context switching",
            career_preferences="Leadership & Academia"
        )
        db.add(admin_profile)
        db.commit()

    # 3. Seed Demo Student
    student = db.query(User).filter(User.email == "student@example.com").first()
    if not student:
        student = User(
            email="student@example.com",
            hashed_password=hash_password("Student@1234"),
            full_name="Alex Johnson",
            role="student",
            is_active=True
        )
        db.add(student)
        db.commit()
        db.refresh(student)

        student_profile = StudentProfile(
            user_id=student.id,
            age=21,
            education_level="Bachelor of Technology",
            institution="National University of Technology",
            field_of_study="Computer Science and Engineering",
            current_year="3rd Year",
            bio="Aspiring AI Engineer passionate about neural networks, deep learning, and intelligent agents.",
            strengths="Analytical thinking, Python scripting, Fast learner",
            weaknesses="Time estimation on large features",
            career_preferences="Product Engineering in AI/ML startups"
        )
        db.add(student_profile)
        db.commit()

        # Seed an initial completed assessment for demo student
        sample_tech = {"python": 5, "java": 3, "c_programming": 3, "sql": 4, "html_css": 2, "javascript": 3, "data_analysis": 5}
        sample_interests = {"artificial_intelligence": 5, "data_science": 5, "software_development": 4, "cloud_computing": 3, "cybersecurity": 2, "web_development": 2, "networking": 2}
        sample_personality = {"problem_solving": 5, "creativity": 4, "logical_thinking": 5, "communication": 3, "teamwork": 4, "leadership": 3}

        recommendations = recommendation_engine.recommend(sample_tech, sample_interests, sample_personality)
        top_rec = recommendations[0]

        history = AssessmentHistory(
            user_id=student.id,
            top_career=top_rec["career_title"],
            top_match_percentage=top_rec["match_percentage"],
            summary=f"Strong alignment with {top_rec['career_title']} and {recommendations[1]['career_title']}.",
            student_education_snapshot="3rd Year B.Tech Computer Science"
        )
        db.add(history)
        db.commit()
        db.refresh(history)

        # Save recommendations
        for rec in recommendations:
            cr = CareerRecommendation(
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
            db.add(cr)

        # Save sample responses
        for key, val in sample_tech.items():
            db.add(AssessmentResponse(history_id=history.id, user_id=student.id, category="technical", dimension_key=key, response_value=str(val), numeric_score=float(val)))
        for key, val in sample_interests.items():
            db.add(AssessmentResponse(history_id=history.id, user_id=student.id, category="interest", dimension_key=key, response_value=str(val), numeric_score=float(val)))
        for key, val in sample_personality.items():
            db.add(AssessmentResponse(history_id=history.id, user_id=student.id, category="personality", dimension_key=key, response_value=str(val), numeric_score=float(val)))

        db.commit()
