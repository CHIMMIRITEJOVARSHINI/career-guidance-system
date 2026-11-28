/**
 * Authentication and User Session management.
 */

const Auth = {
  init() {
    this.bindEvents();
    this.checkSession();
  },

  bindEvents() {
    // Login form submit
    const loginForm = document.getElementById("login-form");
    if (loginForm) {
      loginForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const email = document.getElementById("login-email").value.trim();
        const password = document.getElementById("login-password").value;
        await this.handleLogin(email, password);
      });
    }

    // Register form submit
    const registerForm = document.getElementById("register-form");
    if (registerForm) {
      registerForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const full_name = document.getElementById("reg-name").value.trim();
        const email = document.getElementById("reg-email").value.trim();
        const password = document.getElementById("reg-password").value;
        const education_level = document.getElementById("reg-education").value;
        const current_year = document.getElementById("reg-year").value;
        const institution = document.getElementById("reg-institution").value.trim();
        const age = parseInt(document.getElementById("reg-age").value) || 20;

        await this.handleRegister({
          full_name,
          email,
          password,
          education_level,
          current_year,
          institution,
          age,
          role: "student"
        });
      });
    }

    // Profile update form submit
    const profileForm = document.getElementById("profile-form");
    if (profileForm) {
      profileForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        await this.handleProfileUpdate();
      });
    }

    // Quick demo buttons
    const demoStudentBtn = document.getElementById("demo-student-btn");
    if (demoStudentBtn) {
      demoStudentBtn.addEventListener("click", () => {
        this.handleLogin("student@example.com", "Student@1234");
      });
    }

    const demoAdminBtn = document.getElementById("demo-admin-btn");
    if (demoAdminBtn) {
      demoAdminBtn.addEventListener("click", () => {
        this.handleLogin("admin@careerguidance.ai", "Admin@1234");
      });
    }

    // Logout button
    const logoutBtn = document.getElementById("nav-logout-btn");
    if (logoutBtn) {
      logoutBtn.addEventListener("click", () => this.logout());
    }

    // Modal triggers
    document.querySelectorAll("[data-modal-open]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        const modalId = btn.getAttribute("data-modal-open");
        this.openModal(modalId);
      });
    });

    document.querySelectorAll(".modal-close, [data-modal-close]").forEach((btn) => {
      btn.addEventListener("click", () => this.closeModals());
    });

    window.addEventListener("auth-state-changed", () => this.updateUI());
  },

  async checkSession() {
    const token = API.getToken();
    if (!token) {
      this.updateUI();
      return;
    }

    try {
      const user = await API.getMe();
      API.setCurrentUser(user);
      this.updateUI();
    } catch (err) {
      this.logout(false);
    }
  },

  async handleLogin(email, password) {
    try {
      showToast("Authenticating...", "info");
      const res = await API.login(email, password);
      API.setToken(res.access_token);
      API.setCurrentUser(res.user);
      this.closeModals();
      showToast(`Welcome back, ${res.user.full_name}!`, "success");
      this.updateUI();

      if (res.user.role === "admin") {
        App.showView("admin");
      } else {
        App.showView("dashboard");
      }
    } catch (err) {
      showToast(err.message, "error");
    }
  },

  async handleRegister(data) {
    try {
      showToast("Creating your account...", "info");
      const res = await API.register(data);
      API.setToken(res.access_token);
      API.setCurrentUser(res.user);
      this.closeModals();
      showToast("Account successfully registered! Let's take your first assessment.", "success");
      this.updateUI();
      App.showView("assessment");
    } catch (err) {
      showToast(err.message, "error");
    }
  },

  async handleProfileUpdate() {
    try {
      const full_name = document.getElementById("profile-name").value.trim();
      const age = parseInt(document.getElementById("profile-age").value) || 20;
      const education_level = document.getElementById("profile-education").value;
      const current_year = document.getElementById("profile-year").value;
      const institution = document.getElementById("profile-institution").value.trim();
      const field_of_study = document.getElementById("profile-field").value.trim();
      const bio = document.getElementById("profile-bio").value.trim();
      const strengths = document.getElementById("profile-strengths").value.trim();
      const weaknesses = document.getElementById("profile-weaknesses").value.trim();
      const career_preferences = document.getElementById("profile-preferences").value.trim();

      const updated = await API.updateProfile({
        full_name,
        age,
        education_level,
        current_year,
        institution,
        field_of_study,
        bio,
        strengths,
        weaknesses,
        career_preferences
      });

      // Refresh current user
      const user = await API.getMe();
      API.setCurrentUser(user);
      this.closeModals();
      showToast("Profile updated successfully!", "success");
      this.updateUI();
      Dashboard.load();
    } catch (err) {
      showToast(err.message, "error");
    }
  },

  logout(notify = true) {
    API.setToken(null);
    API.setCurrentUser(null);
    this.updateUI();
    if (notify) showToast("Logged out successfully.", "info");
    App.showView("dashboard");
  },

  updateUI() {
    const user = API.getCurrentUser();
    const guestActions = document.getElementById("guest-nav-actions");
    const userActions = document.getElementById("user-nav-actions");
    const userNameSpan = document.getElementById("user-display-name");
    const userRoleChip = document.getElementById("user-role-chip");
    const adminNavLink = document.getElementById("nav-admin-link");

    if (user) {
      if (guestActions) guestActions.style.display = "none";
      if (userActions) userActions.style.display = "flex";
      if (userNameSpan) userNameSpan.textContent = user.full_name;

      if (userRoleChip) {
        userRoleChip.textContent = user.role.toUpperCase();
        userRoleChip.className = `role-chip ${user.role}`;
      }

      if (adminNavLink) {
        adminNavLink.style.display = user.role === "admin" ? "block" : "none";
      }

      // Populate profile modal fields
      this.fillProfileForm(user);
    } else {
      if (guestActions) guestActions.style.display = "flex";
      if (userActions) userActions.style.display = "none";
      if (adminNavLink) adminNavLink.style.display = "none";
    }
  },

  fillProfileForm(user) {
    const p = user.profile || {};
    const setVal = (id, val) => {
      const el = document.getElementById(id);
      if (el) el.value = val || "";
    };

    setVal("profile-name", user.full_name);
    setVal("profile-email", user.email);
    setVal("profile-age", p.age);
    setVal("profile-education", p.education_level);
    setVal("profile-year", p.current_year);
    setVal("profile-institution", p.institution);
    setVal("profile-field", p.field_of_study);
    setVal("profile-bio", p.bio);
    setVal("profile-strengths", p.strengths);
    setVal("profile-weaknesses", p.weaknesses);
    setVal("profile-preferences", p.career_preferences);
  },

  openModal(modalId) {
    this.closeModals();
    const modal = document.getElementById(modalId);
    if (modal) {
      modal.classList.add("active");
    }
  },

  closeModals() {
    document.querySelectorAll(".modal-backdrop").forEach((m) => {
      m.classList.remove("active");
    });
  }
};
