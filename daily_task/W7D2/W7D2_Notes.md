# W7D2 – CSS Grid Layouts

## 1. What is CSS Grid?

CSS Grid is a CSS layout system used to arrange webpage elements into rows and columns.

It helps developers create structured and responsive layouts.

## 2. Why is CSS Grid used?

- To create rows and columns.
- To arrange dashboard sections.
- To build responsive webpage layouts.
- To control the size and position of elements.
- To maintain consistent spacing.

## 3. Important CSS Grid Properties

| Property | Purpose |
|---|---|
| display: grid | Creates a grid container |
| grid-template-columns | Defines columns |
| grid-template-rows | Defines rows |
| gap | Adds spacing |
| grid-template-areas | Defines named layout areas |
| grid-area | Assigns an element to an area |
| fr | Represents a fraction of available space |
| minmax() | Defines minimum and maximum sizes |
| auto-fit | Fits available columns into the container |

## 4. Three-column Grid Example

```css
.container {
    display: grid;
    grid-template-columns: 1fr 2fr 1fr;
    gap: 20px;
}
```

This creates three columns. The middle column receives twice the available space of each side column.

## 5. Grid Areas

CSS Grid supports named areas such as:

- Header
- Sidebar
- Main
- Footer

These areas help organize a complete dashboard layout.

## 6. Responsive Grid

The `minmax()` and `auto-fit` properties help create flexible layouts that adjust to different screen sizes.

Example:

```css
.gallery {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
}
```

## 7. Application in MFG-CP-01

CSS Grid can be used to arrange MRP dashboard cards, create page layouts, organize inventory information and display responsive item lists.

## 8. Learning Outcome

I learned how CSS Grid organizes webpage content into rows and columns. I understood grid columns, fractions, gaps, grid areas and responsive layouts.