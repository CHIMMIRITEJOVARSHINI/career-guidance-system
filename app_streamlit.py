"""
Streamlit Web Interface for AI Career Guidance System.
Can run standalone or in tandem with the FastAPI backend.
Run with: streamlit run app_streamlit.py
"""

import streamlit as st
import json
import pandas as pd
from app.database import engine, Base, SessionLocal
from app.models import User, StudentProfile, AssessmentHistory, CareerRecommendation, AssessmentResponse
from app.auth import hash_password, verify_password
from app.engine import recommendation_engine, CAREER_PROFILES
from app.seed_data import seed_database

# Page Config
st.set_page_config(
    page_title="AI Career Guidance System",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize DB tables and seed
Base.metadata.create_all(bind=engine)
db = SessionLocal()
seed_database(db)
db.close()


def get_db():
    return SessionLocal()


# Session State Initialization
if "user" not in st.session_state:
    st.session_state.user = None
if "latest_recs" not in st.session_state:
    st.session_state.latest_recs = None


# Custom CSS Styling
st.markdown("""
<style>
    .main { background-color: #0f172a; color: #f8fafc; }
    .stMetric { background-color: #1e293b; padding: 15px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.08); }
    .rec-card { background-color: #1e293b; padding: 20px; border-radius: 12px; border: 1px solid rgba(99,102,241,0.25); margin-bottom: 20px; }
    .match-pct { font-size: 26px; font-weight: 800; color: #38bdf8; }
</style>
""", unsafe_allow_html=True)


# Sidebar Navigation & Authentication
st.sidebar.title("🚀 Career Guidance AI")

if st.session_state.user is None:
    st.sidebar.subheader("Account Sign In")
    auth_mode = st.sidebar.radio("Mode", ["Sign In", "Register", "Quick Demo"], horizontal=True)

    if auth_mode == "Sign In":
        login_email = st.sidebar.text_input("Email", "student@example.com")
        login_password = st.sidebar.text_input("Password", "Student@1234", type="password")
        if st.sidebar.button("Log In", use_container_width=True):
            db = get_db()
            user = db.query(User).filter(User.email == login_email.lower()).first()
            if user and verify_password(login_password, user.hashed_password):
                st.session_state.user = {
                    "id": user.id,
                    "email": user.email,
                    "full_name": user.full_name,
                    "role": user.role
                }
                st.sidebar.success(f"Welcome, {user.full_name}!")
                st.rerun()
            else:
                st.sidebar.error("Invalid credentials")
            db.close()

    elif auth_mode == "Register":
        reg_name = st.sidebar.text_input("Full Name")
        reg_email = st.sidebar.text_input("Email")
        reg_password = st.sidebar.text_input("Password (min 6 chars)", type="password")
        reg_edu = st.sidebar.selectbox("Education", ["Bachelor of Technology", "B.Sc CS", "BCA", "M.Tech / MS"])
        reg_year = st.sidebar.selectbox("Current Year", ["1st Year", "2nd Year", "3rd Year", "Final Year"])
        if st.sidebar.button("Create Account", use_container_width=True):
            if reg_name and reg_email and len(reg_password) >= 6:
                db = get_db()
                existing = db.query(User).filter(User.email == reg_email.lower()).first()
                if existing:
                    st.sidebar.error("Email already exists")
                else:
                    new_u = User(
                        full_name=reg_name,
                        email=reg_email.lower(),
                        hashed_password=hash_password(reg_password),
                        role="student"
                    )
                    db.add(new_u)
                    db.commit()
                    db.refresh(new_u)
                    p = StudentProfile(user_id=new_u.id, education_level=reg_edu, current_year=reg_year)
                    db.add(p)
                    db.commit()
                    st.session_state.user = {
                        "id": new_u.id,
                        "email": new_u.email,
                        "full_name": new_u.full_name,
                        "role": new_u.role
                    }
                    st.sidebar.success("Account created!")
                    st.rerun()
                db.close()
            else:
                st.sidebar.error("Please fill all required fields")

    elif auth_mode == "Quick Demo":
        col_demo1, col_demo2 = st.sidebar.columns(2)
        if col_demo1.button("🎓 Student"):
            db = get_db()
            user = db.query(User).filter(User.email == "student@example.com").first()
            if user:
                st.session_state.user = {"id": user.id, "email": user.email, "full_name": user.full_name, "role": user.role}
                st.rerun()
            db.close()
        if col_demo2.button("⚙️ Admin"):
            db = get_db()
            user = db.query(User).filter(User.email == "admin@careerguidance.ai").first()
            if user:
                st.session_state.user = {"id": user.id, "email": user.email, "full_name": user.full_name, "role": user.role}
                st.rerun()
            db.close()

else:
    st.sidebar.success(f"Signed in as: **{st.session_state.user['full_name']}**")
    st.sidebar.caption(f"Role: {st.session_state.user['role'].upper()}")
    if st.sidebar.button("Sign Out", use_container_width=True):
        st.session_state.user = None
        st.session_state.latest_recs = None
        st.rerun()

st.sidebar.divider()
nav_options = ["🏠 Dashboard", "📝 Career Assessment", "🗺️ Roadmaps & Catalog"]
if st.session_state.user and st.session_state.user.get("role") == "admin":
    nav_options.append("📊 Admin Analytics")

selected_page = st.sidebar.radio("Navigation", nav_options)


# ==================== PAGE 1: Dashboard ====================
if selected_page == "🏠 Dashboard":
    st.title("🎯 Student Career Dashboard")
    st.write("Track your evaluated skill trajectory, recommended roles, and learning milestones.")

    if not st.session_state.user:
        st.info("👋 Welcome guest! Take the Career Assessment or sign in to save your history and track your progress.")
    else:
        db = get_db()
        history = db.query(AssessmentHistory).filter(
            AssessmentHistory.user_id == st.session_state.user["id"]
        ).order_by(AssessmentHistory.completed_at.desc()).all()

        col1, col2, col3, col4 = st.columns(4)
        top_career = history[0].top_career if history else "Not Assessed"
        top_match = f"{history[0].top_match_percentage}%" if history else "0%"
        col1.metric("Top Recommended Career", top_career)
        col2.metric("Highest Match Confidence", top_match)
        col3.metric("Assessments Taken", len(history))
        col4.metric("Engine Status", "100% Operational")

        st.subheader("Your Recommended Careers")
        if history:
            latest_id = history[0].id
            recs = db.query(CareerRecommendation).filter(
                CareerRecommendation.history_id == latest_id
            ).order_by(CareerRecommendation.rank.asc()).limit(3).all()

            for r in recs:
                with st.container():
                    st.markdown(f"""
                    <div class="rec-card">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <h3>Rank #{r.rank} - {r.career_title}</h3>
                            <span class="match-pct">{r.match_percentage}% Match</span>
                        </div>
                        <p>{r.explanation}</p>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.warning("No completed assessments found. Click on 'Career Assessment' in the sidebar to start!")

        # Past Assessments
        st.subheader("Past Assessment Sessions")
        if history:
            h_data = [{
                "Session": f"#{h.id}",
                "Date": h.completed_at.strftime("%Y-%m-%d %H:%M"),
                "Top Recommendation": h.top_career,
                "Match Percentage": f"{h.top_match_percentage}%"
            } for h in history]
            st.dataframe(pd.DataFrame(h_data), use_container_width=True)
        db.close()


# ==================== PAGE 2: Assessment Questionnaire ====================
elif selected_page == "📝 Career Assessment":
    st.title("📝 Interactive Career Assessment")
    st.write("Evaluate your skills, passion areas, and working style with our hybrid AI engine.")

    with st.form("assessment_form"):
        st.header("1. Personal Details & Background")
        c1, c2 = st.columns(2)
        asst_name = c1.text_input("Full Name", value=st.session_state.user["full_name"] if st.session_state.user else "Student")
        asst_age = c2.number_input("Age", min_value=15, max_value=80, value=21)

        c3, c4 = st.columns(2)
        asst_edu = c3.selectbox("Education Level", ["Bachelor of Technology", "Bachelor of Science", "BCA", "M.Tech / MS", "High School"])
        asst_year = c4.selectbox("Current Year", ["1st Year", "2nd Year", "3rd Year", "Final Year", "Graduated"])

        asst_pref = st.text_input("Career Preferences", "Software Engineering / AI Systems in product startups")

        st.header("2. Technical Skills Proficiency (1: Novice - 5: Expert)")
        col_t1, col_t2 = st.columns(2)
        p_python = col_t1.slider("Python Programming", 1, 5, 4)
        p_java = col_t2.slider("Java & OOP", 1, 5, 3)
        p_c = col_t1.slider("C / C++ Systems Programming", 1, 5, 3)
        p_sql = col_t2.slider("SQL & Relational Databases", 1, 5, 4)
        p_html_css = col_t1.slider("HTML & CSS Responsive Layouts", 1, 5, 3)
        p_js = col_t2.slider("JavaScript & Frameworks", 1, 5, 3)
        p_data = col_t1.slider("Data Analysis & Statistics", 1, 5, 4)

        st.header("3. Technology & Domain Interests (1: None - 5: Passionate)")
        col_i1, col_i2 = st.columns(2)
        i_ai = col_i1.slider("Artificial Intelligence & ML", 1, 5, 5)
        i_web = col_i2.slider("Web Application Development", 1, 5, 3)
        i_sec = col_i1.slider("Cybersecurity & Ethical Hacking", 1, 5, 3)
        i_ds = col_i2.slider("Data Science & Business Intelligence", 1, 5, 4)
        i_soft = col_i1.slider("Software Engineering & Architecture", 1, 5, 4)
        i_cloud = col_i2.slider("Cloud Infrastructure (AWS/GCP)", 1, 5, 3)
        i_net = col_i1.slider("Computer Networking & Protocols", 1, 5, 2)

        st.header("4. Personality & Working Style (1: Basic - 5: Exceptional)")
        col_p1, col_p2 = st.columns(2)
        per_problem = col_p1.slider("Problem Solving & Debugging", 1, 5, 5)
        per_creativity = col_p2.slider("Creativity & Visual Flare", 1, 5, 3)
        per_logical = col_p1.slider("Logical & Algorithmic Thinking", 1, 5, 5)
        per_comm = col_p2.slider("Communication & Technical Writing", 1, 5, 4)
        per_team = col_p1.slider("Teamwork & Collaboration", 1, 5, 4)
        per_lead = col_p2.slider("Leadership & Initiative", 1, 5, 3)

        submitted = st.form_submit_button("Generate Recommendations 🚀", use_container_width=True)

        if submitted:
            tech = {"python": p_python, "java": p_java, "c_programming": p_c, "sql": p_sql, "html_css": p_html_css, "javascript": p_js, "data_analysis": p_data}
            interests = {"artificial_intelligence": i_ai, "web_development": i_web, "cybersecurity": i_sec, "data_science": i_ds, "software_development": i_soft, "cloud_computing": i_cloud, "networking": i_net}
            personality = {"problem_solving": per_problem, "creativity": per_creativity, "logical_thinking": per_logical, "communication": per_comm, "teamwork": per_team, "leadership": per_lead}

            recs = recommendation_engine.recommend(tech, interests, personality)
            st.session_state.latest_recs = recs

            # Save if user is logged in
            if st.session_state.user:
                db = get_db()
                top_rec = recs[0]
                history = AssessmentHistory(
                    user_id=st.session_state.user["id"],
                    top_career=top_rec["career_title"],
                    top_match_percentage=top_rec["match_percentage"],
                    summary=f"Top match: {top_rec['career_title']}",
                    student_education_snapshot=f"{asst_year} {asst_edu}"
                )
                db.add(history)
                db.commit()
                db.refresh(history)

                for r in recs:
                    db.add(CareerRecommendation(
                        history_id=history.id,
                        career_title=r["career_title"],
                        match_percentage=r["match_percentage"],
                        rank=r["rank"],
                        explanation=r["explanation"],
                        required_skills=json.dumps(r["required_skills"]),
                        skills_to_improve=json.dumps(r["skills_to_improve"]),
                        roadmap_json=json.dumps(r["roadmap"]),
                        suggested_projects=json.dumps(r["suggested_projects"])
                    ))
                db.commit()
                db.close()
                st.success("Results computed and saved to your profile!")
            else:
                st.info("Recommendations computed! (Sign in to save this session to your permanent history).")

    # Display Results if available
    if st.session_state.latest_recs:
        st.divider()
        st.header("🏆 Your Career Guidance Recommendations")
        recs = st.session_state.latest_recs
        top = recs[0]

        st.subheader(f"Top Pick: {top['career_title']} ({top['match_percentage']}% Match)")
        st.write(top["explanation"])

        c_req, c_imp = st.columns(2)
        with c_req:
            st.markdown("**Required Skills:**")
            st.write(", ".join(top["required_skills"]))
        with c_imp:
            st.markdown("**Skills Needing Focus (AI Gap Analysis):**")
            st.write(", ".join(top["skills_to_improve"]))

        st.divider()
        st.subheader("All 10 Ranked Tech Career Options")
        for r in recs:
            with st.expander(f"Rank #{r['rank']}: {r['career_title']} — {r['match_percentage']}% Match"):
                st.write(r["explanation"])
                st.markdown(f"**Required:** {', '.join(r['required_skills'])}")
                st.markdown(f"**Improve:** {', '.join(r['skills_to_improve'])}")
                st.markdown("**Suggested Projects:**")
                for proj in r["suggested_projects"]:
                    st.write(f"- {proj}")


# ==================== PAGE 3: Roadmaps & Catalog ====================
elif selected_page == "🗺️ Roadmaps & Catalog":
    st.title("🗺️ Comprehensive 3-Tier Career Roadmaps")
    st.write("Explore structured Beginner, Intermediate, and Advanced learning milestones for any tech career track.")

    career_choice = st.selectbox("Select a Career Track", list(CAREER_PROFILES.keys()))
    cdata = CAREER_PROFILES[career_choice]

    st.subheader(f"{cdata['title']} — {cdata['category']}")
    st.write(cdata["description"])

    col_l, col_t = st.columns(2)
    col_l.markdown(f"**Key Languages:** {', '.join(cdata['roadmap']['important_languages'])}")
    col_t.markdown(f"**Recommended Tools:** {', '.join(cdata['roadmap']['recommended_tools'])}")

    tab_beg, tab_int, tab_adv = st.tabs(["🌱 Beginner Tier", "🚀 Intermediate Tier", "🏆 Advanced Tier"])

    with tab_beg:
        b = cdata["roadmap"]["beginner"]
        st.markdown(f"**Estimated Duration:** {b['estimated_time']}")
        st.markdown("**Key Milestones:**")
        for m in b["milestones"]:
            st.write(f"✓ {m}")
        st.markdown("**Objectives:**")
        for o in b["key_objectives"]:
            st.write(f"- {o}")

    with tab_int:
        i = cdata["roadmap"]["intermediate"]
        st.markdown(f"**Estimated Duration:** {i['estimated_time']}")
        st.markdown("**Key Milestones:**")
        for m in i["milestones"]:
            st.write(f"✓ {m}")
        st.markdown("**Objectives:**")
        for o in i["key_objectives"]:
            st.write(f"- {o}")

    with tab_adv:
        a = cdata["roadmap"]["advanced"]
        st.markdown(f"**Estimated Duration:** {a['estimated_time']}")
        st.markdown("**Key Milestones:**")
        for m in a["milestones"]:
            st.write(f"✓ {m}")
        st.markdown("**Objectives:**")
        for o in a["key_objectives"]:
            st.write(f"- {o}")

    st.divider()
    st.subheader("Practical Real-World Projects")
    for p in cdata["roadmap"]["practical_projects"]:
        st.markdown(f"**{p['title']}**: {p['desc']}")


# ==================== PAGE 4: Admin Analytics ====================
elif selected_page == "📊 Admin Analytics":
    st.title("📊 Platform Administration & Analytics")
    db = get_db()

    total_students = db.query(User).filter(User.role == "student").count()
    total_assessments = db.query(AssessmentHistory).count()

    c1, c2, c3 = st.columns(3)
    c1.metric("Registered Students", total_students)
    c2.metric("Total Assessments", total_assessments)
    c3.metric("Platform Status", "Online (Healthy)")

    st.subheader("Student Directory")
    students = db.query(User).filter(User.role == "student").all()
    s_list = []
    for s in students:
        p = s.profile
        latest = db.query(AssessmentHistory).filter(AssessmentHistory.user_id == s.id).order_by(AssessmentHistory.completed_at.desc()).first()
        s_list.append({
            "Name": s.full_name,
            "Email": s.email,
            "Education": p.education_level if p else "N/A",
            "Year": p.current_year if p else "N/A",
            "Top Recommended Career": latest.top_career if latest else "Not Assessed"
        })
    st.dataframe(pd.DataFrame(s_list), use_container_width=True)
    db.close()
