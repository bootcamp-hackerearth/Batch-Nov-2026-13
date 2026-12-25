# CSS3 Core – Selectors & The Box Model

## 1. Introduction to CSS

CSS stands for Cascading Style Sheets. It is used to style and design HTML web pages.

CSS controls:
- Text colour and font size.
- Background colours.
- Element spacing and alignment.
- Borders and layouts.
- Responsive page design.

**Why CSS is used:**

CSS separates the design from HTML structure, making websites attractive, consistent and easier to maintain.

## 2. CSS Selectors

CSS selectors are used to select HTML elements and apply styles to them.

### Types of CSS Selectors

**1. Element Selector**

Selects all HTML elements with a particular tag name.

Example:
```css
h1 {
    color: blue;
}
```
This applies blue colour to all h1 headings.

**2. Class Selector**

Selects HTML elements using their class name. A dot (.) is used before the class name.

Example:
```css
.card {
    background-color: lightgray;
}
```

**3. ID Selector**

Selects an HTML element using its unique ID. A hash (#) is used before the ID name.

Example:
```css
#success {
    color: green;
}
```

**4. Universal Selector**

Selects all HTML elements.

Example:
```css
* {
    margin: 0;
    padding: 0;
}
```

**5. Group Selector**

Applies the same style to multiple elements.

Example:
```css
h1, h2, p {
    font-family: Arial, sans-serif;
}
```

## 3. CSS Box Model

The CSS Box Model explains how every HTML element is represented as a rectangular box.

It contains four main components:

1. **Content:** The actual text, image or other content inside an element.
2. **Padding:** Space between the content and the border.
3. **Border:** The boundary surrounding the padding and content.
4. **Margin:** Space outside the border, separating the element from other elements.

### Example

```css
.card {
    width: 300px;
    padding: 20px;
    border: 2px solid black;
    margin: 15px;
}
```

Here:
- Width = 300px
- Padding = 20px
- Border = 2px
- Margin = 15px

## 4. Box-Sizing Property

The box-sizing property controls how the total width and height of an element are calculated.

**Content-box:**
- Default CSS behaviour.
- Width includes only the content.
- Padding and border are added outside the specified width.

**Border-box:**
- Width includes content, padding and border.
- Makes layout calculations easier and more predictable.

Example:

```css
* {
    box-sizing: border-box;
}
```

This applies border-box sizing to all elements.

## 5. CSS Units – rem

The rem unit stands for root em.

- It is relative to the root HTML element's font size.
- The default browser root font size is usually 16px.
- 1rem = 16px when the root font size is 16px.
- 2rem = 32px.

Example:

```css
h1 {
    font-size: 2rem;
}

.card {
    padding: 1rem;
}
```

**Advantages:**
- Helps maintain consistent sizing.
- Supports scalable layouts.
- Makes responsive design easier.

## 6. CSS Display Property

The display property controls how an HTML element is displayed.

Common values:

**1. block**
- Starts on a new line.
- Occupies the available width by default.

**2. inline**
- Does not start on a new line.
- Occupies only the required content space.

**3. inline-block**
- Behaves like inline but allows width and height settings.

**4. none**
- Hides the element completely.
- The element does not occupy layout space.

Example:

```css
.success-message {
    display: block;
}

.hidden-message {
    display: none;
}
```

This can be used to show or hide a success message.

## 7. Practical Application in MFG-CP-01

These CSS concepts can be applied to the Materials Planner application.

- Selectors can style headings, buttons, forms and cards.
- The box model helps maintain proper spacing between UI components.
- Border-box makes element sizing predictable.
- rem units help create scalable typography and spacing.
- Display properties help show or hide messages based on application state.

## 8. Advantages of CSS

- Improves website appearance.
- Separates content from presentation.
- Reduces repeated styling.
- Makes maintenance easier.
- Supports responsive web design.
- Provides consistent layouts across pages.

## 9. Conclusion

CSS is an important technology for designing attractive and user-friendly web pages. CSS selectors help target HTML elements, while the box model controls spacing and dimensions. Properties such as box-sizing, rem and display help create consistent and maintainable layouts.