(() => {
  const body = document.body;
  const backendOrigin = (() => {
    const configuredOrigin = body?.dataset.backendOrigin;
    if (configuredOrigin) {
      return configuredOrigin.replace(/\/$/, "");
    }

    if (window.location.port && window.location.port !== "8000") {
      return `${window.location.protocol}//${window.location.hostname}:8000`;
    }

    return window.location.origin;
  })();

  const resolveUrl = (value, fallbackPath) => {
    const source = value || fallbackPath;
    if (/^https?:\/\//i.test(source)) {
      return source.replace(/\/$/, "");
    }
    return `${backendOrigin}${source.startsWith("/") ? "" : "/"}${source}`.replace(/\/$/, source.endsWith("/") ? "/" : "");
  };

  const apiBase = resolveUrl(body?.dataset.apiBase, "/api");
  const workspaceUrl = resolveUrl(body?.dataset.workspaceUrl, "/workspace/");
  const authLink = document.querySelector("[data-auth-link]");
  const primaryCta = document.querySelector("[data-primary-cta]");
  const primaryCtaLabel = document.querySelector("[data-primary-cta-label]");
  const logoutButtons = document.querySelectorAll("[data-logout-button]");
  const sidebarToggle = document.querySelector("[data-sidebar-toggle]");
  const workspaceUsername = document.querySelector("[data-workspace-username]");
  const workspaceEmail = document.querySelector("[data-workspace-email]");
  const profileMenu = document.querySelector("[data-profile-menu]");
  const profileToggle = document.querySelector("[data-profile-toggle]");
  const profilePanel = document.querySelector("[data-profile-panel]");
  const courseModuleToggles = document.querySelectorAll("[data-course-module-toggle]");
  const token = window.localStorage.getItem("ispEngineerToken");
  const SIDEBAR_KEY = "ispEngineerSidebarCollapsed";

  const clearAuth = () => {
    window.localStorage.removeItem("ispEngineerToken");
    window.localStorage.removeItem("ispEngineerUser");
  };

  const readSidebarState = () => {
    try {
      return window.localStorage.getItem(SIDEBAR_KEY) === "1";
    } catch (error) {
      return false;
    }
  };

  const writeSidebarState = (collapsed) => {
    try {
      window.localStorage.setItem(SIDEBAR_KEY, collapsed ? "1" : "0");
    } catch (error) {
      void error;
    }
  };

  const syncSidebarState = (collapsed) => {
    if (!body || !sidebarToggle) return;
    body.classList.toggle("is-sidebar-collapsed", collapsed);
    sidebarToggle.setAttribute("aria-expanded", collapsed ? "false" : "true");
    sidebarToggle.setAttribute("aria-label", collapsed ? "Развернуть боковое меню" : "Свернуть боковое меню");
  };

  const updateLandingAuthState = (user) => {
    if (!authLink || !primaryCta) return;

    if (user) {
      authLink.textContent = "Кабинет";
      authLink.href = workspaceUrl;
      primaryCta.href = workspaceUrl;
      if (primaryCtaLabel) {
        primaryCtaLabel.textContent = "Перейти в кабинет";
      }
    } else {
      authLink.textContent = "Войти";
      authLink.href = "/index.html";
      primaryCta.href = "/register.html";
      if (primaryCtaLabel) {
        primaryCtaLabel.textContent = "Начать бесплатно";
      }
    }
  };

  const updateWorkspaceUser = (user) => {
    if (!user) return;
    if (workspaceUsername) {
      workspaceUsername.textContent = user.username;
    }
    if (workspaceEmail) {
      workspaceEmail.textContent = user.email;
    }
  };

  if (sidebarToggle && body?.dataset.page === "workspace") {
    syncSidebarState(readSidebarState());

    sidebarToggle.addEventListener("click", () => {
      const nextCollapsed = !body.classList.contains("is-sidebar-collapsed");
      syncSidebarState(nextCollapsed);
      writeSidebarState(nextCollapsed);
    });
  }

  courseModuleToggles.forEach((toggle) => {
    const moduleItem = toggle.closest(".workspace-course-module");
    const panel = moduleItem?.querySelector("[data-course-module-panel]");
    if (!panel || !moduleItem) return;

    const syncCoursePanel = (expanded) => {
      toggle.setAttribute("aria-expanded", expanded ? "true" : "false");
      panel.hidden = !expanded;
      panel.classList.toggle("is-open", expanded);
      moduleItem.classList.toggle("is-open", expanded);
    };

    syncCoursePanel(toggle.getAttribute("aria-expanded") === "true");

    toggle.addEventListener("click", () => {
      const nextExpanded = toggle.getAttribute("aria-expanded") !== "true";
      if (nextExpanded) {
        courseModuleToggles.forEach((otherToggle) => {
          if (otherToggle === toggle) return;
          const otherModule = otherToggle.closest(".workspace-course-module");
          const otherPanel = otherModule?.querySelector("[data-course-module-panel]");
          if (!otherPanel || !otherModule) return;
          otherToggle.setAttribute("aria-expanded", "false");
          otherPanel.hidden = true;
          otherPanel.classList.remove("is-open");
          otherModule.classList.remove("is-open");
        });
      }
      syncCoursePanel(nextExpanded);
    });
  });

  const fetchCurrentUser = async () => {
    if (!token) {
      updateLandingAuthState(null);
      return null;
    }

    try {
      const response = await fetch(`${apiBase}/auth/me/`, {
        headers: {
          Authorization: `Token ${token}`,
        },
      });

      if (!response.ok) {
        clearAuth();
        updateLandingAuthState(null);
        return null;
      }

      const user = await response.json();
      window.localStorage.setItem("ispEngineerUser", JSON.stringify(user));
      updateLandingAuthState(user);
      updateWorkspaceUser(user);
      return user;
    } catch (error) {
      updateLandingAuthState(null);
      return null;
    }
  };

  if (profileToggle && profilePanel && profileMenu) {
    const closeProfileMenu = () => {
      profileMenu.classList.remove("is-open");
      profileToggle.setAttribute("aria-expanded", "false");
      profilePanel.hidden = true;
    };

    const openProfileMenu = () => {
      profileMenu.classList.add("is-open");
      profileToggle.setAttribute("aria-expanded", "true");
      profilePanel.hidden = false;
    };

    profileToggle.addEventListener("click", () => {
      if (profileMenu.classList.contains("is-open")) {
        closeProfileMenu();
      } else {
        openProfileMenu();
      }
    });

    document.addEventListener("click", (event) => {
      if (!profileMenu.contains(event.target)) {
        closeProfileMenu();
      }
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        closeProfileMenu();
      }
    });
  }

  logoutButtons.forEach((logoutButton) => {
    logoutButton.addEventListener("click", async () => {
      const headers = token
        ? {
            Authorization: `Token ${token}`,
          }
        : {};

      try {
        await fetch(`${apiBase}/auth/logout/`, {
          method: "POST",
          headers,
        });
      } catch (error) {
        void error;
      } finally {
        clearAuth();
        window.location.href = "/landing.html";
      }
    });
  });

  fetchCurrentUser();
})();
