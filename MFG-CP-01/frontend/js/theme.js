
// Get the theme toggle button
const themeToggle = document.getElementById("theme-toggle");

// Apply saved theme or default to light mode
const savedTheme = localStorage.getItem("theme") || "light";

document.documentElement.setAttribute("data-theme", savedTheme);

// Update button text and accessibility state
function updateThemeButton(theme) {
    if (theme === "dark") {
        themeToggle.textContent = "Switch to Light Mode";
        themeToggle.setAttribute("aria-pressed", "true");
    } else {
        themeToggle.textContent = "Switch to Dark Mode";
        themeToggle.setAttribute("aria-pressed", "false");
    }
}

// Set initial button state
updateThemeButton(savedTheme);

// Toggle between light and dark themes
themeToggle.addEventListener("click", function () {
    const currentTheme =
        document.documentElement.getAttribute("data-theme");

    const newTheme = currentTheme === "dark" ? "light" : "dark";

    document.documentElement.setAttribute("data-theme", newTheme);

    localStorage.setItem("theme", newTheme);

    updateThemeButton(newTheme);
});
