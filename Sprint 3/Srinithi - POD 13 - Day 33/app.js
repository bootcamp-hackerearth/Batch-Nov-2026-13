// Day 33 Assignment 2: Bootstrap tooltips require the JavaScript bundle and explicit initialisation.
document.addEventListener("DOMContentLoaded", () => {
  const tooltipElements = document.querySelectorAll('[data-bs-toggle="tooltip"]');
  tooltipElements.forEach((element) => {
    new bootstrap.Tooltip(element);
  });

  // Stretch task: initialise popovers when a page contains a popover trigger.
  const popoverElements = document.querySelectorAll('[data-bs-toggle="popover"]');
  popoverElements.forEach((element) => {
    new bootstrap.Popover(element);
  });
});
