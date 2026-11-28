"""
AI Career Guidance System Launcher.
Starts the FastAPI application with Uvicorn on an available port (8000 or 8080).
"""

import sys
import os
import socket
import uvicorn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


def find_available_port(preferred_port=8000):
    for port in [preferred_port, 8080, 8081, 5000, 3000]:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('127.0.0.1', port))
                return port
            except OSError:
                continue
    return preferred_port


if __name__ == "__main__":
    port = int(os.environ.get("PORT", find_available_port(8000)))

    print("=" * 70)
    print("   AI CAREER GUIDANCE SYSTEM - LAUNCHING SERVER")
    print("=" * 70)
    print(f"Web Application UI:    http://127.0.0.1:{port}/")
    print(f"Interactive API Docs:  http://127.0.0.1:{port}/docs")
    print("Streamlit UI (Option): streamlit run app_streamlit.py")
    print("-" * 70)
    print("Demo Credentials:")
    print("  Student: student@example.com / Student@1234")
    print("  Admin:   admin@careerguidance.ai / Admin@1234")
    print("=" * 70)

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=port,
        reload=False
    )
