# Trainee Portal – Day 33 Assignments

This project continues the uploaded Day 32 Trainee Portal and implements the Day 33 Bootstrap 5 interactive-components work.

## Project files
- `index.html` – home dashboard, offcanvas quick navigation and three-slide carousel.
- `trainees.html` – trainee cards, responsive gradebook, tooltips and delete confirmation modal.
- `trainee-detail.html` – profile dropdown, three tabs and four-item accordion.
- `trainee-create.html` – accessible form with client-side validation and alert feedback.
- `styles.css` – Bootstrap theme overrides and responsive custom styling.
- `app.js` – reusable tooltip and optional popover initialisation.
- `assets/` – original portal banner image.

## Run the project
1. Extract the ZIP.
2. Open the extracted folder in VS Code.
3. Open `index.html` in a browser (VS Code Live Server is recommended).
4. Internet access is needed for the Bootstrap and Bootstrap Icons CDN files.

## Assignment checklist
- [x] Four-item accordion using `data-bs-parent` for single-open behaviour.
- [x] Three tabs with separate content panels.
- [x] Dropdown containing two actions.
- [x] Tooltip initialisation in `app.js` using `querySelectorAll`, `forEach` and `new bootstrap.Tooltip`.
- [x] Optional popover initialisation included as a stretch task.
- [x] Offcanvas quick menu with four navigation links.
- [x] Comment comparing offcanvas with the Day 32 collapsing navbar.
- [x] Three carousel slides and meaningful image alt text.
- [x] Bootstrap primary colour and font variables overridden after Bootstrap CSS.
- [x] Bootstrap Icons CDN and multiple icons.
- [x] Responsive, striped and hoverable gradebook table.
- [x] Form validation, success/error alerts and delete confirmation modal.

## Notes and reflection
The trainee records are sample front-end content. Creating a trainee shows a browser-side success message; deleting a trainee only demonstrates the confirmation modal. No backend API or database operation is performed.

Bootstrap data attributes connect HTML controls to built-in components, while the JavaScript bundle powers their behaviour. Tooltips require explicit initialisation. Tabs organise related information, accordions progressively reveal details, and offcanvas provides a larger slide-in navigation surface than a compact collapsing navbar. Theme variables keep the portal styling consistent.
