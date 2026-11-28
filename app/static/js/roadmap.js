/**
 * Career Catalog and Comprehensive 3-Tier Roadmap Viewer.
 */

const Roadmap = {
  currentCareerData: null,

  async init() {
    this.bindEvents();
  },

  bindEvents() {
    // Tier tab switching inside modal
    document.querySelectorAll(".tier-tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".tier-tab-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const tier = btn.getAttribute("data-tier");
        this.renderTierContent(tier);
      });
    });
  },

  async loadCatalog() {
    try {
      const careers = await API.getCareers();
      const grid = document.getElementById("careers-catalog-grid");
      if (!grid) return;

      grid.innerHTML = careers.map((c) => `
        <div class="card" style="display: flex; flex-direction: column;">
          <div style="font-size: 0.8rem; color: var(--secondary-light); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px;">
            ${c.category}
          </div>
          <h3 style="font-size: 1.35rem; color: #fff; margin-bottom: 8px;">${c.career_title}</h3>
          <p style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 16px; flex: 1;">
            ${c.description}
          </p>

          <div style="margin-bottom: 16px;">
            <div style="font-size: 0.75rem; color: var(--text-muted); margin-bottom: 6px; font-weight: 600;">LANGUAGES & TOOLS:</div>
            <div class="skills-chip-list">
              ${c.important_languages.map((l) => `<span class="skill-chip">${l}</span>`).join("")}
              ${c.recommended_tools.slice(0, 3).map((t) => `<span class="skill-chip">${t}</span>`).join("")}
            </div>
          </div>

          <button class="btn btn-primary btn-sm" onclick="Roadmap.openCareerModal('${c.career_title}')">
            View 3-Tier Learning Roadmap
          </button>
        </div>
      `).join("");
    } catch (err) {
      console.error("Error loading career catalog:", err);
    }
  },

  async openCareerModal(careerTitle) {
    try {
      showToast("Loading career roadmap...", "info");
      const data = await API.getCareerRoadmap(careerTitle);
      this.currentCareerData = data;

      const titleEl = document.getElementById("roadmap-modal-title");
      const catEl = document.getElementById("roadmap-modal-category");
      const descEl = document.getElementById("roadmap-modal-desc");
      const langsEl = document.getElementById("roadmap-modal-languages");
      const toolsEl = document.getElementById("roadmap-modal-tools");
      const projectsEl = document.getElementById("roadmap-modal-projects");
      const resourcesEl = document.getElementById("roadmap-modal-resources");

      if (titleEl) titleEl.textContent = data.title;
      if (catEl) catEl.textContent = data.category;
      if (descEl) descEl.textContent = data.description;

      const r = data.roadmap;
      if (langsEl) {
        langsEl.innerHTML = r.important_languages.map((l) => `<span class="skill-chip">${l}</span>`).join("");
      }
      if (toolsEl) {
        toolsEl.innerHTML = r.recommended_tools.map((t) => `<span class="skill-chip">${t}</span>`).join("");
      }

      // Default to beginner tier
      document.querySelectorAll(".tier-tab-btn").forEach((b) => b.classList.remove("active"));
      const firstTab = document.querySelector(".tier-tab-btn[data-tier='beginner']");
      if (firstTab) firstTab.classList.add("active");
      this.renderTierContent("beginner");

      // Render Projects
      if (projectsEl) {
        projectsEl.innerHTML = r.practical_projects.map((p) => `
          <div style="background: rgba(15,23,42,0.6); padding: 14px; border-radius: var(--radius-sm); border: 1px solid var(--border-color); margin-bottom: 10px;">
            <strong style="color: var(--secondary-light); display: block; margin-bottom: 4px;">${p.title}</strong>
            <p style="font-size: 0.88rem; color: var(--text-secondary); margin: 0;">${p.desc}</p>
          </div>
        `).join("");
      }

      // Render Resources
      if (resourcesEl) {
        resourcesEl.innerHTML = r.learning_resources.map((res) => `
          <a href="${res.url}" target="_blank" rel="noopener noreferrer" 
             style="display: inline-flex; align-items: center; gap: 6px; background: rgba(79,70,229,0.15); border: 1px solid rgba(99,102,241,0.3); color: #a5b4fc; text-decoration: none; padding: 6px 12px; border-radius: var(--radius-sm); font-size: 0.82rem; margin: 4px;">
            🔗 ${res.name}
          </a>
        `).join("");
      }

      Auth.openModal("roadmap-modal");
    } catch (err) {
      showToast(err.message, "error");
    }
  },

  renderTierContent(tierKey) {
    if (!this.currentCareerData || !this.currentCareerData.roadmap) return;
    const tierData = this.currentCareerData.roadmap[tierKey];
    if (!tierData) return;

    const contentBox = document.getElementById("roadmap-tier-content");
    if (!contentBox) return;

    contentBox.innerHTML = `
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
        <h4 style="color: #fff; font-size: 1.1rem; text-transform: capitalize;">${tierKey} Track Milestones</h4>
        <span style="font-size: 0.82rem; background: rgba(6,182,212,0.15); color: var(--secondary-light); padding: 4px 10px; border-radius: var(--radius-full); font-weight: 600;">
          ⏱️ Est. Duration: ${tierData.estimated_time}
        </span>
      </div>

      <div class="milestones-timeline">
        ${tierData.milestones.map((m) => `
          <div class="milestone-item">
            <div class="milestone-check">✓</div>
            <div style="font-size: 0.92rem; color: var(--text-primary);">${m}</div>
          </div>
        `).join("")}
      </div>

      <div style="margin-top: 16px; background: rgba(15,23,42,0.4); padding: 12px; border-radius: var(--radius-sm); border-left: 3px solid var(--primary-light);">
        <strong style="font-size: 0.85rem; color: var(--primary-light); display: block; margin-bottom: 4px;">Key Mastery Objectives:</strong>
        <ul style="padding-left: 20px; font-size: 0.86rem; color: var(--text-secondary);">
          ${tierData.key_objectives.map((obj) => `<li>${obj}</li>`).join("")}
        </ul>
      </div>
    `;
  }
};
