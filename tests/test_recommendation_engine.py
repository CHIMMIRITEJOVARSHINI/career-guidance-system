"""
Unit tests for Recommendation Engine, scoring formulas, and auth modules.
"""

import unittest
from app.engine import recommendation_engine
from app.auth import hash_password, verify_password, create_access_token, decode_access_token


class TestRecommendationEngine(unittest.TestCase):

    def test_ai_specialist_profile(self):
        """A student with high Python, AI interest, and problem solving should get AI Engineer or Data Scientist top."""
        tech = {"python": 5, "java": 3, "c_programming": 3, "sql": 4, "html_css": 1, "javascript": 2, "data_analysis": 5}
        interests = {"artificial_intelligence": 5, "data_science": 5, "software_development": 4, "cloud_computing": 3, "cybersecurity": 1, "web_development": 1, "networking": 1}
        personality = {"problem_solving": 5, "creativity": 4, "logical_thinking": 5, "communication": 3, "teamwork": 4, "leadership": 3}

        recs = recommendation_engine.recommend(tech, interests, personality)
        self.assertEqual(len(recs), 10)
        self.assertEqual(recs[0]["rank"], 1)

        top_titles = [recs[0]["career_title"], recs[1]["career_title"]]
        self.assertTrue("AI Engineer" in top_titles or "Data Scientist" in top_titles or "Machine Learning Engineer" in top_titles)
        self.assertGreater(recs[0]["match_percentage"], 75.0)

    def test_web_developer_profile(self):
        """A student passionate about Web Dev, HTML/CSS, and JS should get Web Developer top."""
        tech = {"python": 2, "java": 1, "c_programming": 1, "sql": 3, "html_css": 5, "javascript": 5, "data_analysis": 1}
        interests = {"artificial_intelligence": 1, "data_science": 1, "software_development": 4, "cloud_computing": 2, "cybersecurity": 1, "web_development": 5, "networking": 2}
        personality = {"problem_solving": 4, "creativity": 5, "logical_thinking": 3, "communication": 4, "teamwork": 5, "leadership": 3}

        recs = recommendation_engine.recommend(tech, interests, personality)
        self.assertEqual(len(recs), 10)
        top_title = recs[0]["career_title"]
        self.assertIn(top_title, ["Web Developer", "UI/UX Designer"])

    def test_cybersecurity_profile(self):
        """A student focused on networking, C, and cybersecurity should get Cybersecurity Analyst."""
        tech = {"python": 4, "java": 2, "c_programming": 5, "sql": 3, "html_css": 1, "javascript": 1, "data_analysis": 2}
        interests = {"artificial_intelligence": 1, "data_science": 1, "software_development": 3, "cloud_computing": 3, "cybersecurity": 5, "web_development": 1, "networking": 5}
        personality = {"problem_solving": 5, "creativity": 2, "logical_thinking": 5, "communication": 3, "teamwork": 3, "leadership": 3}

        recs = recommendation_engine.recommend(tech, interests, personality)
        self.assertEqual(recs[0]["career_title"], "Cybersecurity Analyst")

    def test_skill_gap_analysis(self):
        """Checks that low scores in mandatory skills trigger skill gap suggestions."""
        tech = {"python": 1, "java": 1, "c_programming": 1, "sql": 1, "html_css": 1, "javascript": 1, "data_analysis": 1}
        interests = {"artificial_intelligence": 5, "data_science": 5, "software_development": 5, "cloud_computing": 5, "cybersecurity": 5, "web_development": 5, "networking": 5}
        personality = {"problem_solving": 3, "creativity": 3, "logical_thinking": 3, "communication": 3, "teamwork": 3, "leadership": 3}

        recs = recommendation_engine.recommend(tech, interests, personality)
        for r in recs:
            self.assertGreater(len(r["skills_to_improve"]), 0)

    def test_password_hashing(self):
        """Verifies salt-based PBKDF2 hashing security."""
        pw = "SecureTestPassword#2026"
        hashed = hash_password(pw)
        self.assertNotEqual(pw, hashed)
        self.assertTrue(verify_password(pw, hashed))
        self.assertFalse(verify_password("WrongPassword", hashed))

    def test_token_lifecycle(self):
        """Verifies token generation, signing, and decoding."""
        token = create_access_token(user_id=42, role="student")
        payload = decode_access_token(token)
        self.assertEqual(payload["sub"], "42")
        self.assertEqual(payload["role"], "student")


if __name__ == "__main__":
    unittest.main()
