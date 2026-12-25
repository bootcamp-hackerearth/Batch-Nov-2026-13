# W7D2 – CSS Grid Layouts

## 1. What is CSS Grid?

CSS Grid is a CSS layout system used to arrange HTML elements in rows and columns.

It helps create structured and responsive webpage layouts.

## 2. Grid Container and Grid Items

- Grid container: The parent element with display: grid.
- Grid items: The child elements inside the grid container.

## 3. Important CSS Grid Properties

### display
Enables Grid layout.

Example: display: grid;

### grid-template-columns
Defines the number and width of columns.

Example: grid-template-columns: 1fr 2fr 1fr;

### grid-template-rows
Defines row sizes.

### gap
Creates space between grid rows and columns.

### grid-template-areas
Allows us to name and organize different page sections.

### grid-area
Places an element inside a named grid area.

### repeat()
Repeats a column or row definition.

### minmax()
Defines minimum and maximum sizes for grid tracks.

### auto-fit
Automatically adjusts the number of columns based on available space.

## 4. Practical Applications in MFG-CP-01

CSS Grid can be used to:

- Arrange dashboard cards.
- Display material and inventory information.
- Create header, sidebar, main and footer layouts.
- Build responsive dashboards.
- Organize production and planning information.

## 5. Practical Examples

### Three-Column Grid
grid-template-columns: 1fr 2fr 1fr;

### Dashboard Layout
grid-template-areas:
    "header header"
    "sidebar main"
    "footer footer";

### Responsive Image Gallery
grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));

## 6. What I Learned

I learned how CSS Grid organizes elements into rows and columns, how fractional units control column sizes, how named grid areas structure a page, and how auto-fit and minmax create responsive layouts.