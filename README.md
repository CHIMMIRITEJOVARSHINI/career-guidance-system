# AI Career Guidance System 🚀

An intelligent, modern, responsive full-stack career guidance platform designed to help students discover and pursue optimal technology career paths based on personal backgrounds, technical skills, domain interests, behavioral traits, and working preferences.

---

## 🌟 Key Features

### 1. User Authentication & Profile Management
- Secure user registration and login with **PBKDF2-HMAC-SHA256** password hashing.
- Role-based access control (**Student** and **Administrator**).
- Cryptographically signed URL-safe JWT / Bearer authentication tokens.
- Profile management: education level, current study year, university/institution, strengths, weaknesses, and career preferences.
- Quick One-Click Demo access for immediate demonstration.

### 2. Multi-Step Interactive Career Assessment
A 5-phase responsive wizard covering:
1. **Personal Details & Academics**: Full name, age, educational degree, current year, strengths, weaknesses, work preferences.
2. **Technical Skills Proficiency** (1–5 scale): Python, Java, C/C++ programming, SQL, HTML & CSS, JavaScript, Data analysis.
3. **Domain Interests** (1–5 scale): Artificial Intelligence, Web Development, Cybersecurity, Data Science, Software Development, Cloud Computing, Networking.
4. **Personality & Working Preferences** (1–5 scale): Problem-solving, Creativity, Logical thinking, Communication, Teamwork, Leadership.
5. **Review & AI Execution**: Live snapshot validation before triggering the recommendation engine.

### 3. AI Recommendation & Scoring Engine
- **Hybrid Recommendation Algorithm**:
  - **Domain-Specific Multi-Factor Scoring**: Weighted evaluation allocating 40% to Technical Skills, 35% to Domain Interests, and 25% to Personality & Preferences.
  - **Cosine Similarity Vector Engine (ML-Ready)**: 20-dimensional normalized feature vectors calculating multidimensional geometric alignment against career archetypes.
  - **Skill Gap Detection**: Evaluates student ratings against mandatory industry benchmarks and flags key areas for improvement.
  - **Personalized Justification**: Dynamically generates tailored paragraphs explaining why the student matches each trajectory.
- **Top 10 Supported Career Tracks**:
  1. AI Engineer
  2. Data Scientist
  3. Machine Learning Engineer
  4. Web Developer
  5. Software Engineer
  6. Cybersecurity Analyst
  7. Cloud Engineer
  8. Data Analyst
  9. UI/UX Designer
  10. DevOps Engineer

### 4. Comprehensive 3-Tier Learning Roadmaps
For every recommended career track:
- **Beginner Level**: Milestones, estimated duration, key objectives.
- **Intermediate Level**: Milestones, estimated duration, key objectives.
- **Advanced Level**: Milestones, estimated duration, key objectives.
- **Important Programming Languages** & **Recommended Tools/Frameworks**.
- **Practical Real-World Projects** with detailed functional descriptions.
- **Curated Learning Resources** with direct external reference links.

### 5. Student Dashboard
- Personalized greeting and student profile overview.
- **Skill Proficiency Radar Chart (Chart.js)**: Compares student skills against industry benchmarks.
- **Top 3 Recommended Career Cards** with confidence match percentages and quick roadmap triggers.
- **Assessment History Table**: Allows students to review past evaluation sessions and track score progression.

### 6. Admin Analytics Dashboard
- Key performance metrics: Total Registered Students, Total Assessments Completed, Most Popular Career Match, Engine Health.
- **Popular Career Distribution Chart** (Chart.js Doughnut).
- **Average Student Technical Skill Proficiency Chart** (Chart.js Bar).
- **Live Student Activity Feed**: Real-time stream of registrations and assessments.
- **Registered Students Directory**: Filterable directory with search capabilities.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | Modern Responsive HTML5, CSS3, JavaScript (ES6+), Chart.js 4.4, CSS Glassmorphism |
| **Streamlit Interface** | Optional full-featured Streamlit UI (`app_streamlit.py`) |
| **Backend** | Python 3.14, FastAPI, Uvicorn, RESTful architecture |
| **Database** | SQLite, SQLAlchemy 2.0 ORM |
| **AI / Recommendation** | NumPy, Scikit-Learn vector similarity, Multi-Factor Weighted Scoring |
| **Security** | PBKDF2-HMAC-SHA256 password hashing, HMAC-SHA256 signed access tokens |

---

## 📂 Project Architecture

```
ai-career-guidance-system/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI application setup, static mounting, routers, lifecycle
│   ├── database.py              # SQLAlchemy engine, sessionmaker, Base
│   ├── models.py                # ORM Models (User, StudentProfile, AssessmentQuestion, etc.)
│   ├── schemas.py               # Pydantic request/response schemas
│   ├── auth.py                  # PBKDF2 password hashing & token authentication
│   ├── engine.py                # AI Recommendation Engine (Rule scoring + Cosine similarity)
│   ├── seed_data.py             # Default questions and demo user accounts
│   ├── routers/
│   │   ├── auth_routes.py       # Login, register, profile update, get me
│   │   ├── assessment_routes.py # Questions, submission, history, assessment details
│   │   ├── recommendation_routes.py # Career catalog & 3-tier roadmaps
│   │   └── admin_routes.py      # Admin stats, charts, students directory
│   └── static/
│       ├── css/
│       │   └── style.css        # Responsive glassmorphism styling & animations
│       ├── js/
│       │   ├── api.js           # API client with token injection & error toasts
│       │   ├── auth.js          # User registration, login, modal management
│       │   ├── assessment.js    # Multi-step wizard & dynamic recommendation results
│       │   ├── dashboard.js     # Student dashboard & Radar chart
│       │   ├── roadmap.js       # Career catalog & 3-tier roadmap visualizer
│       │   ├── admin.js         # Admin charts (Doughnut & Bar) & activity feed
│       │   └── main.js          # App router & toast notifications
│       └── index.html           # Single-Page responsive application layout
├── app_streamlit.py             # Optional Streamlit interface
├── tests/
│   ├── __init__.py
│   └── test_recommendation_engine.py # Unit tests for engine, scoring, and auth
├── run.py                       # Server launcher script
├── requirements.txt             # Dependency specification
└── README.md                    # Project documentation
```

---

## ⚡ Quick Start Guide

### 1. Requirements
Ensure Python 3.10+ is installed. All dependencies are standard:
```bash
pip install -r requirements.txt
```

### 2. Launch the Application
Start the unified full-stack application (FastAPI backend + Responsive Web UI):
```bash
python run.py
```
Open your browser and navigate to:
- **Web Application Portal:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Interactive Swagger REST API Docs:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 3. (Optional) Run Streamlit Interface
If you prefer running the Streamlit frontend:
```bash
streamlit run app_streamlit.py
```

---

## 🔑 Pre-Configured Demo Accounts

| Role | Email | Password |
|---|---|---|
| **Demo Student** | `student@example.com` | `Student@1234` |
| **System Administrator** | `admin@careerguidance.ai` | `Admin@1234` |

*(You can also use the one-click demo login buttons directly on the sign-in modal, or register any new student account).*

---

## 🧪 Running Unit Tests

Run the test suite to verify the recommendation algorithm, vector scoring, and security hashing:
```bash
python -m unittest discover -s tests
```

---

## 📄 License
This project is open-source and available under the MIT License.
