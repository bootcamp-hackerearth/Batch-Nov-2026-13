# W6D4 – CSS3 Core: Selectors & the Box Model

## 1. What is CSS?

CSS stands for Cascading Style Sheets. It is used to style HTML pages by changing colours, fonts, spacing, borders and layouts.

## 2. CSS Selectors

Selectors help us choose HTML elements and apply styles.

- Element selector: selects elements by tag name.
- Class selector: selects elements using a class.
- ID selector: selects an element using its ID.
- Attribute selector: selects elements using their attributes.
- Pseudo-class: applies styles during a particular state, such as hover or focus.

## 3. CSS Box Model

Every HTML element is treated as a box.

It contains:
1. Content
2. Padding
3. Border
4. Margin

Padding creates space inside the border, while margin creates space outside the border.

## 4. Box Sizing

The `box-sizing: border-box` property includes padding and border within the declared width and height.

It helps create predictable layouts.

## 5. CSS Units

- px: fixed unit.
- rem: relative to the root font size.
- em: relative to the element's font size.
- %: relative to the parent element.

## 6. Display Property

The display property controls how an element appears in the page layout.

- block: starts on a new line.
- inline: occupies only the required space.
- inline-block: allows width and height while flowing inline.
- none: hides the element.

## 7. Practical Example in MFG-CP-01

In the MRP application:

- Selectors can style navigation links, headings, buttons and input fields.
- Padding and margin can improve spacing in forms and tables.
- Borders can separate cards and sections.
- `border-box` can make page layouts consistent.
- `rem` can help maintain consistent typography.
- Responsive CSS can improve the application on mobile, tablet and desktop screens.

## 8. What I Learned

I learned how CSS selectors target HTML elements, how the box model controls spacing, how box-sizing works, and how CSS units and display properties help create consistent layouts.