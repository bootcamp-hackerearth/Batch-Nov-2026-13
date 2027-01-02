# Bootstrap 5 Components & Icons – Foundation Notes

## 1. Introduction to Bootstrap Components

Bootstrap 5 is a popular frontend CSS framework used to build responsive and mobile-friendly websites.

Bootstrap provides ready-made UI components such as:
- Navbar
- Cards
- Alerts
- Tables
- Modals
- Buttons
- Forms
- Badges

**Why Bootstrap Components?**
- Reduces development time.
- Provides consistent UI design.
- Supports responsive layouts.
- Reduces the need to write custom CSS.

## 2. Bootstrap Navbar

A Navbar is a navigation component used to display links to different pages or sections.

**Important classes:**
- `navbar` – Creates a navigation bar.
- `navbar-expand-lg` – Expands navbar on large screens.
- `navbar-dark` – Light text for dark backgrounds.
- `navbar-toggler` – Creates the toggle button.
- `navbar-collapse` – Controls collapsible navigation content.

**Example:**

```html
<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
    <div class="container">
        <a class="navbar-brand" href="#">Dashboard</a>

        <button class="navbar-toggler" type="button"
            data-bs-toggle="collapse"
            data-bs-target="#navbarMenu">
            <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="navbarMenu">
            <ul class="navbar-nav ms-auto">
                <li class="nav-item">
                    <a class="nav-link" href="#">Home</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="#">Students</a>
                </li>
            </ul>
        </div>
    </div>
</nav>
```

## 3. Bootstrap Cards

Cards are flexible containers used to display related information.

**Important classes:**
- `card` – Creates a card.
- `card-body` – Adds card content area.
- `card-title` – Styles the card title.
- `card-text` – Styles card description.
- `shadow-sm` – Adds a small shadow.

**Example:**

```html
<div class="card shadow-sm">
    <div class="card-body">
        <h5 class="card-title">Total Students</h5>
        <p class="card-text fs-3 fw-bold">250</p>
    </div>
</div>
```

Cards are useful for dashboard statistics such as total students, orders, revenue, and reports.

## 4. Bootstrap Alerts

Alerts display important messages to users.

**Common alert classes:**
- `alert-primary`
- `alert-success`
- `alert-danger`
- `alert-warning`
- `alert-info`

**Example:**

```html
<div class="alert alert-success" role="alert">
    Student added successfully!
</div>
```

Alerts are commonly used to show success messages, errors, warnings, and notifications.

## 5. Bootstrap Tables

Bootstrap tables display structured information in rows and columns.

**Important classes:**
- `table` – Basic table styling.
- `table-striped` – Alternating row backgrounds.
- `table-bordered` – Adds borders.
- `table-hover` – Highlights rows on hover.
- `table-responsive` – Makes tables horizontally scrollable on smaller screens.

**Example:**

```html
<div class="table-responsive">
    <table class="table table-striped table-hover">
        <thead class="table-dark">
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Department</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>1</td>
                <td>Arun</td>
                <td>Computer Science</td>
            </tr>
        </tbody>
    </table>
</div>
```

## 6. Bootstrap Modal

A Modal is a popup dialog displayed over the current page. It is useful for forms, confirmations, and additional information.

**Important attributes and classes:**
- `modal` – Defines the modal.
- `modal-dialog` – Defines the modal container.
- `modal-content` – Holds modal content.
- `modal-header` – Header section.
- `modal-body` – Main content.
- `modal-footer` – Footer section.
- `data-bs-toggle="modal"` – Opens the modal.
- `data-bs-target="#exampleModal"` – Identifies the modal.

**Example:**

```html
<button class="btn btn-primary"
    data-bs-toggle="modal"
    data-bs-target="#studentModal">
    Add Student
</button>

<div class="modal fade" id="studentModal" tabindex="-1">
    <div class="modal-dialog">
        <div class="modal-content">

            <div class="modal-header">
                <h5 class="modal-title">Add Student</h5>
                <button type="button" class="btn-close"
                    data-bs-dismiss="modal"></button>
            </div>

            <div class="modal-body">
                <input type="text" class="form-control"
                    placeholder="Student Name">
            </div>

            <div class="modal-footer">
                <button class="btn btn-secondary"
                    data-bs-dismiss="modal">Close</button>
                <button class="btn btn-success">Save</button>
            </div>

        </div>
    </div>
</div>
```

## 7. Bootstrap Icons

Bootstrap Icons is an icon library that provides ready-made icons for buttons, navigation, and other UI elements.

**CDN:**

```html
<link rel="stylesheet"
href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
```

**Example:**

```html
<button class="btn btn-primary">
    <i class="bi bi-plus-circle"></i>
    Add Student
</button>

<button class="btn btn-danger">
    <i class="bi bi-trash"></i>
    Delete
</button>

<button class="btn btn-warning">
    <i class="bi bi-pencil-square"></i>
    Edit
</button>
```

Some commonly used icons:
- `bi-house` – Home
- `bi-person` – User
- `bi-plus-circle` – Add
- `bi-pencil-square` – Edit
- `bi-trash` – Delete
- `bi-search` – Search
- `bi-bell` – Notifications

## 8. Bootstrap JavaScript Bundle

Some Bootstrap components, such as modals and collapsible navbars, require JavaScript.

Add the Bootstrap bundle before the closing body tag:

```html
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
```

The bundle includes the JavaScript functionality required by these components.

## 9. Responsive Design

Bootstrap uses a mobile-first responsive system.

Common breakpoints:

| Breakpoint | Width |
|---|---:|
| sm | 576px |
| md | 768px |
| lg | 992px |
| xl | 1200px |
| xxl | 1400px |

Useful classes:
- `d-none` – Hides an element.
- `d-block` – Displays an element as block.
- `d-md-none` – Hides an element from medium screens onwards.
- `d-none d-md-block` – Displays an element from medium screens onwards.

## 10. Application in MFG-CP-01

Bootstrap components can be used in the MFG-CP-01 project to create a professional and responsive manufacturing dashboard.

| Component | Practical application |
|---|---|
| Navbar | Navigate between dashboard pages |
| Cards | Display inventory and production statistics |
| Alerts | Show successful updates and errors |
| Tables | Display inventory and material records |
| Modal | Add or update material details |
| Icons | Improve action buttons and navigation |

## 11. Key Takeaways

1. Bootstrap components provide reusable UI elements.
2. Navbar supports responsive navigation.
3. Cards display information in organized containers.
4. Alerts communicate status messages.
5. Tables display structured data.
6. Modals provide popup forms and dialogs.
7. Bootstrap Icons improve visual clarity.
8. Bootstrap JavaScript enables interactive components.

**Conclusion:** Bootstrap 5 Components & Icons help developers build responsive, interactive, and professional user interfaces with less custom code.