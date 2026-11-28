/**
 * Student Dashboard Module with Radar Skill Visualization and Assessment History.
 */

const Dashboard = {
  radarChartInstance: null,

  async init() {
    this.bindEvents();
  },

  bindEvents() {
    const retakeBtn = document.getElementById("dashboard-retake-btn");
    if (retakeBtn) {
      retakeBtn.addEventListener("click", () => {
        App.showView("assessment");
        Assessment.goToStep(1);
      });
    }
  },

  async load() {
    const user = API.getCurrentUser();
    if (!user) {
      this.renderGuestBanner();
      return;
    }

    this.renderUserBanner(user);
    await this.loadAssessments();
  },

  renderGuestBanner() {
    const banner = document.getElementById("dashboard-welcome-banner");
    if (banner) {
      banner.innerHTML = `
        <div class="hero-tag">AI-POWERED CAREER ADVISOR</div>
        <h1 class="hero-title">Discover Your Perfect Tech Career Pathway</h1>
        <p class="hero-desc">
          Take a 5-minute interactive AI assessment evaluating your coding skills, technical interests, 
          and problem-solving profile. Receive personalized roadmaps, project suggestions, and skill gap analyses.
        </p>
        <div class="hero-actions">
          <button class="btn btn-primary btn-lg" onclick="App.showView('assessment')">
            Start Free Career Assessment
          </button>
          <button class="btn btn-secondary btn-lg" onclick="Auth.openModal('login-modal')">
            Sign In / Quick Demo
          </button>
        </div>
      `;
    }

    const recsSection = document.getElementById("dashboard-recs-container");
    if (recsSection) recsSection.style.display = "none";

    const histSection = document.getElementById("dashboard-history-container");
    if (histSection) histSection.style.display = "none";
  },

  renderUserBanner(user) {
    const banner = document.getElementById("dashboard-welcome-banner");
    const p = user.profile || {};
    if (banner) {
      banner.innerHTML = `
        <div class="hero-tag">STUDENT DASHBOARD</div>
        <h1 class="hero-title">Welcome back, ${user.full_name}!</h1>
        <p class="hero-desc">
          ${p.field_of_study || "Technology"} &bull; ${p.current_year || "Undergraduate"} &bull; ${p.institution || "Student"}
        </p>
        <div class="hero-actions">
          <button class="btn btn-primary" onclick="App.showView('assessment')">
            Take New Assessment
          </button>
          <button class="btn btn-secondary" onclick="Auth.openModal('profile-modal')">
            Edit Student Profile
          </button>
        </div>
      `;
    }

    const recsSection = document.getElementById("dashboard-recs-container");
    if (recsSection) recsSection.style.display = "block";

    const histSection = document.getElementById("dashboard-history-container");
    if (histSection) histSection.style.display = "block";
  },

  async loadAssessments() {
    try {
      const historyList = await API.getAssessmentHistory();
      const statsGrid = document.getElementById("dashboard-stats-grid");
      const recsGrid = document.getElementById("dashboard-top-recs");
      const historyTable = document.getElementById("dashboard-history-tbody");

      if (!historyList || historyList.length === 0) {
        if (statsGrid) {
          statsGrid.innerHTML = `
            <div class="stat-card" style="grid-column: 1 / -1;">
              <div class="stat-icon">ℹ️</div>
              <div>
                <div class="stat-val" style="font-size: 1.2rem;">No assessments completed yet</div>
                <div class="stat-label">Complete your first assessment to unlock personalized career trajectory matching and skill radar charts.</div>
              </div>
            </div>
          `;
        }
        if (recsGrid) {
          recsGrid.innerHTML = `
            <div style="grid-column: 1 / -1; text-align: center; padding: 40px; background: var(--bg-card); border-radius: var(--radius-md); border: 1px dashed var(--border-color);">
              <p style="color: var(--text-secondary); margin-bottom: 16px;">You haven't generated any career recommendations yet.</p>
              <button class="btn btn-primary" onclick="App.showView('assessment')">Begin Career Assessment Now</button>
            </div>
          `;
        }
        return;
      }

      const latest = historyList[0];

      // Update KPI Stats
      if (statsGrid) {
        statsGrid.innerHTML = `
          <div class="stat-card">
            <div class="stat-icon">🎯</div>
            <div>
              <div class="stat-val">${latest.top_career}</div>
              <div class="stat-label">Top Recommended Career (${latest.top_match_percentage}%)</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📝</div>
            <div>
              <div class="stat-val">${historyList.length}</div>
              <div class="stat-label">Total Assessments Taken</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">⚡</div>
            <div>
              <div class="stat-val">${latest.top_match_percentage}%</div>
              <div class="stat-label">Peak Match Score</div>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon">📅</div>
            <div>
              <div class="stat-val">${new Date(latest.completed_at).toLocaleDateString()}</div>
              <div class="stat-label">Latest Assessment Date</div>
            </div>
          </div>
        `;
      }

      // Fetch detail of the latest assessment to populate dashboard cards & chart
      const latestDetail = await API.getAssessmentDetail(latest.id);

      // Render Radar Chart
      this.renderSkillRadar(latestDetail.responses?.technical || {});

      // Render Top 3 Career Cards
      if (recsGrid && latestDetail.recommendations) {
        const top3 = latestDetail.recommendations.slice(0, 3);
        recsGrid.innerHTML = top3.map((rec) => `
          <div class="rec-card">
            <div class="rec-top-banner">
              <span class="rank-badge ${rec.rank === 1 ? 'rank-1' : rec.rank === 2 ? 'rank-2' : 'rank-3'}">
                RANK #${rec.rank}
              </span>
              <div class="match-radial">${rec.match_percentage}%</div>
            </div>
            <h3 class="rec-title">${rec.career_title}</h3>
            <div class="match-bar-container">
              <div class="match-bar-fill" style="width: ${rec.match_percentage}%;"></div>
            </div>
            <p class="rec-explanation">${rec.explanation}</p>
            <button class="btn btn-secondary btn-sm" style="margin-top: auto;" onclick="Roadmap.openCareerModal('${rec.career_title}')">
              Explore 3-Tier Roadmap
            </button>
          </div>
        `).join("");
      }

      // Render History Table
      if (historyTable) {
        historyTable.innerHTML = historyList.map((h) => `
          <tr>
            <td><strong>#${h.id}</strong></td>
            <td>${new Date(h.completed_at).toLocaleDateString()} ${new Date(h.completed_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}</td>
            <td><strong style="color: #fff;">${h.top_career}</strong></td>
            <td>
              <span class="rank-badge rank-1" style="font-size: 0.72rem;">${h.top_match_percentage}%</span>
            </td>
            <td>
              <button class="btn btn-secondary btn-sm" onclick="Dashboard.viewHistoricalDetail(${h.id})">
                View Full Breakdown
              </button>
            </td>
          </tr>
        `).join("");
      }
    } catch (err) {
      console.error("Dashboard load error:", err);
    }
  },

  renderSkillRadar(techSkills) {
    const canvas = document.getElementById("dashboard-radar-chart");
    if (!canvas) return;

    const labels = ["Python", "Java", "C/C++", "SQL", "HTML/CSS", "JavaScript", "Data Analysis"];
    const keyMap = ["python", "java", "c_programming", "sql", "html_css", "javascript", "data_analysis"];
    const studentData = keyMap.map((k) => techSkills[k] || 3);

    if (this.radarChartInstance) {
      this.radarChartInstance.destroy();
    }

    const ctx = canvas.getContext("2d");
    this.radarChartInstance = new Chart(ctx, {
      type: "radar",
      data: {
        labels: labels,
        datasets: [
          {
            label: "Your Skill Proficiency (1-5)",
            data: studentData,
            backgroundColor: "rgba(99, 102, 241, 0.25)",
            borderColor: "#6366f1",
            pointBackgroundColor: "#4f46e5",
            pointBorderColor: "#fff",
            pointHoverBackgroundColor: "#fff",
            pointHoverBorderColor: "#4f46e5",
            borderWidth: 2
          },
          {
            label: "Industry Benchmark Target",
            data: [4.5, 4.0, 3.5, 4.0, 4.0, 4.0, 4.5],
            backgroundColor: "rgba(6, 182, 212, 0.1)",
            borderColor: "rgba(6, 182, 212, 0.7)",
            borderDash: [5, 5],
            borderWidth: 1.5,
            pointRadius: 2
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          r: {
            angleLines: { color: "rgba(255, 255, 255, 0.1)" },
            grid: { color: "rgba(255, 255, 255, 0.08)" },
            pointLabels: {
              color: "#94a3b8",
              font: { size: 11, weight: 600 }
            },
            ticks: {
              stepSize: 1,
              min: 0,
              max: 5,
              backdropColor: "transparent",
              color: "#64748b"
            }
          }
        },
        plugins: {
          legend: {
            labels: { color: "#cbd5e1", font: { size: 12 } }
          }
        }
      }
    });
  },

  async viewHistoricalDetail(historyId) {
    try {
      showToast("Loading assessment report...", "info");
      const detail = await API.getAssessmentDetail(historyId);
      Assessment.latestRecommendations = detail.recommendations;
      Assessment.renderResults(detail.recommendations);
      App.showView("results");
    } catch (err) {
      showToast(err.message, "error");
    }
  }
};
