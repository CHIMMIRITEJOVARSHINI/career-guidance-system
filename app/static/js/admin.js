/**
 * Admin Dashboard & System Analytics Module.
 */

const Admin = {
  careerDoughnutChart: null,
  skillsBarChart: null,

  async init() {
    this.bindEvents();
  },

  bindEvents() {
    const studentSearch = document.getElementById("admin-student-search");
    if (studentSearch) {
      studentSearch.addEventListener("input", (e) => {
        const query = e.target.value.toLowerCase();
        document.querySelectorAll("#admin-students-tbody tr").forEach((row) => {
          const text = row.textContent.toLowerCase();
          row.style.display = text.includes(query) ? "" : "none";
        });
      });
    }
  },

  async load() {
    const user = API.getCurrentUser();
    if (!user || user.role !== "admin") {
      showToast("Admin credentials required to view this area.", "error");
      App.showView("dashboard");
      return;
    }

    try {
      showToast("Loading platform analytics...", "info");
      const [stats, students] = await Promise.all([
        API.getAdminStats(),
        API.getAdminStudents()
      ]);

      this.renderKPIs(stats);
      this.renderPopularCareersChart(stats.popular_careers);
      this.renderSkillsBarChart(stats.skill_averages);
      this.renderActivityStream(stats.recent_student_activity);
      this.renderStudentsTable(students);
    } catch (err) {
      showToast(err.message, "error");
    }
  },

  renderKPIs(stats) {
    const topCareer = stats.popular_careers && stats.popular_careers.length > 0 
      ? `${stats.popular_careers[0].career} (${stats.popular_careers[0].percentage}%)` 
      : "N/A";

    const setVal = (id, val) => {
      const el = document.getElementById(id);
      if (el) el.textContent = val;
    };

    setVal("admin-kpi-students", stats.total_registered_students);
    setVal("admin-kpi-assessments", stats.total_assessments);
    setVal("admin-kpi-popular", topCareer);
    setVal("admin-kpi-status", "100% Operational");
  },

  renderPopularCareersChart(popularData) {
    const canvas = document.getElementById("admin-career-pie-chart");
    if (!canvas) return;

    if (this.careerDoughnutChart) {
      this.careerDoughnutChart.destroy();
    }

    const labels = popularData.map((d) => d.career);
    const counts = popularData.map((d) => d.count);
    const colors = [
      "#4f46e5", "#06b6d4", "#10b981", "#f59e0b", "#ec4899",
      "#8b5cf6", "#3b82f6", "#14b8a6", "#f97316", "#64748b"
    ];

    const ctx = canvas.getContext("2d");
    this.careerDoughnutChart = new Chart(ctx, {
      type: "doughnut",
      data: {
        labels: labels,
        datasets: [{
          data: counts,
          backgroundColor: colors.slice(0, counts.length),
          borderColor: "#0f172a",
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: "right",
            labels: { color: "#cbd5e1", boxWidth: 14, font: { size: 11 } }
          }
        }
      }
    });
  },

  renderSkillsBarChart(skillAverages) {
    const canvas = document.getElementById("admin-skills-bar-chart");
    if (!canvas) return;

    if (this.skillsBarChart) {
      this.skillsBarChart.destroy();
    }

    const labels = Object.keys(skillAverages).map((k) => k.replace(/_/g, " ").toUpperCase());
    const values = Object.values(skillAverages);

    const ctx = canvas.getContext("2d");
    this.skillsBarChart = new Chart(ctx, {
      type: "bar",
      data: {
        labels: labels,
        datasets: [{
          label: "Average Student Skill Score (1.0 - 5.0)",
          data: values,
          backgroundColor: "rgba(99, 102, 241, 0.75)",
          borderColor: "#6366f1",
          borderRadius: 6,
          borderWidth: 1
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          y: {
            min: 0,
            max: 5,
            grid: { color: "rgba(255, 255, 255, 0.08)" },
            ticks: { color: "#94a3b8", stepSize: 1 }
          },
          x: {
            grid: { display: false },
            ticks: { color: "#94a3b8", font: { size: 10 } }
          }
        },
        plugins: {
          legend: {
            labels: { color: "#cbd5e1" }
          }
        }
      }
    });
  },

  renderActivityStream(activities) {
    const cont = document.getElementById("admin-activity-stream");
    if (!cont) return;

    if (!activities || activities.length === 0) {
      cont.innerHTML = `<p style="color: var(--text-muted); font-size: 0.9rem;">No student activity recorded yet.</p>`;
      return;
    }

    cont.innerHTML = activities.map((act) => `
      <div style="display: flex; align-items: flex-start; gap: 12px; padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.05);">
        <div style="width: 32px; height: 32px; border-radius: 50%; background: rgba(79,70,229,0.2); color: var(--primary-light); display: flex; align-items: center; justify-content: center; font-size: 0.9rem; flex-shrink: 0;">
          🎓
        </div>
        <div style="flex: 1;">
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <strong style="color: #fff; font-size: 0.92rem;">${act.student_name}</strong>
            <span style="font-size: 0.75rem; color: var(--text-muted);">${act.timestamp}</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-secondary); margin: 2px 0 0;">${act.details}</p>
        </div>
      </div>
    `).join("");
  },

  renderStudentsTable(students) {
    const tbody = document.getElementById("admin-students-tbody");
    if (!tbody) return;

    if (!students || students.length === 0) {
      tbody.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--text-muted);">No students registered yet.</td></tr>`;
      return;
    }

    tbody.innerHTML = students.map((s) => `
      <tr>
        <td>
          <strong style="color: #fff; display: block;">${s.full_name}</strong>
          <span style="font-size: 0.78rem; color: var(--text-muted);">${s.email}</span>
        </td>
        <td>
          <div>${s.field_of_study}</div>
          <span style="font-size: 0.78rem; color: var(--text-secondary);">${s.current_year} &bull; ${s.education}</span>
        </td>
        <td>
          <span class="rank-badge rank-other">${s.total_assessments} Taken</span>
        </td>
        <td>
          <strong style="color: var(--secondary-light);">${s.top_recommended_career}</strong>
          ${s.top_match_percentage ? `<span style="font-size: 0.78rem; color: var(--text-muted);"> (${s.top_match_percentage}%)</span>` : ""}
        </td>
        <td style="font-size: 0.85rem; color: var(--text-secondary);">
          ${s.last_active}
        </td>
      </tr>
    `).join("");
  }
};
