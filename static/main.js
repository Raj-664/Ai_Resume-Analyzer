document.addEventListener("DOMContentLoaded", () => {

    /* ============ Mobile hamburger menu ============ */
    const navToggle = document.querySelector(".nav-toggle");
    const navLinks = document.querySelector(".nav-links");

    if (navToggle && navLinks) {
        navToggle.addEventListener("click", () => {
            navLinks.classList.toggle("is-open");
            const expanded = navLinks.classList.contains("is-open");
            navToggle.setAttribute("aria-expanded", expanded ? "true" : "false");
        });
    }

    /* ============ Password show/hide ============ */
    document.querySelectorAll(".password-toggle").forEach((btn) => {
        const targetId = btn.getAttribute("data-target");
        const input = targetId ? document.getElementById(targetId) : null;
        if (!input) return;

        btn.addEventListener("click", () => {
            const isPassword = input.type === "password";
            input.type = isPassword ? "text" : "password";
            btn.setAttribute("aria-label", isPassword ? "Hide password" : "Show password");
            btn.classList.toggle("is-visible", isPassword);
        });
    });

    /* ============ Drag & drop upload UI + file name preview ============ */
    const uploadZone = document.querySelector(".upload-zone");
    const fileInput = document.querySelector('.upload-zone input[type="file"]');
    const filenameEl = document.querySelector(".upload-filename");

    if (uploadZone && fileInput) {
        const showFilename = (name) => {
            if (!filenameEl) return;
            if (name) {
                filenameEl.textContent = "📄 " + name;
                filenameEl.style.display = "flex";
            } else {
                filenameEl.style.display = "none";
            }
        };

        uploadZone.addEventListener("click", (e) => {
            if (e.target.closest("button")) return;
            fileInput.click();
        });

        fileInput.addEventListener("change", () => {
            if (fileInput.files && fileInput.files.length > 0) {
                showFilename(fileInput.files[0].name);
            } else {
                showFilename(null);
            }
        });

        ["dragenter", "dragover"].forEach((evt) => {
            uploadZone.addEventListener(evt, (e) => {
                e.preventDefault();
                e.stopPropagation();
                uploadZone.classList.add("is-dragover");
            });
        });

        ["dragleave", "dragend"].forEach((evt) => {
            uploadZone.addEventListener(evt, (e) => {
                e.preventDefault();
                e.stopPropagation();
                uploadZone.classList.remove("is-dragover");
            });
        });

        uploadZone.addEventListener("drop", (e) => {
            e.preventDefault();
            e.stopPropagation();
            uploadZone.classList.remove("is-dragover");

            const dt = e.dataTransfer;
            if (dt && dt.files && dt.files.length > 0) {
                fileInput.files = dt.files;
                showFilename(dt.files[0].name);
            }
        });
    }

    /* ============ Button loading state on form submit ============ */
    document.querySelectorAll("form").forEach((form) => {
        form.addEventListener("submit", (e) => {
            if (!form.checkValidity()) return;

            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn && !submitBtn.classList.contains("is-loading")) {
                submitBtn.classList.add("is-loading");
                submitBtn.setAttribute("disabled", "true");
            }
        });
    });

    /* ============ Basic frontend validation feedback (signup) ============ */
    const signupForm = document.querySelector('form[data-validate="signup"]');
    if (signupForm) {
        const emailInput = signupForm.querySelector('input[name="email"]');
        const passwordInput = signupForm.querySelector('input[name="password"]');

        const setError = (input, hasError) => {
            if (!input) return;
            const field = input.closest(".field");
            if (!field) return;
            field.classList.toggle("has-error", hasError);
        };

        signupForm.addEventListener("submit", (e) => {
            let hasIssue = false;

            if (emailInput && !emailInput.validity.valid) {
                setError(emailInput, true);
                hasIssue = true;
            } else {
                setError(emailInput, false);
            }

            if (passwordInput && passwordInput.value.length < 6) {
                setError(passwordInput, true);
                hasIssue = true;
            } else {
                setError(passwordInput, false);
            }

            if (hasIssue) {
                e.preventDefault();
                const submitBtn = signupForm.querySelector('button[type="submit"]');
                if (submitBtn) {
                    submitBtn.classList.remove("is-loading");
                    submitBtn.removeAttribute("disabled");
                }
            }
        });
    }

});
