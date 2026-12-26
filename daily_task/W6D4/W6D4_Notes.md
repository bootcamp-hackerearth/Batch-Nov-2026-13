# W6D4 – CSS3 Core: Selectors & the Box Model

## 1. What is CSS3?

CSS (Cascading Style Sheets) is used to style HTML web pages. It controls colours, fonts, spacing, borders, sizes and layouts.

In MFG-CP-01, CSS makes the MRP application attractive, consistent and user-friendly.

## 2. What are CSS Selectors?

CSS selectors are used to identify HTML elements that need styling.

Common types of selectors:

- **Element selector:** Selects elements by their HTML tag name.
- **Class selector:** Selects elements using a class name.
- **ID selector:** Selects a specific element using its ID.
- **Universal selector:** Selects all HTML elements.
- **Descendant selector:** Selects elements inside another element.

Example:

```css
h2 {
    color: navy;
}

.form-control {
    border-radius: 6px;
}

#mrpForm {
    padding: 1rem;
}
```

## 3. What is the CSS Box Model?

The CSS Box Model describes how space is arranged around every HTML element.

It consists of four parts:

1. **Content:** The actual text, image or other content.
2. **Padding:** Space between the content and border.
3. **Border:** The line surrounding the padding and content.
4. **Margin:** Space outside the border.

Example:

```css
.card {
    margin: 1rem;
    padding: 1.5rem;
    border: 1px solid #ccc;
}
```

## 4. What is box-sizing: border-box?

By default, an element's total width includes its content, padding and border separately.

Using `box-sizing: border-box` includes padding and border within the specified width.

Example:

```css
* {
    box-sizing: border-box;
}
```

This makes element sizing and page layouts easier to manage.

## 5. What are rem Units?

`rem` is a CSS measurement unit based on the root HTML font size.

It is commonly used for font sizes, margins and padding.

Example:

```css
.card {
    padding: 1rem;
    margin-bottom: 1.5rem;
}
```

Using `rem` helps maintain consistent and scalable spacing.

## 6. What is the CSS Display Property?

The `display` property controls how an HTML element appears in the page layout.

Common values:

- `block`: Starts on a new line and generally occupies the available width.
- `inline`: Appears within the current line.
- `inline-block`: Appears inline but supports width and height.
- `flex`: Creates a flexible layout.
- `grid`: Creates a grid layout.
- `none`: Hides the element.

Example:

```css
.success-message {
    display: none;
}

.success-message.show {
    display: block;
}
```

## 7. Application in MFG-CP-01

CSS selectors and the box model will be used to:

- Style MRP form headings and input fields.
- Apply consistent padding, borders and margins to cards.
- Control the size and appearance of dashboard components.
- Display success messages after an MRP run.
- Maintain a consistent layout across desktop, tablet and mobile screens.

## 8. Key Takeaways

1. CSS selectors identify HTML elements that need styling.
2. The box model consists of content, padding, border and margin.
3. `box-sizing: border-box` makes element sizing easier.
4. `rem` helps maintain consistent and scalable spacing.
5. The display property controls how elements appear in a layout.