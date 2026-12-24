# W7D1 – Flexbox Layouts

## 1. What is Flexbox?

Flexbox stands for Flexible Box Layout.

It is a CSS layout system used to arrange HTML elements in rows or columns.

It makes responsive layouts easier to create.

## 2. Flex Container and Flex Items

- Flex container: the parent element with display: flex.
- Flex items: the child elements inside the flex container.

## 3. Important Flexbox Properties

### display
Enables Flexbox layout.

Example: display: flex;

### flex-direction
Controls the direction of items.

- row
- column
- row-reverse
- column-reverse

### justify-content
Aligns items along the main axis.

Examples:
- center
- space-between
- space-around
- space-evenly

### align-items
Aligns items along the cross axis.

### flex-wrap
Allows items to move to another line when space is insufficient.

### gap
Creates spacing between flex items.

### flex-grow
Controls how much an item grows to occupy available space.

## 4. Practical Applications in MFG-CP-01

Flexbox can be used to:

- Arrange navigation links.
- Display dashboard cards in rows.
- Create responsive product card layouts.
- Align form inputs and buttons.
- Make elements adjust to different screen sizes.

## 5. Practical Examples

### Navigation Bar
display: flex;
justify-content: space-between;
align-items: center;

### Wrapping Cards
display: flex;
flex-wrap: wrap;
gap: 20px;

### Three-Column Layout
display: flex;
gap: 20px;

The middle card can use flex-grow: 2 to occupy more available space.

## 6. What I Learned

I learned how Flexbox arranges elements, how to align and distribute items, how wrapping works, and how flex-grow controls available space.

I can apply these concepts to create responsive navigation bars, dashboard cards and layouts in the MFG-CP-01 project.