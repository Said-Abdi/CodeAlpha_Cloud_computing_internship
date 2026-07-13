document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form[data-confirm]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!window.confirm(form.dataset.confirm)) {
        event.preventDefault();
      }
    });
  });

  document.querySelectorAll("button[type='submit']").forEach((button) => {
    button.closest("form")?.addEventListener("submit", () => {
      button.disabled = true;
      button.classList.add("disabled");
    });
  });
});
