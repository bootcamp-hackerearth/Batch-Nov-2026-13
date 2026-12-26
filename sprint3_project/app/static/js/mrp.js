
const mrpForm = document.getElementById("mrpForm");
const mrpResult = document.getElementById("mrpResult");

mrpForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    if (!mrpForm.reportValidity()) {
        return;
    }

    const mode = document.getElementById("mode").value;
    const horizonWeeks = Number(
        document.getElementById("horizon_weeks").value
    );

    if (!Number.isInteger(horizonWeeks) || horizonWeeks <= 0) {
        mrpResult.textContent =
            "Planning horizon must be a positive whole number.";
        return;
    }

    const requestData = {
        mode: mode,
        horizon_weeks: horizonWeeks
    };

    mrpResult.textContent = "Starting MRP calculation...";

    try {
        const response = await fetch("/api/v1/mrp/runs", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(requestData)
        });

        const result = await response.json();

        if (!response.ok) {
            mrpResult.textContent =
                result.error || "Unable to start MRP calculation.";
            return;
        }

        mrpResult.textContent =
            `MRP run created successfully. Reference: ${result.run_number}. Status: ${result.status}.`;

    } catch (error) {
        mrpResult.textContent =
            "Unable to connect to the MRP API. Please check the server.";
        console.error(error);
    }
});
