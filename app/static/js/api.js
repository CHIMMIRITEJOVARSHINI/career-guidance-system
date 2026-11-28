/**
 * API client module for AI Career Guidance System.
 * Injects JWT Bearer tokens and standardizes error handling.
 */

const API = {
  getToken() {
    return localStorage.getItem("career_ai_token");
  },

  setToken(token) {
    if (token) {
      localStorage.setItem("career_ai_token", token);
    } else {
      localStorage.removeItem("career_ai_token");
    }
  },

  getCurrentUser() {
    const raw = localStorage.getItem("career_ai_user");
    return raw ? JSON.parse(raw) : null;
  },

  setCurrentUser(user) {
    if (user) {
      localStorage.setItem("career_ai_user", JSON.stringify(user));
    } else {
      localStorage.removeItem("career_ai_user");
    }
  },

  async request(endpoint, options = {}) {
    const token = this.getToken();
    const headers = {
      "Content-Type": "application/json",
      ...(options.headers || {})
    };

    if (token) {
      headers["Authorization"] = `Bearer ${token}`;
    }

    try {
      const response = await fetch(endpoint, {
        ...options,
        headers
      });

      if (response.status === 401) {
        // Token expired or invalid
        this.setToken(null);
        this.setCurrentUser(null);
        window.dispatchEvent(new CustomEvent("auth-state-changed"));
        throw new Error("Session expired. Please log in again.");
      }

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        const errorMsg = data.detail || "An error occurred while processing your request.";
        throw new Error(errorMsg);
      }

      return data;
    } catch (err) {
      console.error(`API Error [${endpoint}]:`, err);
      throw err;
    }
  },

  // Auth endpoints
  async login(email, password) {
    return this.request("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password })
    });
  },

  async register(userData) {
    return this.request("/api/auth/register", {
      method: "POST",
      body: JSON.stringify(userData)
    });
  },

  async getMe() {
    return this.request("/api/auth/me");
  },

  async updateProfile(profileData) {
    return this.request("/api/auth/profile", {
      method: "PUT",
      body: JSON.stringify(profileData)
    });
  },

  // Assessment endpoints
  async getQuestions() {
    return this.request("/api/assessment/questions");
  },

  async submitAssessment(payload) {
    return this.request("/api/assessment/submit", {
      method: "POST",
      body: JSON.stringify(payload)
    });
  },

  async getAssessmentHistory() {
    return this.request("/api/assessment/history");
  },

  async getAssessmentDetail(historyId) {
    return this.request(`/api/assessment/history/${historyId}`);
  },

  // Career roadmaps
  async getCareers() {
    return this.request("/api/recommendations/careers");
  },

  async getCareerRoadmap(title) {
    return this.request(`/api/recommendations/career/${encodeURIComponent(title)}`);
  },

  // Admin endpoints
  async getAdminStats() {
    return this.request("/api/admin/stats");
  },

  async getAdminStudents() {
    return this.request("/api/admin/students");
  }
};
