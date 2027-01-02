# Bootstrap 5: Setup, Grid & Utilities

## 1. Introduction to Bootstrap 5

Bootstrap 5 is a popular open-source CSS framework used to create responsive and mobile-first websites quickly.

**Why Bootstrap is used:**
- Reduces the amount of custom CSS required.
- Provides ready-made CSS classes and components.
- Helps create responsive layouts.
- Maintains consistent design across devices.

## 2. Bootstrap 5 Setup Using CDN

CDN (Content Delivery Network) allows us to use Bootstrap without downloading or installing it locally.

Add the following inside the HTML `<head>`:

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
```

Add this script before the closing `</body>` tag when JavaScript-powered Bootstrap components are needed:

```html
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
```

## 3. Bootstrap Containers

Containers are used to organize and align page content.

- `container`: Responsive fixed-width container.
- `container-fluid`: Full-width container.
- `container-md`: Container behavior based on the medium breakpoint.

Example:

```html
<div class="container">
    <h2>Dashboard</h2>
</div>
```

## 4. Bootstrap Grid System

Bootstrap uses a 12-column grid system to create responsive layouts.

Main classes:

- `container`: Holds the layout.
- `row`: Creates a horizontal row.
- `col`: Creates equal-width columns.
- `col-md-6`: Takes 6 columns from medium screens upward.
- `col-lg-4`: Takes 4 columns from large screens upward.

Example:

```html
<div class="container">
    <div class="row">
        <div class="col-md-6">First Column</div>
        <div class="col-md-6">Second Column</div>
    </div>
</div>
```

## 5. Responsive Breakpoints

Bootstrap provides breakpoints to adjust layouts based on screen width.

| Breakpoint | Minimum width |
|---|---:|
| xs | Below 576px |
| sm | 576px |
| md | 768px |
| lg | 992px |
| xl | 1200px |
| xxl | 1400px |

Example:

```html
<div class="col-12 col-md-6 col-lg-4">
    Responsive Card
</div>
```

This displays one column on mobile, two columns on medium screens and three columns on large screens.

## 6. Bootstrap Utility Classes

Utility classes provide ready-made styles for common design requirements.

### Spacing utilities

- `m-3`: Margin on all sides.
- `mt-3`: Margin top.
- `mb-3`: Margin bottom.
- `p-3`: Padding on all sides.
- `px-3`: Horizontal padding.
- `py-3`: Vertical padding.

### Background and text utilities

- `bg-primary`: Primary background.
- `bg-success`: Success background.
- `text-white`: White text.
- `text-center`: Center-aligned text.
- `text-muted`: Muted text.

### Display utilities

- `d-none`: Hides an element.
- `d-block`: Displays an element as a block.
- `d-flex`: Enables flexbox.
- `d-md-none`: Hides an element from medium screens upward.
- `d-none d-md-block`: Shows an element only from medium screens upward.

Example:

```html
<p class="d-none d-md-block">
    This message is visible on medium and larger screens.
</p>
```

## 7. Practical Dashboard Example

Bootstrap can be used to create a responsive dashboard with cards.

```html
<div class="container my-4">
    <h2 class="mb-4">Dashboard</h2>

    <div class="row g-3">
        <div class="col-12 col-md-6 col-lg-4">
            <div class="card p-3">
                <h5>Total Users</h5>
                <p>1250</p>
            </div>
        </div>

        <div class="col-12 col-md-6 col-lg-4">
            <div class="card p-3">
                <h5>Total Orders</h5>
                <p>850</p>
            </div>
        </div>

        <div class="col-12 col-md-6 col-lg-4">
            <div class="card p-3">
                <h5>Total Revenue</h5>
                <p>45000</p>
            </div>
        </div>
    </div>
</div>
```

## 8. Application in MFG-CP-01

Bootstrap 5 can be used in the MFG-CP-01 application to:

- Build responsive dashboard layouts.
- Arrange dashboard cards using rows and columns.
- Create consistent spacing with utility classes.
- Show or hide elements based on screen size.
- Reduce custom CSS and improve maintainability.

## 9. Key Takeaways

1. Bootstrap 5 is a mobile-first CSS framework.
2. CDN provides a quick way to include Bootstrap.
3. The grid system uses containers, rows and columns.
4. Responsive breakpoints help adapt layouts to different devices.
5. Utility classes simplify spacing, colors and display control.
6. Bootstrap makes dashboard development faster and more consistent.
mkdir Daily_Tasks\sprint3\W7D4\Task_02