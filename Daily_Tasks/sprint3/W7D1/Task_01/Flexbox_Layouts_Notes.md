# Flexbox Layouts – Foundation Notes

## 1. Introduction
CSS Flexbox (Flexible Box Layout) is a one-dimensional layout model used to arrange elements in rows or columns. It helps create responsive and flexible layouts easily.

## 2. Flex Container and Flex Items
- **Flex Container:** Parent element with `display: flex`.
- **Flex Items:** Direct child elements inside the flex container.

```css
.container {
    display: flex;
}
```

## 3. Main Axis and Cross Axis
- **Main Axis:** Primary direction in which flex items are arranged.
- **Cross Axis:** Perpendicular direction to the main axis.
- `flex-direction` determines the main axis.

## 4. Important Flexbox Properties

### Container Properties

| Property | Description |
|---|---|
| `display: flex` | Creates a flex container |
| `flex-direction` | Sets row or column direction |
| `justify-content` | Aligns items along the main axis |
| `align-items` | Aligns items along the cross axis |
| `flex-wrap` | Allows items to wrap into multiple lines |
| `gap` | Adds space between items |
| `align-content` | Controls spacing between flex lines |

### Item Properties

| Property | Description |
|---|---|
| `flex-grow` | Controls how much an item can grow |
| `flex-shrink` | Controls how much an item can shrink |
| `flex-basis` | Sets the initial size of an item |
| `flex` | Shorthand for grow, shrink and basis |
| `align-self` | Overrides the container's alignment for one item |

## 5. Justify Content
The `justify-content` property aligns items along the main axis.

Common values:
- `flex-start`
- `flex-end`
- `center`
- `space-between`
- `space-around`
- `space-evenly`

## 6. Flex Direction
- `row` – Items arranged horizontally.
- `row-reverse` – Items arranged horizontally in reverse order.
- `column` – Items arranged vertically.
- `column-reverse` – Items arranged vertically in reverse order.

## 7. Flex Wrap and Gap
- `flex-wrap: wrap` moves items to the next line when space is insufficient.
- `flex-wrap: nowrap` keeps all items in one line.
- `gap` creates spacing between flex items.

## 8. Flex Grow
`flex-grow` determines how available free space is distributed among flex items.

Example:
```css
.card {
    flex-grow: 1;
}

.middle-card {
    flex-grow: 2;
}
```
The middle card receives twice the available growth share compared to the other cards, assuming equal flex bases and other flex factors.

## 9. Advantages of Flexbox
- Creates responsive layouts easily.
- Simplifies horizontal and vertical alignment.
- Distributes available space efficiently.
- Supports wrapping of elements.
- Reduces the need for complex positioning.

## 10. Real-World Applications
- Navigation bars.
- Product card layouts.
- Responsive page sections.
- Centering content.
- Header and footer layouts.

## Conclusion
CSS Flexbox is a powerful layout technique for building flexible, responsive and well-aligned web interfaces.