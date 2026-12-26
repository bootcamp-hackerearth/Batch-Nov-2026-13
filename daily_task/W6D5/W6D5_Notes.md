# W6D5 – CSS Typography, Positioning & Variables

## 1. What is CSS Typography?

CSS Typography controls how text appears on a webpage.

It includes:
- `font-family`: Defines the font type.
- `font-size`: Defines the size of text.
- `font-weight`: Controls boldness.
- `line-height`: Controls spacing between lines.
- `text-align`: Aligns text left, right or center.
- `color`: Sets the text colour.

Example:

```css
body {
    font-family: Arial, sans-serif;
    font-size: 16px;
    line-height: 1.5;
}

h1 {
    font-size: 2rem;
    font-weight: bold;
    text-align: center;
}
```

## 2. What is CSS Positioning?

CSS positioning controls where an element appears on a webpage.

Common position values:

- `static`: Default position of an element.
- `relative`: Positions an element relative to its normal position.
- `absolute`: Positions an element relative to its nearest positioned ancestor.
- `fixed`: Keeps an element in the same position on the screen.
- `sticky`: Makes an element behave normally until it reaches a specified scroll position.

Example:

```css
header {
    position: sticky;
    top: 0;
    z-index: 1000;
}
```

This keeps the header visible while scrolling.

## 3. What are CSS Variables?

CSS variables store reusable values such as colours, font sizes and spacing.

They are declared using `--variable-name` and accessed using `var()`.

Example:

```css
:root {
    --primary-color: #0d6efd;
    --text-color: #212529;
    --page-background: #ffffff;
}

button {
    background-color: var(--primary-color);
    color: white;
}
```

Benefits:
- Avoid repeating values.
- Make styling easier to maintain.
- Change the application theme centrally.

## 4. Light and Dark Themes

CSS variables can be used to create different themes.

Example:

```css
:root {
    --background: #ffffff;
    --text: #212529;
}

[data-theme="dark"] {
    --background: #212529;
    --text: #ffffff;
}

body {
    background-color: var(--background);
    color: var(--text);
}
```

The `data-theme` attribute allows the page to switch between themes.

## 5. Hover, Focus and Transitions

- `:hover`: Applies styling when the mouse pointer is over an element.
- `:focus`: Applies styling when an element receives keyboard or other focus.
- `transition`: Makes visual changes happen smoothly.

Example:

```css
button {
    transition: background-color 0.3s ease;
}

button:hover {
    background-color: #084298;
}

button:focus-visible {
    outline: 3px solid orange;
}
```

## 6. Application in MFG-CP-01

These concepts will be used to:

- Improve typography on the MRP dashboard.
- Keep the navigation header visible while scrolling.
- Create consistent application colours using CSS variables.
- Support light and dark themes.
- Improve button and link interactions.
- Style dashboard cards showing item, BOM, MPS and inventory information.

## 7. Key Takeaways

1. Typography improves text readability.
2. Positioning controls where elements appear.
3. CSS variables store reusable design values.
4. Themes allow different colour appearances.
5. Hover, focus and transitions improve user interaction.