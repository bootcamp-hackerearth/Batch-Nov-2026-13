# CSS Typography, Positioning & Variables – Foundation Notes

## 1. CSS Typography

CSS Typography controls how text appears on a webpage. It improves readability and visual appearance.

### Important Typography Properties

| Property | Description |
|---|---|
| `font-family` | Sets the font style |
| `font-size` | Sets the text size |
| `font-weight` | Controls text boldness |
| `font-style` | Sets normal or italic style |
| `color` | Sets text color |
| `text-align` | Aligns text |
| `line-height` | Controls spacing between lines |
| `text-decoration` | Adds underline, overline, etc. |
| `letter-spacing` | Controls spacing between letters |
| `text-transform` | Changes text case |

### Example

```css
h1 {
    font-family: Arial, sans-serif;
    font-size: 2rem;
    font-weight: bold;
    color: navy;
    text-align: center;
}
```

## 2. CSS Positioning

CSS Positioning controls how elements are placed on a webpage.

### Types of Positioning

**1. Static**
- Default positioning.
- Elements follow normal document flow.
- Top, left, right and bottom properties do not affect placement.

**2. Relative**
- Element stays in its normal flow.
- Can be moved relative to its original position.

**3. Absolute**
- Element is positioned relative to its nearest positioned ancestor.
- Removed from normal document flow.

**4. Fixed**
- Element stays in the same position relative to the browser viewport.
- Does not move when scrolling.

**5. Sticky**
- Element behaves like relative initially.
- Sticks to a specified position when scrolling.

### Important Properties

- `top`
- `right`
- `bottom`
- `left`
- `z-index`

### Example

```css
header {
    position: sticky;
    top: 0;
    z-index: 100;
}
```

## 3. CSS Variables

CSS Variables are reusable values that can be stored and accessed throughout a stylesheet.

They help maintain consistent colors, fonts, spacing and other styles.

### Syntax

- Variables are declared using `--`.
- They are accessed using `var()`.

### Example

```css
:root {
    --primary-color: blue;
    --text-color: black;
    --main-font: Arial, sans-serif;
}

h1 {
    color: var(--primary-color);
    font-family: var(--main-font);
}
```

### Advantages
- Reduces repeated values.
- Makes CSS easier to maintain.
- Allows quick theme changes.
- Improves consistency.

## 4. Light and Dark Themes

CSS Variables can be used to create light and dark themes.

### Example

```css
:root {
    --bg-color: white;
    --text-color: black;
}

.dark-theme {
    --bg-color: #222;
    --text-color: white;
}

body {
    background-color: var(--bg-color);
    color: var(--text-color);
}
```

Applying the `dark-theme` class to the appropriate element changes the theme colors.

## 5. CSS Hover and Focus States

Pseudo-classes apply styles when an element is in a particular state.

### Hover (`:hover`)
- Applied when the mouse pointer moves over an element.
- Commonly used for buttons and links.

### Focus (`:focus`)
- Applied when an element receives keyboard or other input focus.
- Important for keyboard accessibility.

### Example

```css
button:hover {
    background-color: darkblue;
}

button:focus {
    outline: 3px solid orange;
}
```

## 6. CSS Transitions

Transitions make changes in CSS properties happen smoothly over a specified duration.

### Important Properties

- `transition-property`
- `transition-duration`
- `transition-timing-function`
- `transition-delay`

### Example

```css
button {
    background-color: blue;
    transition: background-color 0.3s ease;
}

button:hover {
    background-color: green;
}
```

## 7. CSS Font Stack

A font stack defines multiple fonts as fallbacks.

If the first font is unavailable, the browser tries the next font.

### Example

```css
body {
    font-family: Arial, Helvetica, sans-serif;
}
```

## 8. Summary

| Concept | Main Purpose |
|---|---|
| Typography | Controls text appearance |
| Positioning | Controls element placement |
| CSS Variables | Stores reusable CSS values |
| Themes | Supports light and dark appearances |
| Hover | Styles mouse interaction |
| Focus | Styles keyboard/input interaction |
| Transitions | Creates smooth visual changes |
| Font Stack | Provides fallback fonts |

**Conclusion:** CSS Typography, Positioning and Variables help create readable, consistent, responsive and user-friendly web pages.