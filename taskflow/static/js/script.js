document.addEventListener("DOMContentLoaded", () => {
    const currentDate = document.getElementById("currentDate");
    if (currentDate) {
        currentDate.textContent = new Intl.DateTimeFormat("en", {
            weekday: "short",
            day: "2-digit",
            month: "short",
            year: "numeric",
        })
            .format(new Date())
            .toUpperCase();
    }

    document.querySelectorAll(".needs-validation").forEach(form => {
        form.addEventListener("submit", event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add("was-validated");
        });

        form.querySelectorAll("input, textarea").forEach(field => {
            field.addEventListener("input", () => {
                if (field.checkValidity()) {
                    field.classList.remove("is-invalid");
                }
            });
        });
    });

    document.querySelectorAll(".delete-form").forEach(form => {
        form.addEventListener("submit", event => {
            if (!window.confirm("Delete this task permanently?")) {
                event.preventDefault();
            }
        });
    });

    document.querySelectorAll(".action-toggle").forEach(button => {
        button.addEventListener("click", () => {
            const card = button.closest(".task-card");
            if (card) {
                card.classList.add("completion-feedback");
            }
        });
    });

    const addModal = document.getElementById("addTaskModal");
    if (addModal) {
        addModal.addEventListener("hidden.bs.modal", () => {
            const form = addModal.querySelector("form");
            form.reset();
            form.classList.remove("was-validated");
        });
    }
});
