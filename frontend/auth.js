(() => {
  const form = document.querySelector("[data-auth-form]");
  if (!form) return;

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
  const successUrl = resolveUrl(body?.dataset.authSuccessUrl, "/workspace/");
  const mode = form.dataset.authForm;
  const feedback = form.querySelector("[data-auth-feedback]");
  const submitButton = form.querySelector('button[type="submit"]');

  const setFeedback = (message, type = "") => {
    if (!feedback) return;
    feedback.textContent = message;
    feedback.classList.remove("is-error", "is-success");
    if (type) {
      feedback.classList.add(type);
    }
  };

  const flattenErrors = (payload) => {
    if (!payload || typeof payload !== "object") {
      return "Произошла ошибка. Попробуйте еще раз.";
    }

    const values = [];
    Object.values(payload).forEach((value) => {
      if (Array.isArray(value)) {
        values.push(value.join(" "));
      } else if (value && typeof value === "object") {
        values.push(flattenErrors(value));
      } else if (value) {
        values.push(String(value));
      }
    });

    return values.filter(Boolean)[0] || "Произошла ошибка. Попробуйте еще раз.";
  };

  const storeAuth = (data) => {
    if (!data?.token) return;
    window.localStorage.setItem("ispEngineerToken", data.token);
    if (data.user) {
      window.localStorage.setItem("ispEngineerUser", JSON.stringify(data.user));
    }
  };

  form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const payload =
      mode === "register"
        ? {
            username: String(formData.get("username") || "").trim(),
            email: String(formData.get("email") || "").trim(),
            password: String(formData.get("password") || ""),
            password_confirm: String(formData.get("password_confirm") || ""),
          }
        : {
            login: String(formData.get("login") || "").trim(),
            password: String(formData.get("password") || ""),
          };

    if (mode === "register" && payload.password !== payload.password_confirm) {
      setFeedback("Пароли не совпадают.", "is-error");
      return;
    }

    if (Object.values(payload).some((value) => !String(value).trim())) {
      setFeedback("Заполните все обязательные поля.", "is-error");
      return;
    }

    submitButton?.setAttribute("disabled", "disabled");
    setFeedback(mode === "register" ? "Создаем аккаунт..." : "Выполняем вход...");

    try {
      const endpoint = mode === "register" ? "/auth/register/" : "/auth/login/";
      const response = await fetch(`${apiBase}${endpoint}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json().catch(() => ({}));
      if (!response.ok) {
        setFeedback(flattenErrors(data), "is-error");
        return;
      }

      storeAuth(data);
      setFeedback(mode === "register" ? "Аккаунт создан. Перенаправляем..." : "Вход выполнен. Перенаправляем...", "is-success");
      window.setTimeout(() => {
        window.location.href = successUrl;
      }, 900);
    } catch (error) {
      setFeedback(`Не удалось связаться с сервером. Проверьте backend на ${backendOrigin}.`, "is-error");
    } finally {
        submitButton?.removeAttribute("disabled");
    }
  });
})();
