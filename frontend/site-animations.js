(() => {
  const STAGGER_STEP = 120;
  const PRELOADER_KEY = "ispEngineerPreloaderSeen";
  const PRELOADER_DURATION = 1050;
  const PRELOADER_FADE = 360;
  const PANEL_HIDE_DURATION = 240;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const panelTimers = new WeakMap();

  function markReady() {
    document.documentElement.classList.add("is-ready");
    document.body?.classList.add("is-ready");
  }

  function assignStaggerDelays() {
    document.querySelectorAll('[data-stagger="children"]').forEach((group) => {
      const items = Array.from(group.children).filter((child) => child.matches("[data-reveal]"));

      items.forEach((item, index) => {
        item.style.setProperty("--reveal-delay", `${index * STAGGER_STEP}ms`);
      });
    });
  }

  function revealLoadSequences() {
    document.querySelectorAll("[data-load-sequence]").forEach((group) => {
      group.querySelectorAll("[data-reveal]").forEach((item) => {
        item.classList.add("is-visible");
      });
    });
  }

  function initRevealObserver() {
    const revealItems = Array.from(document.querySelectorAll("[data-reveal]")).filter(
      (item) => !item.closest("[data-load-sequence]")
    );

    if (!revealItems.length) return;

    if (reducedMotion) {
      revealItems.forEach((item) => item.classList.add("is-visible"));
      return;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;

          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      {
        threshold: 0.18,
        rootMargin: "0px 0px -10% 0px",
      }
    );

    revealItems.forEach((item) => observer.observe(item));
  }

  function initRouteObserver() {
    const routes = Array.from(document.querySelectorAll("[data-route]"));
    if (!routes.length) return;

    const revealRoute = (route) => {
      route.classList.add("is-visible");
    };

    const revealVisibleRoutes = () => {
      routes.forEach((route) => {
        if (route.classList.contains("is-visible")) return;

        const rect = route.getBoundingClientRect();
        const isInViewport = rect.top < window.innerHeight * 0.92 && rect.bottom > window.innerHeight * 0.08;

        if (isInViewport) {
          revealRoute(route);
        }
      });
    };

    routes.forEach((route) => {
      const pills = Array.from(route.querySelectorAll(".course-module-pill"));
      pills.forEach((pill, index) => {
        pill.style.setProperty("--route-delay", `${240 + index * 46}ms`);
      });
    });

    if (reducedMotion) {
      routes.forEach(revealRoute);
      return;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;

          revealRoute(entry.target);
          observer.unobserve(entry.target);
        });
      },
      {
        threshold: 0.22,
        rootMargin: "0px 0px -8% 0px",
      }
    );

    routes.forEach((route) => observer.observe(route));

    requestAnimationFrame(() => {
      requestAnimationFrame(revealVisibleRoutes);
    });

    window.addEventListener("scroll", revealVisibleRoutes, { passive: true });
    window.addEventListener("resize", revealVisibleRoutes);
    window.setTimeout(revealVisibleRoutes, PRELOADER_DURATION + PRELOADER_FADE + 120);
  }

  function readPreloaderSeen() {
    try {
      return window.sessionStorage.getItem(PRELOADER_KEY) === "1";
    } catch (error) {
      return false;
    }
  }

  function writePreloaderSeen() {
    try {
      window.sessionStorage.setItem(PRELOADER_KEY, "1");
    } catch (error) {
      void error;
    }
  }

  function runInitialSequences() {
    markReady();

    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        revealLoadSequences();
      });
    });
  }

  function initPreloader() {
    const preloader = document.querySelector('[data-preloader="site"]');

    if (!preloader || reducedMotion || readPreloaderSeen()) {
      if (preloader) {
        preloader.hidden = true;
        preloader.classList.add("is-hidden");
      }

      document.body?.classList.add("is-preloader-done");
      runInitialSequences();
      return;
    }

    writePreloaderSeen();
    document.body?.classList.add("has-active-preloader");

    requestAnimationFrame(() => {
      preloader.classList.add("is-visible");
    });

    window.setTimeout(() => {
      preloader.classList.add("is-hidden");
      document.body?.classList.add("is-preloader-done");
      runInitialSequences();
    }, PRELOADER_DURATION);

    window.setTimeout(() => {
      preloader.hidden = true;
      document.body?.classList.remove("has-active-preloader");
    }, PRELOADER_DURATION + PRELOADER_FADE);
  }

  function clearPanelTimer(panel) {
    const timerId = panelTimers.get(panel);
    if (timerId) {
      window.clearTimeout(timerId);
      panelTimers.delete(panel);
    }
  }

  function openPanel(panel) {
    if (!panel) return;

    clearPanelTimer(panel);
    panel.hidden = false;
    panel.setAttribute("aria-hidden", "false");

    requestAnimationFrame(() => {
      panel.classList.add("is-panel-open");
    });
  }

  function closePanel(panel, onHidden) {
    if (!panel) return;

    clearPanelTimer(panel);
    panel.classList.remove("is-panel-open");
    panel.setAttribute("aria-hidden", "true");

    if (reducedMotion) {
      panel.hidden = true;
      onHidden?.();
      return;
    }

    const timerId = window.setTimeout(() => {
      panel.hidden = true;
      onHidden?.();
      panelTimers.delete(panel);
    }, PANEL_HIDE_DURATION);

    panelTimers.set(panel, timerId);
  }

  window.SiteAnimations = {
    openPanel,
    closePanel,
  };

  document.addEventListener("DOMContentLoaded", () => {
    assignStaggerDelays();
    initRevealObserver();
    initRouteObserver();
    initPreloader();
  });
})();
