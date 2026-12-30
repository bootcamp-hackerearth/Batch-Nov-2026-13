/* ========================================
   1. Dashboard theme toggle
======================================== */

const themeToggle = document.getElementById("theme-toggle");

if (themeToggle) {
    themeToggle.addEventListener("click", function () {

        const currentTheme =
            document.documentElement.getAttribute("data-theme");

        if (currentTheme === "dark") {
            document.documentElement.setAttribute("data-theme", "light");

            themeToggle.textContent = "Dark Mode";
            themeToggle.setAttribute(
                "aria-label",
                "Switch to dark theme"
            );
            themeToggle.setAttribute("aria-pressed", "false");

        } else {
            document.documentElement.setAttribute("data-theme", "dark");

            themeToggle.textContent = "Light Mode";
            themeToggle.setAttribute(
                "aria-label",
                "Switch to light theme"
            );
            themeToggle.setAttribute("aria-pressed", "true");
        }
    });
}


/* ========================================
   2. Load JSON fixture data
======================================== */

async function loadFixture(fileName) {
    try {
        const response = await fetch(
            `../practice/fixtures/${fileName}`
        );

        if (!response.ok) {
            throw new Error(`Unable to load ${fileName}`);
        }

        return await response.json();

    } catch (error) {
        console.error(error);
        return null;
    }
}


/* ========================================
   3. Update dashboard values
======================================== */

function updateValue(elementId, value) {
    const element = document.getElementById(elementId);

    if (element && value !== undefined && value !== null) {
        element.textContent = value;
    }
}


/* ========================================
   4. Load Items from the database API
======================================== */

async function loadItemsFromAPI() {
    try {
        const response = await fetch("/api/v1/items");

        if (!response.ok) {
            throw new Error("Unable to retrieve items from the API");
        }

        const itemsData = await response.json();

        updateValue("items-count", itemsData.count);

    } catch (error) {
        console.error("Items API error:", error);
    }
}


/* ========================================
   5. Load all dashboard fixtures
======================================== */

async function loadDashboardData() {

    const [
        bomData,
        mpsData,
        inventoryData,
        mrpRunData,
        exceptionsData
    ] = await Promise.all([
        loadFixture("bom_lines.json"),
        loadFixture("mps_lines.json"),
        loadFixture("inventory.json"),
        loadFixture("mrp_run.json"),
        loadFixture("exceptions.json")
    ]);

    // Update BOM count
    if (bomData) {
        updateValue("bom-count", bomData.count);
    }

    // Update MPS count
    if (mpsData) {
        updateValue("mps-count", mpsData.count);
    }

    // Update inventory count
    if (inventoryData) {
        updateValue("inventory-count", inventoryData.count);
    }

    // Update latest MRP run details
    if (mrpRunData) {
        updateValue("latest-run", mrpRunData.run_number);
        updateValue("run-number", mrpRunData.run_number);
        updateValue("run-status", mrpRunData.status);
        updateValue("run-mode", mrpRunData.mode);
        updateValue("run-horizon", mrpRunData.planning_horizon);
    }

    // Update open exceptions count
    if (exceptionsData) {
        updateValue("exceptions-count", exceptionsData.count);
    }
}


/* ========================================
   6. Initialize dashboard
======================================== */

// Load actual Items count from the database
loadItemsFromAPI();

// Load remaining dashboard fixture data
loadDashboardData();