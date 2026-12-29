# CSS Grid Layouts – Foundation Notes

## 1. Introduction
CSS Grid is a two-dimensional layout system used to arrange elements into rows and columns. It helps create structured and responsive web page layouts.

## 2. Grid Container and Grid Items
- **Grid Container:** Parent element with `display: grid`.
- **Grid Items:** Direct child elements inside the grid container.

```css
.container {
    display: grid;
}
```

## 3. Rows and Columns
- Rows arrange items horizontally.
- Columns arrange items vertically.
- `grid-template-columns` defines column sizes.
- `grid-template-rows` defines row sizes.

## 4. Important CSS Grid Properties

| Property | Description |
|---|---|
| `display: grid` | Creates a grid container |
| `grid-template-columns` | Defines column structure |
| `grid-template-rows` | Defines row structure |
| `gap` | Adds spacing between rows and columns |
| `grid-column` | Controls an item's column placement |
| `grid-row` | Controls an item's row placement |
| `grid-template-areas` | Defines named layout areas |
| `grid-area` | Assigns an item to a named area |
| `justify-items` | Aligns items horizontally inside their cells |
| `align-items` | Aligns items vertically inside their cells |

## 5. Fraction Unit (fr)
The `fr` unit represents a fraction of the available space in a grid container.

Example:
```css
.container {
    display: grid;
    grid-template-columns: 1fr 2fr 1fr;
}
```
The middle column receives twice the available fraction of either side column.

## 6. Grid Gap
The `gap` property creates spacing between grid rows and columns.

```css
.container {
    display: grid;
    gap: 20px;
}
```

## 7. Grid Template Areas
Grid areas allow us to define a page layout using meaningful names.

Example:
```css
.container {
    display: grid;
    grid-template-areas:
        "header header"
        "sidebar main"
        "footer footer";
}

.header {
    grid-area: header;
}

.sidebar {
    grid-area: sidebar;
}

.main {
    grid-area: main;
}

.footer {
    grid-area: footer;
}
```

## 8. Repeat, Auto-fit and Minmax
- `repeat()` reduces repetition when defining grid tracks.
- `auto-fit` automatically fits as many columns as possible.
- `minmax()` defines minimum and maximum track sizes.

Example:
```css
.gallery {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
}
```

## 9. CSS Grid vs Flexbox

| CSS Grid | Flexbox |
|---|---|
| Two-dimensional layout | One-dimensional layout |
| Controls rows and columns | Controls one direction at a time |
| Suitable for page layouts | Suitable for navigation and component alignment |

## 10. Advantages of CSS Grid
- Creates structured layouts.
- Controls rows and columns together.
- Supports responsive designs.
- Reduces complex positioning.
- Makes dashboard and gallery layouts easier.

## 11. Real-World Applications
- Admin dashboards.
- Image galleries.
- Website page layouts.
- Product listing pages.
- Responsive application interfaces.

## Conclusion
CSS Grid is a powerful two-dimensional layout system that helps developers create organized, flexible and responsive web layouts.