# W7D5 – Bootstrap 5 Components & Icons

## 1. What are Bootstrap Components?

Bootstrap components are ready-made UI elements.
They help us build a website without writing all the
HTML and CSS styles from scratch.

Examples:
- Navbar
- Cards
- Alerts
- Tables
- Modals
- Buttons

## 2. Navbar

A navbar is a navigation bar used to move between
different pages of an application.

Important classes:
- navbar
- navbar-expand-lg
- navbar-brand
- navbar-nav
- nav-link
- navbar-toggler
- navbar-collapse

In MFG-CP-01:
The navbar provides navigation to Dashboard, Items,
BOM, MPS and MRP Run pages.

## 3. Navbar Toggle

A navbar toggle button opens and closes the navigation
menu on smaller screens.

Important attributes:
- data-bs-toggle="collapse"
- data-bs-target="#navbarMenu"

In MFG-CP-01:
It makes the navigation usable on mobile devices.

## 4. Cards

Cards display related information inside a bordered
or styled container.

Important classes:
- card
- card-body
- card-title
- card-text

In MFG-CP-01:
Cards can display total items, BOM components,
MPS records and inventory records.

## 5. Alerts

Alerts show important messages to the user.

Important classes:
- alert
- alert-success
- alert-danger
- alert-warning
- alert-info
- alert-dismissible

In MFG-CP-01:
A success alert can show "Item saved successfully".
A danger alert can show a validation error.

## 6. Tables

Tables display data using rows and columns.

Important classes:
- table
- table-striped
- table-bordered
- table-hover
- table-responsive

In MFG-CP-01:
Tables display item details, BOM components,
MPS records and inventory information.

## 7. Modals

A modal is a popup window displayed over the current page.
It is useful for forms and confirmations.

Important classes:
- modal
- modal-dialog
- modal-content
- modal-header
- modal-body
- modal-footer

In MFG-CP-01:
A modal can contain a form to add a new material
without navigating to another page.

## 8. Bootstrap Icons

Bootstrap Icons are ready-made icons used to improve
the appearance and understanding of buttons and menus.

Examples:
- bi bi-plus-circle
- bi bi-pencil-square
- bi bi-trash
- bi bi-search

Bootstrap Icons are a separate icon library.
They need their own stylesheet.

In MFG-CP-01:
Icons can be used for Add, Edit, Delete and Search
actions.

## 9. JavaScript Validation

JavaScript validation checks user input before
submitting a form.

It helps prevent invalid data from being submitted.

In MFG-CP-01:
JavaScript validation will be implemented according
to business rules R-01, R-02, R-03 and R-04.

The exact rules must be checked from the project
requirements before coding.

## 10. Important Files and Technologies

- HTML: Creates the page structure.
- Bootstrap CSS: Styles components.
- Bootstrap JavaScript Bundle: Enables navbar toggles
  and modals.
- Bootstrap Icons CSS: Displays icons.
- JavaScript: Validates user input.
- Flask templates: Connect the UI with MFG-CP-01.

## 11. Summary

1. Navbar helps users navigate between pages.
2. Cards display important information.
3. Alerts show success and error messages.
4. Tables display structured project records.
5. Modals show forms in popup windows.
6. Bootstrap Icons make buttons easier to recognise.
7. JavaScript validation checks input against
   project business rules.