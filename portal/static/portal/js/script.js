document.querySelectorAll(".demo-form").forEach((form) => {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }
    const feedback = form.querySelector(".form-feedback");
    feedback.textContent = form.dataset.message;
    feedback.classList.add("text-success");
    form.reset();
  });
});