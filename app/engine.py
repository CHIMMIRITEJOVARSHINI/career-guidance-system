"""
AI Career Recommendation Engine.
Combines rule-based weighted multi-criteria scoring with cosine similarity vector matching (ML-ready).
Analyzes student technical skills, domain interests, and personality traits to recommend suitable career paths.
"""

from typing import Dict, List, Any, Tuple
import numpy as np


# ==================== Career Knowledge Base ====================

CAREER_PROFILES: Dict[str, Dict[str, Any]] = {
    "AI Engineer": {
        "title": "AI Engineer",
        "category": "Artificial Intelligence & ML",
        "description": "Designs and builds intelligent systems, neural networks, and generative AI agents that solve complex problems.",
        "tech_weights": {"python": 5, "java": 3, "c_programming": 3, "sql": 3, "html_css": 1, "javascript": 2, "data_analysis": 4},
        "interest_weights": {"artificial_intelligence": 5, "data_science": 4, "software_development": 4, "cloud_computing": 3, "cybersecurity": 1, "web_development": 2, "networking": 2},
        "personality_weights": {"problem_solving": 5, "logical_thinking": 5, "creativity": 4, "teamwork": 3, "communication": 3, "leadership": 3},
        "required_skills": ["Python", "Machine Learning / Deep Learning", "PyTorch / TensorFlow", "Vector Databases", "Prompt Engineering", "Data Analysis", "REST APIs"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 - 4 Months",
                "milestones": [
                    "Master Python fundamentals (OOP, NumPy, Pandas, Scipy)",
                    "Understand Linear Algebra, Calculus, and Probability for AI",
                    "Learn Classic Machine Learning (Regression, Classification, Decision Trees)"
                ],
                "key_objectives": ["Write clean Python code", "Perform EDA on Kaggle datasets", "Build first Scikit-learn model"]
            },
            "intermediate": {
                "estimated_time": "4 - 6 Months",
                "milestones": [
                    "Deep Learning with PyTorch or TensorFlow (CNNs, RNNs, Transformers)",
                    "Natural Language Processing (Hugging Face, Tokenizers, Embeddings)",
                    "Fine-tuning Open-Source LLMs and Prompt Engineering",
                    "Vector Databases (Pinecone, ChromaDB, Milvus) & RAG Architecture"
                ],
                "key_objectives": ["Build custom RAG pipeline", "Deploy multi-modal generative agents", "Optimize model inference"]
            },
            "advanced": {
                "estimated_time": "6 - 12 Months",
                "milestones": [
                    "AI Agent Swarms & Tool-Calling Architectures (LangGraph, AutoGen)",
                    "Distributed Model Training & GPU Acceleration (CUDA, Ray)",
                    "MLOps & LLMOps (vLLM, Ollama, Triton Inference Server, MLflow)",
                    "AI Ethics, Safety Alignment (RLHF, DPO), and Guardrails"
                ],
                "key_objectives": ["Scale LLM serving clusters", "Publish AI benchmarks", "Build enterprise-grade AI applications"]
            },
            "important_languages": ["Python", "C++", "SQL", "Bash"],
            "recommended_tools": ["PyTorch", "Hugging Face", "LangChain/LangGraph", "ChromaDB", "Docker", "Weights & Biases", "vLLM"],
            "practical_projects": [
                {"title": "Autonomous Research Assistant", "desc": "An agent that crawls academic papers, synthesizes citations, and writes comprehensive digests."},
                {"title": "Multi-Modal AI Healthcare Diagnostician", "desc": "Analyzes medical imaging (CNN) combined with clinical patient notes (Transformer) to assist doctors."},
                {"title": "Enterprise Knowledge Base RAG Assistant", "desc": "Retrieval-Augmented Generation chatbot with semantic search, re-ranking, and citation tracking."}
            ],
            "learning_resources": [
                {"name": "DeepLearning.AI Specializations", "url": "https://www.deeplearning.ai/"},
                {"name": "Fast.ai Practical Deep Learning", "url": "https://course.fast.ai/"},
                {"name": "Hugging Face NLP Course", "url": "https://huggingface.co/learn"}
            ]
        }
    },
    "Data Scientist": {
        "title": "Data Scientist",
        "category": "Data & Analytics",
        "description": "Extracts actionable insights from structured and unstructured data using advanced statistics, predictive modeling, and storytelling.",
        "tech_weights": {"python": 5, "java": 2, "c_programming": 1, "sql": 5, "html_css": 1, "javascript": 2, "data_analysis": 5},
        "interest_weights": {"data_science": 5, "artificial_intelligence": 4, "software_development": 3, "cloud_computing": 2, "web_development": 2, "cybersecurity": 1, "networking": 1},
        "personality_weights": {"logical_thinking": 5, "problem_solving": 5, "communication": 4, "creativity": 4, "teamwork": 3, "leadership": 3},
        "required_skills": ["Python / R", "SQL & Relational Databases", "Data Analysis & Statistics", "Machine Learning", "Data Visualization (Tableau, Seaborn)", "Hypothesis Testing"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 Months",
                "milestones": [
                    "Data wrangling with Pandas, NumPy, and SQL queries",
                    "Descriptive & Inferential Statistics (Distributions, P-values, A/B Testing)",
                    "Exploratory Data Analysis (EDA) and storytelling with Matplotlib/Seaborn"
                ],
                "key_objectives": ["Write complex SQL joins and window functions", "Clean messy real-world datasets", "Create business insight reports"]
            },
            "intermediate": {
                "estimated_time": "5 Months",
                "milestones": [
                    "Predictive modeling with Scikit-learn (Random Forest, XGBoost, LightGBM)",
                    "Feature Engineering, Dimensionality Reduction (PCA, t-SNE)",
                    "Interactive dashboards using Streamlit, Plotly, or Power BI",
                    "Time Series Analysis & Forecasting (ARIMA, Prophet)"
                ],
                "key_objectives": ["Compete in Kaggle competitions", "Deploy interactive ML web apps", "Present data stories to stakeholders"]
            },
            "advanced": {
                "estimated_time": "6 - 9 Months",
                "milestones": [
                    "Big Data processing with PySpark and Snowflake/BigQuery",
                    "Causal Inference and Quasi-Experimental Design",
                    "MLOps pipelines and Model Monitoring (drift detection, Prometheus)",
                    "Executive communication and strategic data leadership"
                ],
                "key_objectives": ["Manage petabyte-scale data lakes", "Lead company-wide A/B experimentation frameworks"]
            },
            "important_languages": ["Python", "SQL", "R", "Julia"],
            "recommended_tools": ["Jupyter Lab", "Pandas", "Scikit-Learn", "PostgreSQL", "Snowflake", "Power BI / Tableau", "MLflow"],
            "practical_projects": [
                {"title": "Customer Churn & Lifetime Value Predictor", "desc": "Uses survival analysis and tree-based ensembles to predict churn and optimize retention budgets."},
                {"title": "Algorithmic Real-Estate Pricing Engine", "desc": "Spatial data analysis and regression modeling predicting property valuations from geospatial metrics."},
                {"title": "E-Commerce Recommendation System", "desc": "Collaborative filtering and matrix factorization engine delivering personalized product feeds."}
            ],
            "learning_resources": [
                {"name": "StatQuest with Josh Starmer", "url": "https://statquest.org/"},
                {"name": "Kaggle Learn Micro-Courses", "url": "https://www.kaggle.com/learn"},
                {"name": "Harvard CS109 Data Science", "url": "https://cs109.github.io/"}
            ]
        }
    },
    "Machine Learning Engineer": {
        "title": "Machine Learning Engineer",
        "category": "Artificial Intelligence & ML",
        "description": "Bridges the gap between data science and production software, designing high-throughput ML pipelines and scalable model deployments.",
        "tech_weights": {"python": 5, "java": 4, "c_programming": 3, "sql": 4, "html_css": 1, "javascript": 2, "data_analysis": 4},
        "interest_weights": {"artificial_intelligence": 5, "data_science": 5, "software_development": 5, "cloud_computing": 4, "cybersecurity": 2, "web_development": 2, "networking": 2},
        "personality_weights": {"problem_solving": 5, "logical_thinking": 5, "teamwork": 4, "creativity": 3, "leadership": 3, "communication": 3},
        "required_skills": ["Python", "C++ / Java", "PyTorch / TensorFlow", "MLOps & CI/CD for ML", "Docker & Kubernetes", "Cloud Platforms (AWS/GCP/Azure)", "Data Structures & Algorithms"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 - 4 Months",
                "milestones": [
                    "Solidify Data Structures & Algorithms in Python and C++",
                    "Understand core ML algorithms from mathematical foundation",
                    "Learn REST API creation with FastAPI to serve models"
                ],
                "key_objectives": ["Implement ML algorithms from scratch", "Containerize a simple inference server"]
            },
            "intermediate": {
                "estimated_time": "5 Months",
                "milestones": [
                    "Containerization with Docker and orchestration with Kubernetes",
                    "Feature Stores (Feast) and Data Versioning (DVC)",
                    "Model tracking and lifecycle management using MLflow / Kubeflow",
                    "Asynchronous batch processing and queueing (Celery, Kafka)"
                ],
                "key_objectives": ["Build end-to-end continuous training CI/CD pipeline", "Deploy low-latency gRPC inference APIs"]
            },
            "advanced": {
                "estimated_time": "6 - 12 Months",
                "milestones": [
                    "Quantization, Pruning, and TensorRT compilation for ultra-low latency",
                    "Distributed training across multi-node GPU clusters (DeepSpeed, Megatron)",
                    "Edge ML deployment (ONNX, TFLite, CoreML)",
                    "Real-time drift detection and automated model rollback"
                ],
                "key_objectives": ["Deploy LLMs on edge devices", "Architect resilient multi-region ML platforms"]
            },
            "important_languages": ["Python", "C++", "Java", "Go"],
            "recommended_tools": ["FastAPI", "Docker", "Kubernetes", "MLflow", "Triton", "Kafka", "DVC", "AWS SageMaker"],
            "practical_projects": [
                {"title": "Real-Time Fraud Detection Pipeline", "desc": "High-throughput streaming ML system processing 10,000 transactions/sec using Kafka and PyTorch."},
                {"title": "Automated Defect Detection on Edge Cameras", "desc": "Lightweight quantized computer vision model running at 60 FPS on edge hardware."},
                {"title": "Full-Lifecycle MLOps Platform", "desc": "End-to-end automated platform with automated data ingestion, drift alerts, and canary deployments."}
            ],
            "learning_resources": [
                {"name": "Made With ML (Goku Mohandas)", "url": "https://madewithml.com/"},
                {"name": "Full Stack Deep Learning", "url": "https://fullstackdeeplearning.com/"},
                {"name": "MLOps Zoomcamp", "url": "https://github.com/DataTalksClub/mlops-zoomcamp"}
            ]
        }
    },
    "Web Developer": {
        "title": "Web Developer",
        "category": "Web & App Engineering",
        "description": "Constructs modern, performant, and responsive web applications spanning user interfaces, backend APIs, and real-time features.",
        "tech_weights": {"html_css": 5, "javascript": 5, "python": 4, "sql": 4, "java": 3, "c_programming": 1, "data_analysis": 2},
        "interest_weights": {"web_development": 5, "software_development": 4, "cloud_computing": 3, "artificial_intelligence": 2, "cybersecurity": 2, "data_science": 2, "networking": 3},
        "personality_weights": {"creativity": 5, "problem_solving": 4, "teamwork": 4, "communication": 4, "logical_thinking": 3, "leadership": 3},
        "required_skills": ["HTML5 & Modern CSS (Tailwind)", "JavaScript / TypeScript", "React / Next.js / Vue", "Node.js / Python / FastAPI", "SQL / NoSQL Databases", "REST / GraphQL APIs", "Git & CI/CD"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 Months",
                "milestones": [
                    "Semantic HTML5, CSS3, Flexbox, CSS Grid, and Responsive Web Design",
                    "Modern JavaScript (ES6+, DOM manipulation, Async/Await, Fetch API)",
                    "Version control with Git & GitHub workflows"
                ],
                "key_objectives": ["Build 3 fully responsive multi-page web applications", "Host projects on Vercel / GitHub Pages"]
            },
            "intermediate": {
                "estimated_time": "4 Months",
                "milestones": [
                    "Frontend frameworks: React, Next.js, State Management (Zustand/Redux)",
                    "Backend web development with FastAPI / Node.js Express",
                    "Relational databases (PostgreSQL/SQLite) with ORMs (SQLAlchemy, Prisma)",
                    "User authentication (JWT, OAuth2, Session management)"
                ],
                "key_objectives": ["Develop full-stack CRUD applications", "Implement role-based access control and secure API auth"]
            },
            "advanced": {
                "estimated_time": "5 - 8 Months",
                "milestones": [
                    "Server-Side Rendering (SSR), Static Site Generation (SSG), Edge Functions",
                    "Real-time communication using WebSockets and WebRTC",
                    "Performance optimization (Core Web Vitals, code splitting, CDN caching)",
                    "Testing suites (Jest, Playwright, Cypress) and automated CI/CD"
                ],
                "key_objectives": ["Build high-concurrency real-time collaboration tools", "Achieve 95+ Google Lighthouse scores"]
            },
            "important_languages": ["JavaScript", "TypeScript", "HTML/CSS", "Python", "SQL"],
            "recommended_tools": ["React/Next.js", "Tailwind CSS", "FastAPI / Node.js", "PostgreSQL", "Docker", "Vite", "Postman"],
            "practical_projects": [
                {"title": "Real-Time Collaborative Code Editor", "desc": "Google Docs-style live collaborative code environment powered by WebSockets and Monaco Editor."},
                {"title": "SaaS Subscription Platform", "desc": "Full-stack SaaS app featuring Stripe billing, team workspaces, invite links, and analytics."},
                {"title": "Interactive Learning Portal", "desc": "Interactive LMS with video streaming, quiz scoring, progress dashboards, and certificates."}
            ],
            "learning_resources": [
                {"name": "The Odin Project", "url": "https://www.theodinproject.com/"},
                {"name": "MDN Web Docs", "url": "https://developer.mozilla.org/"},
                {"name": "Full Stack Open (University of Helsinki)", "url": "https://fullstackopen.com/"}
            ]
        }
    },
    "Software Engineer": {
        "title": "Software Engineer",
        "category": "Core Software Engineering",
        "description": "Architects resilient, high-performance software systems, microservices, and enterprise applications applying rigorous software engineering principles.",
        "tech_weights": {"java": 5, "python": 4, "c_programming": 4, "sql": 4, "javascript": 3, "html_css": 2, "data_analysis": 3},
        "interest_weights": {"software_development": 5, "cloud_computing": 4, "web_development": 3, "artificial_intelligence": 3, "cybersecurity": 3, "networking": 3, "data_science": 2},
        "personality_weights": {"problem_solving": 5, "logical_thinking": 5, "teamwork": 4, "communication": 4, "leadership": 3, "creativity": 3},
        "required_skills": ["Object-Oriented Programming (Java/Python/C++)", "Data Structures & Algorithms", "System Design & Microservices", "Relational & Distributed Databases", "Design Patterns", "Unit & Integration Testing"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 - 4 Months",
                "milestones": [
                    "Master core OOP languages (Java, C++, or Python)",
                    "Data Structures: Arrays, LinkedLists, Stacks, Queues, Trees, Graphs, Hash Maps",
                    "Clean code principles, SOLID concepts, and design patterns"
                ],
                "key_objectives": ["Solve 150+ LeetCode problems", "Write test-driven, modular console and desktop applications"]
            },
            "intermediate": {
                "estimated_time": "5 Months",
                "milestones": [
                    "Backend architecture: Spring Boot, FastAPI, or .NET Core",
                    "Database schema design, transactions (ACID), indexes, query optimization",
                    "RESTful and gRPC API design with Swagger / OpenAPI standards",
                    "Automated testing (JUnit, PyTest) and CI/CD pipelines"
                ],
                "key_objectives": ["Design multi-tiered enterprise backend", "Containerize services with Docker"]
            },
            "advanced": {
                "estimated_time": "6 - 12 Months",
                "milestones": [
                    "Distributed System Design (CAP theorem, Partitioning, Sharding, Caching)",
                    "Message Brokers (Apache Kafka, RabbitMQ) and Event-Driven Architectures",
                    "Observability (OpenTelemetry, Grafana, Jaeger, distributed tracing)",
                    "High availability, fault tolerance, and zero-downtime blue/green deployments"
                ],
                "key_objectives": ["Architect systems capable of millions of requests per day", "Lead code reviews and engineering RFCs"]
            },
            "important_languages": ["Java", "Python", "C++", "Go", "SQL"],
            "recommended_tools": ["IntelliJ IDEA / VS Code", "Git", "Docker", "PostgreSQL", "Redis", "Kafka", "Maven/Gradle"],
            "practical_projects": [
                {"title": "High-Throughput Order Matching Engine", "desc": "Low-latency in-memory financial order book matching buy and sell orders in sub-millisecond time."},
                {"title": "Distributed Key-Value Store", "desc": "Raft-consensus distributed store supporting replication, leader election, and snapshotting."},
                {"title": "Microservices Ride-Sharing Backend", "desc": "Scalable architecture handling driver matching, real-time GPS tracking, and trip estimation."}
            ],
            "learning_resources": [
                {"name": "Designing Data-Intensive Applications (Book)", "url": "https://dataintensive.net/"},
                {"name": "NeetCode DSA Roadmap", "url": "https://neetcode.io/"},
                {"name": "System Design Primer (GitHub)", "url": "https://github.com/donnemartin/system-design-primer"}
            ]
        }
    },
    "Cybersecurity Analyst": {
        "title": "Cybersecurity Analyst",
        "category": "Security & Infrastructure",
        "description": "Protects networks, applications, and sensitive assets against threats, conduct vulnerability assessments, and orchestrates incident response.",
        "tech_weights": {"c_programming": 4, "python": 4, "networking": 5, "sql": 3, "javascript": 2, "java": 2, "html_css": 2, "data_analysis": 3},
        "interest_weights": {"cybersecurity": 5, "networking": 5, "software_development": 3, "cloud_computing": 3, "artificial_intelligence": 2, "data_science": 2, "web_development": 2},
        "personality_weights": {"logical_thinking": 5, "problem_solving": 5, "communication": 4, "teamwork": 3, "leadership": 3, "creativity": 3},
        "required_skills": ["Network Protocols (TCP/IP, DNS, SSL/TLS)", "Operating System Internals (Linux/Windows)", "Vulnerability Assessment & Penetration Testing", "Security Operations (SIEM, Splunk, Wireshark)", "Cryptography Fundamentals", "Scripting for Security Automation"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 Months",
                "milestones": [
                    "Computer Networking fundamentals (OSI Model, Subnetting, TCP/UDP, Firewalls)",
                    "Linux command line administration, permissions, and bash scripting",
                    "Basic security concepts (CIA Triad, symmetric/asymmetric encryption, hashing)"
                ],
                "key_objectives": ["Capture packets in Wireshark", "Set up secure Linux bastion servers"]
            },
            "intermediate": {
                "estimated_time": "5 Months",
                "milestones": [
                    "Web application security (OWASP Top 10 vulnerabilities, SQLi, XSS, CSRF)",
                    "Hands-on labs on TryHackMe, HackTheBox, or OverTheWire",
                    "Security Information & Event Management (SIEM) tools like Splunk and Wazuh",
                    "Digital Forensics and Incident Response (DFIR) procedures"
                ],
                "key_objectives": ["Conduct ethical web penetration testing", "Analyze malware logs and attack vectors"]
            },
            "advanced": {
                "estimated_time": "6 - 10 Months",
                "milestones": [
                    "Cloud Security (AWS IAM, GuardDuty, Zero Trust Architecture)",
                    "Threat Intelligence, reverse engineering, and exploit development",
                    "Compliance and governance (ISO 27001, SOC 2, NIST Framework)",
                    "Automated Security Orchestration, Automation, and Response (SOAR)"
                ],
                "key_objectives": ["Build defensive SOC monitoring platforms", "Attain certifications (CompTIA Security+, CEH, CISSP)"]
            },
            "important_languages": ["Python", "Bash", "C", "SQL", "PowerShell"],
            "recommended_tools": ["Wireshark", "Nmap", "Burp Suite", "Metasploit", "Splunk", "Kali Linux", "Snort"],
            "practical_projects": [
                {"title": "Automated Network Vulnerability Scanner", "desc": "Python tool scanning subnet ranges, probing open ports, identifying CVEs, and producing PDF security audits."},
                {"title": "Custom Intrusion Detection System (IDS)", "desc": "Inspects packet payloads in real-time, flagging port scans, SYN floods, and malicious signatures."},
                {"title": "Simulated SOC Incident Response Lab", "desc": "Virtual enterprise network running Wazuh SIEM to detect and isolate simulated ransomware attacks."}
            ],
            "learning_resources": [
                {"name": "TryHackMe Security Pathways", "url": "https://tryhackme.com/"},
                {"name": "PortSwigger Web Security Academy", "url": "https://portswigger.net/web-security"},
                {"name": "Professor Messer Security+ Training", "url": "https://www.professormesser.com/"}
            ]
        }
    },
    "Cloud Engineer": {
        "title": "Cloud Engineer",
        "category": "Cloud & Infrastructure",
        "description": "Designs, provisions, and manages cloud infrastructure, ensuring elasticity, high availability, cost efficiency, and automated failover.",
        "tech_weights": {"python": 4, "sql": 3, "c_programming": 2, "java": 3, "networking": 4, "html_css": 1, "javascript": 2, "data_analysis": 2},
        "interest_weights": {"cloud_computing": 5, "networking": 4, "software_development": 4, "cybersecurity": 3, "web_development": 2, "data_science": 2, "artificial_intelligence": 3},
        "personality_weights": {"problem_solving": 5, "logical_thinking": 4, "teamwork": 4, "leadership": 3, "communication": 3, "creativity": 3},
        "required_skills": ["AWS / Azure / GCP", "Infrastructure as Code (Terraform, CloudFormation)", "Linux System Administration", "Networking & VPC Configuration", "Docker & Kubernetes", "Cloud Security & Identity (IAM)"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 Months",
                "milestones": [
                    "Cloud computing fundamentals (IaaS, PaaS, SaaS, Public vs Private)",
                    "Linux server configuration, SSH, and Bash automation",
                    "Core cloud services: Compute (EC2), Storage (S3), Networking (VPC, Security Groups)"
                ],
                "key_objectives": ["Deploy a multi-tier web server on AWS/GCP", "Configure DNS, SSL certificates, and static hosting"]
            },
            "intermediate": {
                "estimated_time": "5 Months",
                "milestones": [
                    "Infrastructure as Code (IaC) with Terraform: state files, modules, providers",
                    "Serverless computing (AWS Lambda, API Gateway, DynamoDB)",
                    "Container orchestration with Amazon ECS or Google Kubernetes Engine (GKE)",
                    "Database migration and managed relational databases (RDS, Aurora)"
                ],
                "key_objectives": ["Automate entire cloud environments with a single Terraform apply", "Implement autoscaling policies"]
            },
            "advanced": {
                "estimated_time": "6 - 10 Months",
                "milestones": [
                    "Multi-cloud and Hybrid-cloud architectures",
                    "FinOps & Cloud Cost Optimization strategies",
                    "Disaster Recovery (RTO/RPO) & Multi-Region Active-Active deployment",
                    "Enterprise Landing Zones, Organizations, and automated compliance"
                ],
                "key_objectives": ["Architect cross-region failover infrastructure", "Attain AWS Solutions Architect / GCP Cloud Architect certs"]
            },
            "important_languages": ["Python", "Bash", "HCL (Terraform)", "YAML", "Go"],
            "recommended_tools": ["AWS Console/CLI", "Terraform", "Docker", "Kubernetes", "Ansible", "CloudWatch", "Vault"],
            "practical_projects": [
                {"title": "Automated Multi-Tier VPC with Terraform", "desc": "Deploys public/private subnets, NAT gateways, auto-scaling groups, and load balancers declaratively."},
                {"title": "Serverless Event-Driven Processing System", "desc": "Processes millions of image uploads via S3 triggers, Lambda transformations, and DynamoDB cataloging."},
                {"title": "Cross-Region Disaster Recovery Automation", "desc": "Automated snapshot replication, DNS route failover, and health monitoring across global regions."}
            ],
            "learning_resources": [
                {"name": "Learn Cantrill AWS Courses", "url": "https://learn.cantrill.io/"},
                {"name": "AWS Skill Builder Free Tier", "url": "https://explore.skillbuilder.aws/"},
                {"name": "KodeKloud DevOps & Cloud Training", "url": "https://kodekloud.com/"}
            ]
        }
    },
    "Data Analyst": {
        "title": "Data Analyst",
        "category": "Data & Analytics",
        "description": "Translates complex business data into clear visual dashboards, actionable reports, and quantitative metrics that drive business decisions.",
        "tech_weights": {"sql": 5, "data_analysis": 5, "python": 4, "html_css": 2, "javascript": 2, "java": 1, "c_programming": 1},
        "interest_weights": {"data_science": 5, "web_development": 3, "artificial_intelligence": 3, "software_development": 2, "cloud_computing": 2, "cybersecurity": 1, "networking": 1},
        "personality_weights": {"communication": 5, "logical_thinking": 4, "problem_solving": 4, "creativity": 4, "teamwork": 4, "leadership": 3},
        "required_skills": ["SQL (Advanced Aggregations, CTEs, Window Functions)", "Data Visualization (Tableau, Power BI)", "Python (Pandas, Plotly)", "Excel (Pivot Tables, Power Query)", "Business Acumen & Storytelling", "Statistical Reporting"],
        "roadmap": {
            "beginner": {
                "estimated_time": "2 - 3 Months",
                "milestones": [
                    "Advanced Microsoft Excel: VLOOKUP/XLOOKUP, Pivot Tables, Formulas, Data Cleaning",
                    "Relational Database fundamentals and SQL queries (SELECT, JOIN, GROUP BY, HAVING)",
                    "Data visualization principles and chart selection guidelines"
                ],
                "key_objectives": ["Deliver clean tabular dashboards", "Query multi-table business databases in SQL"]
            },
            "intermediate": {
                "estimated_time": "3 - 4 Months",
                "milestones": [
                    "Interactive BI Tools: Power BI (DAX, Power Query) or Tableau (LOD Expressions)",
                    "Python for Data Analysis (Pandas, NumPy, Seaborn, Matplotlib)",
                    "Designing KPI scorecards and executive performance summaries",
                    "Cohort analysis, funnel drop-off analysis, and customer segmentation"
                ],
                "key_objectives": ["Build full executive dashboards in Power BI/Tableau", "Automate weekly report generation with Python"]
            },
            "advanced": {
                "estimated_time": "4 - 6 Months",
                "milestones": [
                    "Cloud Data Warehousing: Google BigQuery, Snowflake, Amazon Redshift",
                    "Data Modeling & Normalization (Star schema, Snowflake schema, dbt transformations)",
                    "A/B testing analysis and conversion rate optimization metrics",
                    "Executive presentation and data-driven product strategy"
                ],
                "key_objectives": ["Model enterprise data marts with dbt", "Present analytical findings directly to C-suite executives"]
            },
            "important_languages": ["SQL", "Python", "DAX", "R"],
            "recommended_tools": ["Power BI", "Tableau", "PostgreSQL", "Excel", "Snowflake", "dbt", "Jupyter Notebooks"],
            "practical_projects": [
                {"title": "Executive Sales & Revenue KPI Dashboard", "desc": "Power BI dashboard tracking revenue, churn, regional margins, and product profitability in real time."},
                {"title": "Customer Retention & Cohort Analysis", "desc": "SQL and Python pipeline analyzing monthly customer signup cohorts to pinpoint drop-off catalysts."},
                {"title": "Marketing Attribution Modeling Tool", "desc": "Compares first-touch, last-touch, and multi-touch advertising conversion attribution models."}
            ],
            "learning_resources": [
                {"name": "Alex The Analyst Data Bootcamp", "url": "https://www.youtube.com/@AlexTheAnalyst"},
                {"name": "SQLBolt Interactive Lessons", "url": "https://sqlbolt.com/"},
                {"name": "Maven Analytics Learning Center", "url": "https://www.mavenanalytics.io/"}
            ]
        }
    },
    "UI/UX Designer": {
        "title": "UI/UX Designer",
        "category": "Design & Product",
        "description": "Crafts intuitive, delightful, and human-centered digital experiences, wireframes, prototypes, and accessible design systems.",
        "tech_weights": {"html_css": 5, "javascript": 4, "python": 1, "sql": 1, "java": 1, "c_programming": 1, "data_analysis": 3},
        "interest_weights": {"web_development": 5, "software_development": 3, "artificial_intelligence": 3, "data_science": 2, "cloud_computing": 1, "cybersecurity": 1, "networking": 1},
        "personality_weights": {"creativity": 5, "communication": 5, "problem_solving": 4, "teamwork": 4, "logical_thinking": 3, "leadership": 3},
        "required_skills": ["Figma & FigJam", "User Research & Usability Testing", "Wireframing & High-Fidelity Prototyping", "Design Systems & Component Libraries", "Information Architecture", "HTML5 & Tailwind CSS Fundamentals", "WCAG Accessibility Standards"],
        "roadmap": {
            "beginner": {
                "estimated_time": "2 - 3 Months",
                "milestones": [
                    "Design fundamentals: Typography, Color Theory, Visual Hierarchy, Spacing, Grids",
                    "Master Figma: Auto-layout, components, variants, variables, responsive constraints",
                    "Conduct qualitative user interviews and create user personas and journey maps"
                ],
                "key_objectives": ["Build high-fidelity prototypes in Figma", "Assemble a personal design case study"]
            },
            "intermediate": {
                "estimated_time": "4 Months",
                "milestones": [
                    "Building scalable Design Systems: tokens, atomic design, multi-brand themes",
                    "Usability testing, heuristic evaluations, and user feedback synthesis",
                    "Micro-interactions and advanced animation in Figma / Principle",
                    "Basic front-end understanding (HTML/CSS/Tailwind) for seamless developer handoff"
                ],
                "key_objectives": ["Design a 30+ screen mobile and web application with design tokens", "Run usability tests with 5+ real users"]
            },
            "advanced": {
                "estimated_time": "5 - 8 Months",
                "milestones": [
                    "Accessibility (WCAG 2.2 AA/AAA) auditing and inclusive design practices",
                    "Product strategy, metric-driven UX (Google HEART framework, UX KPIs)",
                    "Design Ops: Component tokens sync with GitHub, Storybook collaboration",
                    "AI-driven design workflows and multimodal interface prototyping"
                ],
                "key_objectives": ["Publish a design system token library synced to React Storybook", "Lead cross-functional product discovery"]
            },
            "important_languages": ["HTML5/CSS3", "JavaScript/TypeScript", "SVG"],
            "recommended_tools": ["Figma", "FigJam", "Miro", "Storybook", "Maze", "Notion", "Tailwind CSS"],
            "practical_projects": [
                {"title": "Fintech Mobile Banking App Overhaul", "desc": "End-to-end UX case study redesigning personal budgeting, money transfers, and savings pots."},
                {"title": "Accessible Enterprise Design System", "desc": "Comprehensive component library with dark/light themes, WCAG AA compliance, and tokens."},
                {"title": "Healthcare Telemedicine Patient Portal", "desc": "Web and tablet interface enabling senior patients to book visits, review lab results, and video chat."}
            ],
            "learning_resources": [
                {"name": "Nielsen Norman Group UX Research", "url": "https://www.nngroup.com/"},
                {"name": "Refactoring UI (Book)", "url": "https://www.refactoringui.com/"},
                {"name": "Figma YouTube Tutorials", "url": "https://www.youtube.com/@Figma"}
            ]
        }
    },
    "DevOps Engineer": {
        "title": "DevOps Engineer",
        "category": "Cloud & Infrastructure",
        "description": "Automates software delivery pipelines, manages containerized infrastructure, and enhances developer velocity and system reliability.",
        "tech_weights": {"python": 4, "c_programming": 2, "networking": 4, "sql": 3, "java": 3, "html_css": 1, "javascript": 2, "data_analysis": 2},
        "interest_weights": {"cloud_computing": 5, "software_development": 4, "cybersecurity": 4, "networking": 4, "web_development": 2, "artificial_intelligence": 2, "data_science": 2},
        "personality_weights": {"problem_solving": 5, "logical_thinking": 4, "teamwork": 4, "leadership": 4, "communication": 3, "creativity": 3},
        "required_skills": ["Linux / Shell Scripting", "CI/CD Pipelines (GitHub Actions, GitLab CI)", "Docker & Containerization", "Kubernetes Orchestration", "Infrastructure as Code (Terraform, Ansible)", "Monitoring & Observability (Prometheus, Grafana)", "Cloud Providers (AWS/GCP)"],
        "roadmap": {
            "beginner": {
                "estimated_time": "3 Months",
                "milestones": [
                    "Linux administration, storage, processes, systemd services, networking",
                    "Bash scripting and automation",
                    "Git workflows: branching strategies, PR reviews, merge conflicts",
                    "Docker containerization: Dockerfile best practices, multi-stage builds, compose"
                ],
                "key_objectives": ["Containerize multi-container web stacks", "Automate maintenance tasks with Bash scripts"]
            },
            "intermediate": {
                "estimated_time": "5 Months",
                "milestones": [
                    "CI/CD automation: GitHub Actions, automated test execution, Docker image publishing",
                    "Kubernetes fundamentals: Pods, Deployments, Services, Ingress, ConfigMaps, Secrets",
                    "Infrastructure as Code with Terraform and configuration management with Ansible",
                    "Observability: Setting up Prometheus metrics collection and Grafana dashboards"
                ],
                "key_objectives": ["Build zero-downtime CI/CD deployment pipeline to Kubernetes", "Create alert rules for CPU/Memory spikes"]
            },
            "advanced": {
                "estimated_time": "6 - 10 Months",
                "milestones": [
                    "GitOps workflows with ArgoCD or Flux",
                    "Service Mesh architecture (Istio, Linkerd) for traffic routing and mTLS",
                    "Site Reliability Engineering (SRE): SLI/SLO/SLA definitions and error budgets",
                    "Chaos Engineering (Chaos Mesh, Gremlin) and automated disaster resilience"
                ],
                "key_objectives": ["Implement GitOps continuous delivery to multi-cluster Kubernetes", "Attain CKA (Certified Kubernetes Administrator)"]
            },
            "important_languages": ["Bash", "Python", "Go", "YAML", "HCL"],
            "recommended_tools": ["Docker", "Kubernetes", "GitHub Actions", "Terraform", "Prometheus", "Grafana", "ArgoCD", "Helm"],
            "practical_projects": [
                {"title": "Automated End-to-End GitOps CI/CD Pipeline", "desc": "GitHub Actions automatically builds, scans for vulnerabilities, tests, and deploys to Kubernetes via ArgoCD."},
                {"title": "Production Kubernetes Cluster with Helm & Ingress", "desc": "Configured with cert-manager SSL, Traefik ingress, Horizontal Pod Autoscaling, and network policies."},
                {"title": "Observability & Alerting Stack", "desc": "Full Prometheus, Alertmanager, Grafana, and Loki logging stack sending real-time Slack/Discord alerts."}
            ],
            "learning_resources": [
                {"name": "DevOps Roadmap (roadmap.sh)", "url": "https://roadmap.sh/devops"},
                {"name": "TechWorld with Nana (YouTube)", "url": "https://www.youtube.com/@TechWorldwithNana"},
                {"name": "The DevOps Handbook (Book)", "url": "https://itrevolution.com/book/the-devops-handbook/"}
            ]
        }
    }
}


