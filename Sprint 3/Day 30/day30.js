/* Day 30 interactions: modal and fixed back-to-top button. */
document.addEventListener("DOMContentLoaded", () => {
  const modal = document.querySelector("[data-modal]");
  const openButton = document.querySelector("[data-modal-open]");
  const closeButton = document.querySelector("[data-modal-close]");
  const topButton = document.querySelector("[data-scroll-top]");

  const openModal = () => {
    if (!modal) return;
    modal.classList.add("is-open");
    modal.setAttribute("aria-hidden", "false");
    if (closeButton) closeButton.focus();
  };

  const closeModal = () => {
    if (!modal) return;
    modal.classList.remove("is-open");
    modal.setAttribute("aria-hidden", "true");
    if (openButton) openButton.focus();
  };

  if (openButton) openButton.addEventListener("click", openModal);
  if (closeButton) closeButton.addEventListener("click", closeModal);

  if (modal) {
    modal.addEventListener("click", (event) => {
      if (event.target === modal) closeModal();
    });
  }

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && modal && modal.classList.contains("is-open")) {
      closeModal();
    }
  });

  if (topButton) {
    topButton.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }
});
