
const form = document.getElementById("mrpForm");
const result = document.getElementById("result");
const runButton = document.getElementById("runButton");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const mode = document.getElementById("mode").value;
    const horizon = Number(document.getElementById("horizon").value);

    runButton.disabled = true;
    runButton.textContent = "Running...";
    result.textContent = "MRP calculation in progress...";

    try {
        const response = await fetch("/api/v1/mrp/runs", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                mode: mode,
                horizon_weeks: horizon
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                "Status: " + response.status +
                " | Response: " + JSON.stringify(data)
            );
        }

        result.textContent =
            "MRP run completed successfully. Run ID: " + data.run_id;

    } catch (error) {
        result.textContent = "Error: " + error.message;

    } finally {
        runButton.disabled = false;
        runButton.textContent = "Run MRP";
    }
});
