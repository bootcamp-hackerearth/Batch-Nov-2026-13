
document.addEventListener("DOMContentLoaded", function () {

    // Initialise all Bootstrap tooltips.
    // Tooltips require explicit JavaScript initialisation.
    const tooltipElements = document.querySelectorAll(
        '[data-bs-toggle="tooltip"]'
    );

    tooltipElements.forEach(function (element) {
        new bootstrap.Tooltip(element);
    });

    // Tooltip verification:
    // Without this initialisation code, hovering over elements with
    // data-bs-toggle="tooltip" does not display a tooltip.
    // After restoring this code and reloading, the tooltip appears.

    // Bootstrap form validation
    const forms = document.querySelectorAll(".needs-validation");

    forms.forEach(function (form) {
        form.addEventListener("submit", function (event) {
            event.preventDefault();

            if (!form.checkValidity()) {
                event.stopPropagation();
                form.classList.add("was-validated");
                return;
            }

            form.classList.add("was-validated");

            const successMessage = document.querySelector("#formSuccess");

            if (successMessage) {
                successMessage.classList.remove("d-none");
                successMessage.scrollIntoView({
                    behavior: "smooth",
                    block: "center"
                });
            }
        });
    });

    // Confirm-before-delete modal
    const deleteModalElement = document.getElementById("deleteModal");

    if (deleteModalElement) {
        const deleteModal = new bootstrap.Modal(deleteModalElement);
        const confirmDeleteButton = document.getElementById("confirmDelete");
        const deleteTargetName = document.getElementById("deleteTargetName");
        const deleteButtons = document.querySelectorAll(".delete-trainee");

        let selectedRow = null;

        deleteButtons.forEach(function (button) {
            button.addEventListener("click", function () {
                selectedRow = button.closest("tr");

                const traineeName = button.dataset.name || "this trainee";

                if (deleteTargetName) {
                    deleteTargetName.textContent = traineeName;
                }

                deleteModal.show();
            });
        });

        if (confirmDeleteButton) {
            confirmDeleteButton.addEventListener("click", function () {
                if (selectedRow) {
                    selectedRow.remove();
                    selectedRow = null;
                }

                deleteModal.hide();

                const deleteSuccess = document.getElementById("deleteSuccess");

                if (deleteSuccess) {
                    deleteSuccess.classList.remove("d-none");
                }
            });
        }
    }

});
