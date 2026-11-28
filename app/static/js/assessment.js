/**
 * Career Assessment Interactive Wizard and Results Presenter.
 */

const Assessment = {
  currentStep: 1,
  totalSteps: 5,
  state: {
    personal_details: {
      full_name: "",
      age: 21,
      education: "Bachelor of Technology",
      current_year: "3rd Year",
      strengths: "Analytical reasoning, Fast learner",
      weaknesses: "Public speaking",
      career_preferences: "High-growth software & AI engineering"
    },
    technical_skills: {
      python: 3,
      java: 3,
      c_programming: 3,
      sql: 3,
      html_css: 3,
      javascript: 3,
      data_analysis: 3
    },
    interests: {
      artificial_intelligence: 4,
      web_development: 4,
      cybersecurity: 3,
      data_science: 4,
      software_development: 4,
      cloud_computing: 3,
      networking: 3
    },
    personality: {
      problem_solving: 4,
      creativity: 4,
      logical_thinking: 4,
      communication: 4,
      teamwork: 4,
      leadership: 3
    }
  },

  latestRecommendations: [],

  init() {
    this.bindEvents();
    this.initRatingScales();
  },

  bindEvents() {
    // Next / Prev step buttons
    document.querySelectorAll("[data-step-next]").forEach((btn) => {
      btn.addEventListener("click", () => this.nextStep());
    });

    document.querySelectorAll("[data-step-prev]").forEach((btn) => {
      btn.addEventListener("click", () => this.prevStep());
    });

    // Step node clicks
    document.querySelectorAll(".step-node").forEach((node) => {
      node.addEventListener("click", () => {
        const targetStep = parseInt(node.getAttribute("data-step"));
        if (targetStep < this.currentStep || this.validateStep(this.currentStep)) {
          this.goToStep(targetStep);
        }
      });
    });

    // Final assessment submit button
    const submitBtn = document.getElementById("submit-assessment-btn");
    if (submitBtn) {
      submitBtn.addEventListener("click", () => this.handleSubmit());
    }

    // Print / Download report button
    const printBtn = document.getElementById("print-report-btn");
    if (printBtn) {
      printBtn.addEventListener("click", () => window.print());
    }
  },

  initRatingScales() {
    // Setup interactive rating buttons
    document.querySelectorAll(".rating-scale-group").forEach((group) => {
      const category = group.getAttribute("data-cat"); // technical_skills, interests, personality
      const dimension = group.getAttribute("data-dim");
      const defaultValue = this.state[category]?.[dimension] || 3;

      const items = group.querySelectorAll(".rating-item");
      items.forEach((item) => {
        const val = parseInt(item.getAttribute("data-val"));
        if (val === defaultValue) {
          item.classList.add("selected");
        }

        item.addEventListener("click", () => {
          items.forEach((i) => i.classList.remove("selected"));
          item.classList.add("selected");
          if (this.state[category]) {
            this.state[category][dimension] = val;
          }
        });
      });
    });
  },

  syncPersonalForm() {
    const user = API.getCurrentUser();
    if (user) {
      const p = user.profile || {};
      const setVal = (id, val) => {
        const el = document.getElementById(id);
        if (el && !el.value) el.value = val || "";
      };
      setVal("asst-name", user.full_name);
      setVal("asst-age", p.age || 21);
      setVal("asst-education", p.education_level || "Bachelor of Technology");
      setVal("asst-year", p.current_year || "3rd Year");
      setVal("asst-strengths", p.strengths || "");
      setVal("asst-weaknesses", p.weaknesses || "");
      setVal("asst-preferences", p.career_preferences || "");
    }
  },

  collectPersonalDetails() {
    this.state.personal_details = {
      full_name: document.getElementById("asst-name")?.value.trim() || "Student",
      age: parseInt(document.getElementById("asst-age")?.value) || 21,
      education: document.getElementById("asst-education")?.value || "Bachelor of Technology",
      current_year: document.getElementById("asst-year")?.value || "3rd Year",
      strengths: document.getElementById("asst-strengths")?.value.trim() || "",
      weaknesses: document.getElementById("asst-weaknesses")?.value.trim() || "",
      career_preferences: document.getElementById("asst-preferences")?.value.trim() || ""
    };
  },

  validateStep(step) {
    if (step === 1) {
      this.collectPersonalDetails();
      const { full_name, age, education, current_year } = this.state.personal_details;
      if (!full_name) {
        showToast("Please enter your full name.", "error");
        return false;
      }
      if (!age || age < 15 || age > 80) {
        showToast("Please provide a valid age between 15 and 80.", "error");
        return false;
      }
    }
    return true;
  },

  goToStep(step) {
    if (step < 1 || step > this.totalSteps) return;
    this.currentStep = step;

    // Update wizard steps visibility
    document.querySelectorAll(".wizard-step").forEach((ws) => {
      ws.classList.toggle("active", parseInt(ws.getAttribute("data-step")) === step);
    });

    // Update progress stepper indicators
    document.querySelectorAll(".step-node").forEach((node) => {
      const s = parseInt(node.getAttribute("data-step"));
      node.classList.toggle("active", s === step);
      node.classList.toggle("completed", s < step);
    });

    // Progress bar fill percentage
    const fillPercent = ((step - 1) / (this.totalSteps - 1)) * 100;
    const bar = document.getElementById("progress-fill");
    if (bar) bar.style.width = `${fillPercent}%`;

    // If step 5 (review), render review breakdown
    if (step === 5) {
      this.renderReviewSummary();
    }

    window.scrollTo({ top: 120, behavior: "smooth" });
  },

  nextStep() {
    if (!this.validateStep(this.currentStep)) return;
    this.goToStep(this.currentStep + 1);
  },

  prevStep() {
    this.goToStep(this.currentStep - 1);
  },

  renderReviewSummary() {
    this.collectPersonalDetails();
    const cont = document.getElementById("review-summary-content");
    if (!cont) return;

    const p = this.state.personal_details;
    const formatScores = (obj) => {
      return Object.entries(obj)
        .map(([k, v]) => `<span class="skill-chip">${k.replace(/_/g, " ").toUpperCase()}: <strong>${v}/5</strong></span>`)
        .join(" ");
    };

    cont.innerHTML = `
      <div style="display: flex; flex-direction: column; gap: 16px;">
        <div style="background: rgba(15,23,42,0.6); padding: 16px; border-radius: var(--radius-sm); border: 1px solid var(--border-color);">
          <h4 style="color: var(--secondary-light); margin-bottom: 8px;">Personal Profile Snapshot</h4>
          <p><strong>Name:</strong> ${p.full_name} | <strong>Age:</strong> ${p.age}</p>
          <p><strong>Education:</strong> ${p.current_year}, ${p.education}</p>
          <p><strong>Preferences:</strong> ${p.career_preferences || "General Technology Pathways"}</p>
        </div>

        <div style="background: rgba(15,23,42,0.6); padding: 16px; border-radius: var(--radius-sm); border: 1px solid var(--border-color);">
          <h4 style="color: var(--primary-light); margin-bottom: 8px;">Technical Skills Selected</h4>
          <div class="skills-chip-list">${formatScores(this.state.technical_skills)}</div>
        </div>

        <div style="background: rgba(15,23,42,0.6); padding: 16px; border-radius: var(--radius-sm); border: 1px solid var(--border-color);">
          <h4 style="color: #38bdf8; margin-bottom: 8px;">Domain Interests</h4>
          <div class="skills-chip-list">${formatScores(this.state.interests)}</div>
        </div>

        <div style="background: rgba(15,23,42,0.6); padding: 16px; border-radius: var(--radius-sm); border: 1px solid var(--border-color);">
          <h4 style="color: #a78bfa; margin-bottom: 8px;">Personality & Working Style</h4>
          <div class="skills-chip-list">${formatScores(this.state.personality)}</div>
        </div>
      </div>
    `;
  },

  async handleSubmit() {
    if (!API.getToken()) {
      showToast("Please log in or register to submit your assessment and save your results.", "warning");
      Auth.openModal("login-modal");
      return;
    }

    try {
      this.collectPersonalDetails();
      const submitBtn = document.getElementById("submit-assessment-btn");
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = `Analyzing with AI Engine...`;
      }

      showToast("AI Engine is analyzing your career profile...", "info");

      const recommendations = await API.submitAssessment(this.state);
      this.latestRecommendations = recommendations;

      showToast("Assessment complete! Recommendations ready.", "success");
      this.renderResults(recommendations);
      App.showView("results");
    } catch (err) {
      showToast(err.message, "error");
    } finally {
      const submitBtn = document.getElementById("submit-assessment-btn");
      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.innerHTML = `Generate Career Guidance Recommendations`;
      }
    }
  },

  renderResults(recommendations) {
    if (!recommendations || recommendations.length === 0) return;

    const topRec = recommendations[0];
    const topHero = document.getElementById("top-recommendation-hero");

    if (topHero) {
      topHero.innerHTML = `
        <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 16px; margin-bottom: 16px;">
          <div>
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 6px;">
              <span class="rank-badge rank-1">TOP RECOMMENDATION #1</span>
              <span style="font-size: 0.85rem; color: var(--secondary-light); font-weight: 600;">Optimal Trajectory</span>
            </div>
            <h2 style="font-size: 2.2rem; font-weight: 800; color: #fff;">${topRec.career_title}</h2>
          </div>
          <div style="text-align: right;">
            <div class="match-radial" style="font-size: 2.4rem;">${topRec.match_percentage}%</div>
            <span style="font-size: 0.8rem; color: var(--text-secondary);">Match Confidence</span>
          </div>
        </div>

        <div class="match-bar-container">
          <div class="match-bar-fill" style="width: ${topRec.match_percentage}%;"></div>
        </div>

        <p style="font-size: 1.05rem; color: #cbd5e1; margin-bottom: 24px; line-height: 1.6;">
          ${topRec.explanation}
        </p>

        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-bottom: 24px;">
          <div style="background: rgba(15,23,42,0.6); padding: 18px; border-radius: var(--radius-sm); border: 1px solid var(--border-color);">
            <h4 style="font-size: 0.9rem; color: var(--success); margin-bottom: 8px;">Required Core Skills</h4>
            <div class="skills-chip-list">
              ${topRec.required_skills.map((s) => `<span class="skill-chip">${s}</span>`).join("")}
            </div>
          </div>

          <div style="background: rgba(15,23,42,0.6); padding: 18px; border-radius: var(--radius-sm); border: 1px solid var(--border-color);">
            <h4 style="font-size: 0.9rem; color: #f87171; margin-bottom: 8px;">Target Skills To Strengthen (AI Gap Analysis)</h4>
            <div class="skills-chip-list">
              ${topRec.skills_to_improve.map((s) => `<span class="skill-chip improve">${s}</span>`).join("")}
            </div>
          </div>
        </div>

        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
          <button class="btn btn-primary" onclick="Roadmap.openCareerModal('${topRec.career_title}')">
            Explore 3-Tier Learning Roadmap & Projects
          </button>
        </div>
      `;
    }

    // Render ranked leaderboard
    const listCont = document.getElementById("ranked-careers-grid");
    if (listCont) {
      listCont.innerHTML = recommendations.map((rec) => `
        <div class="rec-card">
          <div class="rec-top-banner">
            <span class="rank-badge ${rec.rank === 1 ? 'rank-1' : rec.rank === 2 ? 'rank-2' : rec.rank === 3 ? 'rank-3' : 'rank-other'}">
              RANK #${rec.rank}
            </span>
            <div class="match-radial">${rec.match_percentage}% Match</div>
          </div>

          <h3 class="rec-title">${rec.career_title}</h3>
          
          <div class="match-bar-container">
            <div class="match-bar-fill" style="width: ${rec.match_percentage}%;"></div>
          </div>

          <p class="rec-explanation">${rec.explanation}</p>

          <div style="margin-top: auto;">
            <div style="font-size: 0.78rem; font-weight: 600; color: var(--text-muted); margin-bottom: 6px;">
              KEY SKILLS:
            </div>
            <div class="skills-chip-list">
              ${rec.required_skills.slice(0, 4).map((s) => `<span class="skill-chip">${s}</span>`).join("")}
              ${rec.required_skills.length > 4 ? `<span class="skill-chip">+${rec.required_skills.length - 4} more</span>` : ""}
            </div>

            <button class="btn btn-secondary btn-sm" style="width: 100%;" onclick="Roadmap.openCareerModal('${rec.career_title}')">
              View Detailed Roadmap & Projects
            </button>
          </div>
        </div>
      `).join("");
    }
  }
};
