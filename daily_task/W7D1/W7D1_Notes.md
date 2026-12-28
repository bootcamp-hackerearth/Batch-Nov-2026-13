# Flexbox Layouts – Foundation Notes

## 1. What is Flexbox?

Flexbox (Flexible Box Layout) is a CSS layout system used to arrange
HTML elements inside a container.

It helps position elements horizontally or vertically and distribute
available space between them.

## 2. Why do we use Flexbox?

Flexbox is useful because:

- It makes layouts easier to create.
- It aligns elements without complicated positioning.
- It distributes space between elements.
- It supports wrapping when items do not fit in one row.
- It helps create responsive layouts for different screen sizes.

## 3. Important Flexbox Concepts

### 3.1 display: flex

Enables Flexbox for a container.

Example:
.container {
    display: flex;
}

### 3.2 flex-direction

Controls the direction of the items.

- row: Items appear horizontally.
- column: Items appear vertically.
- row-reverse: Items appear in reverse horizontal order.
- column-reverse: Items appear in reverse vertical order.

### 3.3 justify-content

Aligns items along the main axis.

Common values:

- flex-start
- flex-end
- center
- space-between
- space-around
- space-evenly

Example:
.navbar {
    display: flex;
    justify-content: space-between;
}

### 3.4 align-items

Aligns items along the cross axis.

Common values:

- stretch
- flex-start
- flex-end
- center
- baseline

### 3.5 flex-wrap

Controls whether items stay on one line or move to another line.

- nowrap: All items remain on one line.
- wrap: Items move to the next line when necessary.
- wrap-reverse: Wrapped rows appear in reverse order.

### 3.6 gap

Adds spacing between Flexbox items.

Example:
.cards {
    display: flex;
    gap: 20px;
}

### 3.7 flex-grow

Controls how much an item can grow when extra space is available.

Example:
.card {
    flex-grow: 1;
}

.middle-card {
    flex-grow: 2;
}

The middle card receives twice the available growth share
compared with a card having flex-grow: 1.

## 4. Flex Container and Flex Items

Flex container:
The parent element with display: flex.

Flex items:
The direct child elements inside the Flex container.

Example:

<div class="container">
    <div>Item 1</div>
    <div>Item 2</div>
    <div>Item 3</div>
</div>

Here, container is the Flex container and the three div elements
are Flex items.

## 5. Where Flexbox Will Be Used in MFG-CP-01

Flexbox can help arrange:

- Dashboard navigation links.
- Dashboard cards.
- MRP run form controls.
- Buttons and action groups.
- Responsive page sections.

Example:

The MRP dashboard can use Flexbox to arrange summary cards
in a row on desktop screens and allow them to wrap on smaller screens.

## 6. Practical Example

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.product-list {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
}

.product-card {
    flex-grow: 1;
}

## 7. What I Learned

1. Flexbox is used to arrange elements inside a container.
2. justify-content controls spacing along the main axis.
3. align-items controls alignment along the cross axis.
4. flex-wrap allows items to move to another row.
5. flex-grow distributes available space among items.

## 8. Questions / Doubts

- How does flex-grow distribute extra space?
- What is the difference between justify-content and align-items?
- When should I use Flexbox instead of CSS Grid?
