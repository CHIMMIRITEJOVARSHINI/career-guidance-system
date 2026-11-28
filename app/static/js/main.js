/**
 * Main application coordinator and view controller.
 */

const App = {
  activeView: "dashboard",

  init() {
    this.bindNavigation();
    Auth.init();
    Dashboard.init();
    Assessment.init();
    Roadmap.init();
    Admin.init();

    // Load initial view
    this.showView("dashboard");
  },

  bindNavigation() {
    // Navigation links with data-view
    document.querySelectorAll("[data-view]").forEach((el) => {
      el.addEventListener("click", (e) => {
        e.preventDefault();
        const targetView = el.getAttribute("data-view");
        this.showView(targetView);

        // Close mobile menu if open
        const navMenu = document.getElementById("nav-menu");
        if (navMenu) navMenu.classList.remove("show");
      });
    });

    // Mobile menu toggle
    const toggleBtn = document.getElementById("mobile-menu-toggle");
    const navMenu = document.getElementById("nav-menu");
    if (toggleBtn && navMenu) {
      toggleBtn.addEventListener("click", () => {
        navMenu.classList.toggle("show");
      });
    }
  },

  showView(viewName) {
    this.activeView = viewName;

    // Toggle active class on view sections
    document.querySelectorAll(".view-section").forEach((sec) => {
      const isTarget = sec.id === `${viewName}-view`;
      sec.classList.toggle("active", isTarget);
    });

    // Toggle active class on nav links
    document.querySelectorAll(".nav-link[data-view]").forEach((link) => {
      link.classList.toggle("active", link.getAttribute("data-view") === viewName);
    });

    // Trigger view-specific data loaders
    if (viewName === "dashboard") {
      Dashboard.load();
    } else if (viewName === "roadmaps") {
      Roadmap.loadCatalog();
    } else if (viewName === "admin") {
      Admin.load();
    } else if (viewName === "assessment") {
      Assessment.syncPersonalForm();
    }

    window.scrollTo({ top: 0, behavior: "smooth" });
  }
};

/**
 * Toast Notification Helper.
 * Types: 'success', 'error', 'info', 'warning'
 */
function showToast(message, type = "info") {
  const container = document.getElementById("toast-container");
  if (!container) return;

  const toast = document.createElement("div");
  toast.className = `toast ${type}`;
  
  const icon = type === "success" ? "✓" : type === "error" ? "✕" : "ℹ";
  toast.innerHTML = `<span>${icon}</span> <span>${message}</span>`;

  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = "0";
    toast.style.transform = "translateX(100%)";
    toast.style.transition = "all 0.3s ease";
    setTimeout(() => toast.remove(), 300);
  }, 4000);
}

// Bootstrap on DOM ready
document.addEventListener("DOMContentLoaded", () => {
  App.init();
});