# ==================== Recommendation Engine Class ====================

class RecommendationEngine:
    """
    Intelligent Career Recommendation Engine.
    Combines rule-based weighted evaluation and cosine-similarity vector analysis.
    """

    def __init__(self):
        self.profiles = CAREER_PROFILES
        # Canonical order of dimensions for vector generation
        self.tech_dims = ["python", "java", "c_programming", "sql", "html_css", "javascript", "data_analysis"]
        self.interest_dims = ["artificial_intelligence", "web_development", "cybersecurity", "data_science", "software_development", "cloud_computing", "networking"]
        self.personality_dims = ["problem_solving", "creativity", "logical_thinking", "communication", "teamwork", "leadership"]

    def _build_student_vector(self, tech: Dict[str, int], interests: Dict[str, int], personality: Dict[str, int]) -> np.ndarray:
        """Constructs a normalized feature vector for the student."""
        vec = []
        for d in self.tech_dims:
            vec.append(float(tech.get(d, 1)))
        for d in self.interest_dims:
            vec.append(float(interests.get(d, 1)))
        for d in self.personality_dims:
            vec.append(float(personality.get(d, 1)))
        return np.array(vec, dtype=float)

    def _build_career_vector(self, career_data: Dict[str, Any]) -> np.ndarray:
        """Constructs a target feature vector for a career archetype."""
        vec = []
        for d in self.tech_dims:
            vec.append(float(career_data["tech_weights"].get(d, 1)))
        for d in self.interest_dims:
            vec.append(float(career_data["interest_weights"].get(d, 1)))
        for d in self.personality_dims:
            vec.append(float(career_data["personality_weights"].get(d, 1)))
        return np.array(vec, dtype=float)

    def _calculate_cosine_similarity(self, v1: np.ndarray, v2: np.ndarray) -> float:
        """Calculates cosine similarity between two vectors (returns 0.0 - 1.0)."""
        dot = np.dot(v1, v2)
        norm1 = np.linalg.norm(v1)
        norm2 = np.linalg.norm(v2)
        if norm1 == 0 or norm2 == 0:
            return 0.5
        sim = dot / (norm1 * norm2)
        # Clip to [0, 1]
        return float(np.clip(sim, 0.0, 1.0))

    def _calculate_weighted_rule_score(
        self,
        career_data: Dict[str, Any],
        tech: Dict[str, int],
        interests: Dict[str, int],
        personality: Dict[str, int]
    ) -> float:
        """
        Calculates rule-based weighted score normalized to 0.0 - 100.0.
        Component weights:
          - Technical Skills: 40%
          - Interests: 35%
          - Personality: 25%
        """
        # Tech score
        tech_score = 0.0
        tech_max = 0.0
        for k, weight in career_data["tech_weights"].items():
            user_val = tech.get(k, 1)  # 1 to 5
            tech_score += user_val * weight
            tech_max += 5 * weight

        tech_ratio = (tech_score / tech_max) if tech_max > 0 else 0.5

        # Interest score
        interest_score = 0.0
        interest_max = 0.0
        for k, weight in career_data["interest_weights"].items():
            user_val = interests.get(k, 1)  # 1 to 5
            interest_score += user_val * weight
            interest_max += 5 * weight

        interest_ratio = (interest_score / interest_max) if interest_max > 0 else 0.5

        # Personality score
        pers_score = 0.0
        pers_max = 0.0
        for k, weight in career_data["personality_weights"].items():
            user_val = personality.get(k, 1)  # 1 to 5
            pers_score += user_val * weight
            pers_max += 5 * weight

        pers_ratio = (pers_score / pers_max) if pers_max > 0 else 0.5

        # Weighted combination
        final_percentage = (tech_ratio * 40.0) + (interest_ratio * 35.0) + (pers_ratio * 25.0)
        return final_percentage

    def _analyze_skill_gaps(
        self,
        career_data: Dict[str, Any],
        tech: Dict[str, int]
    ) -> Tuple[List[str], List[str]]:
        """
        Identifies strengths and skills needing improvement for this career.
        Threshold: career weight >= 3 implies this skill is required.
        If user rating is <= 2, it is flagged as needing improvement.
        """
        skills_to_improve = []
        matching_strengths = []

        dim_names = {
            "python": "Python Programming",
            "java": "Java Development",
            "c_programming": "C/C++ Programming",
            "sql": "SQL & Relational Databases",
            "html_css": "HTML & CSS Styling",
            "javascript": "JavaScript & Web Scripts",
            "data_analysis": "Data Analysis & Statistics",
            "networking": "Computer Networking & Protocols"
        }

        for dim, weight in career_data["tech_weights"].items():
            user_score = tech.get(dim, 1)
            name = dim_names.get(dim, dim.replace("_", " ").title())
            if weight >= 3:
                if user_score <= 2:
                    skills_to_improve.append(f"{name} (Current level: {user_score}/5)")
                elif user_score >= 4:
                    matching_strengths.append(name)

        if not skills_to_improve:
            skills_to_improve.append("Advanced system architecture & production deployment experience")

        return matching_strengths, skills_to_improve

    def _generate_explanation(
        self,
        career_title: str,
        match_percentage: float,
        matching_strengths: List[str],
        interests: Dict[str, int],
        personality: Dict[str, int]
    ) -> str:
        """Generates dynamic personalized justification for why this career fits the student."""
        # Find top student traits
        top_interests = sorted(interests.items(), key=lambda x: x[1], reverse=True)
        top_personality = sorted(personality.items(), key=lambda x: x[1], reverse=True)

        fav_interest = top_interests[0][0].replace("_", " ").title() if top_interests else "Technology"
        top_trait = top_personality[0][0].replace("_", " ").title() if top_personality else "Problem Solving"

        strength_str = ", ".join(matching_strengths[:2]) if matching_strengths else "analytical problem-solving aptitude"

        if match_percentage >= 85:
            fit_tier = "exceptional fit"
            desc = "Your technical baseline and intrinsic interests are heavily synchronized with this domain."
        elif match_percentage >= 70:
            fit_tier = "strong match"
            desc = "You demonstrate natural aptitude and motivation; bridging a few core skill gaps will propel you to excellence."
        elif match_percentage >= 55:
            fit_tier = "viable career pathway"
            desc = "With focused effort along the recommended roadmap, you can transition smoothly into this role."
        else:
            fit_tier = "alternative career option"
            desc = "This pathway requires deliberate skill development across core competencies."

        return (
            f"At a {match_percentage:.1f}% match, {career_title} is an {fit_tier} for you. "
            f"Your proficiency in {strength_str} combined with your active interest in {fav_interest} "
            f"and strong {top_trait} makes this role a natural career destination. {desc}"
        )

    def recommend(
        self,
        tech: Dict[str, int],
        interests: Dict[str, int],
        personality: Dict[str, int]
    ) -> List[Dict[str, Any]]:
        """
        Runs recommendation algorithm over all 10 careers, ranks them,
        and returns enriched objects with roadmaps, skill gaps, and projects.
        """
        student_vec = self._build_student_vector(tech, interests, personality)
        results = []

        for title, career_data in self.profiles.items():
            career_vec = self._build_career_vector(career_data)

            # 1. Weighted Rule Score (0 - 100)
            rule_score = self._calculate_weighted_rule_score(career_data, tech, interests, personality)

            # 2. Cosine Vector Similarity (0 - 1) -> scaled to 0 - 100
            cosine_sim = self._calculate_cosine_similarity(student_vec, career_vec)
            cosine_score = cosine_sim * 100.0

            # 3. Hybrid Blend (65% rule-based + 35% vector similarity)
            blended_match = (rule_score * 0.65) + (cosine_score * 0.35)
            # Round and clamp between 25.0% and 99.0%
            match_percentage = round(float(np.clip(blended_match, 25.0, 99.0)), 1)

            # Gaps and strengths
            matching_strengths, skills_to_improve = self._analyze_skill_gaps(career_data, tech)

            # Explanation
            explanation = self._generate_explanation(
                title,
                match_percentage,
                matching_strengths,
                interests,
                personality
            )

            # Suggested projects
            suggested_projects = [p["title"] + ": " + p["desc"] for p in career_data["roadmap"]["practical_projects"]]

            results.append({
                "career_title": title,
                "category": career_data["category"],
                "match_percentage": match_percentage,
                "explanation": explanation,
                "required_skills": career_data["required_skills"],
                "skills_to_improve": skills_to_improve,
                "roadmap": career_data["roadmap"],
                "suggested_projects": suggested_projects,
                "rule_score": round(rule_score, 1),
                "vector_score": round(cosine_score, 1)
            })

        # Rank from highest to lowest match percentage
        results.sort(key=lambda x: x["match_percentage"], reverse=True)

        # Assign ranks 1 to 10
        for idx, item in enumerate(results, start=1):
            item["rank"] = idx

        return results


# Global singleton instance
recommendation_engine = RecommendationEngine()
