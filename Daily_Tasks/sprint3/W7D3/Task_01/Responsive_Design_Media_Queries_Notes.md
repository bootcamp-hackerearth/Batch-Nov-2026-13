# Responsive Design & Media Queries

## 1. What is Responsive Web Design?

Responsive Web Design is an approach used to make websites adjust automatically to different screen sizes and devices such as mobiles, tablets, and desktops.

**Purpose:**
- Provide a better user experience on all devices.
- Avoid horizontal scrolling.
- Make content readable and accessible.
- Maintain a consistent layout.

## 2. Viewport

The viewport is the visible area of a webpage on a device.

The following meta tag helps the browser display the page according to the device width:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

## 3. Mobile-First Design

Mobile-first design means developing the website for smaller screens first and then improving the layout for larger screens.

**Advantages:**
- Better mobile experience.
- Simple and clean layout.
- Easier responsive development.
- Improved content prioritization.

## 4. Media Queries

Media queries are CSS rules used to apply different styles based on screen size or device characteristics.

**Syntax:**

```css
@media (max-width: 600px) {
    body {
        font-size: 14px;
    }
}
```

## 5. Common Breakpoints

| Device | Approximate Width |
|---|---:|
| Mobile | 375px |
| Tablet | 768px |
| Desktop | 1280px |

These are testing widths, not fixed rules. Breakpoints should be selected based on the content and layout.

## 6. Common Media Query Conditions

- `max-width`: Applies styles up to a specified width.
- `min-width`: Applies styles from a specified width and above.
- `orientation`: Targets portrait or landscape orientation.

Example:

```css
@media (min-width: 768px) {
    .container {
        max-width: 1100px;
        margin: auto;
    }
}
```

## 7. Responsive Layout Example

A dashboard can display its navigation above the content on mobile screens and as a sidebar on larger screens.

```css
/* Mobile-first layout */
.dashboard {
    display: grid;
    grid-template-columns: 1fr;
    gap: 15px;
}

/* Tablet and desktop layout */
@media (min-width: 768px) {
    .dashboard {
        grid-template-columns: 250px 1fr;
    }
}
```

## 8. Fluid Layouts and Flexible Images

Use relative units such as `%`, `rem`, and `vw` to create flexible layouts.

For responsive images:

```css
img {
    max-width: 100%;
    height: auto;
}
```

This prevents images from overflowing their containers.

## 9. Preventing Horizontal Overflow

Useful CSS properties:

```css
* {
    box-sizing: border-box;
}

body {
    margin: 0;
}

.container {
    width: 100%;
    max-width: 1200px;
    margin: auto;
    padding: 15px;
}
```

Avoid fixed widths that are larger than the available screen space.

## 10. Where Responsive Design Is Used

In the MFG-CP-01 application, responsive design can be used for:
- Dashboard pages.
- Sidebar navigation.
- Machine and equipment information.
- Maintenance forms.
- Tables and status cards.

## 11. Key Takeaways

1. Responsive design makes websites work across different screen sizes.
2. Mobile-first development starts with the smallest screen.
3. Media queries apply styles at selected breakpoints.
4. Flexible layouts and images prevent overflow.
5. Always test layouts on mobile, tablet, and desktop sizes.# Responsive Design & Media Queries

## 1. What is Responsive Web Design?

Responsive Web Design is an approach used to make websites adjust automatically to different screen sizes and devices such as mobiles, tablets, and desktops.

**Purpose:**
- Provide a better user experience on all devices.
- Avoid horizontal scrolling.
- Make content readable and accessible.
- Maintain a consistent layout.

## 2. Viewport

The viewport is the visible area of a webpage on a device.

The following meta tag helps the browser display the page according to the device width:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

## 3. Mobile-First Design

Mobile-first design means developing the website for smaller screens first and then improving the layout for larger screens.

**Advantages:**
- Better mobile experience.
- Simple and clean layout.
- Easier responsive development.
- Improved content prioritization.

## 4. Media Queries

Media queries are CSS rules used to apply different styles based on screen size or device characteristics.

**Syntax:**

```css
@media (max-width: 600px) {
    body {
        font-size: 14px;
    }
}
```

## 5. Common Breakpoints

| Device | Approximate Width |
|---|---:|
| Mobile | 375px |
| Tablet | 768px |
| Desktop | 1280px |

These are testing widths, not fixed rules. Breakpoints should be selected based on the content and layout.

## 6. Common Media Query Conditions

- `max-width`: Applies styles up to a specified width.
- `min-width`: Applies styles from a specified width and above.
- `orientation`: Targets portrait or landscape orientation.

Example:

```css
@media (min-width: 768px) {
    .container {
        max-width: 1100px;
        margin: auto;
    }
}
```

## 7. Responsive Layout Example

A dashboard can display its navigation above the content on mobile screens and as a sidebar on larger screens.

```css
/* Mobile-first layout */
.dashboard {
    display: grid;
    grid-template-columns: 1fr;
    gap: 15px;
}

/* Tablet and desktop layout */
@media (min-width: 768px) {
    .dashboard {
        grid-template-columns: 250px 1fr;
    }
}
```

## 8. Fluid Layouts and Flexible Images

Use relative units such as `%`, `rem`, and `vw` to create flexible layouts.

For responsive images:

```css
img {
    max-width: 100%;
    height: auto;
}
```

This prevents images from overflowing their containers.

## 9. Preventing Horizontal Overflow

Useful CSS properties:

```css
* {
    box-sizing: border-box;
}

body {
    margin: 0;
}

.container {
    width: 100%;
    max-width: 1200px;
    margin: auto;
    padding: 15px;
}
```

Avoid fixed widths that are larger than the available screen space.

## 10. Where Responsive Design Is Used

In the MFG-CP-01 application, responsive design can be used for:
- Dashboard pages.
- Sidebar navigation.
- Machine and equipment information.
- Maintenance forms.
- Tables and status cards.

## 11. Key Takeaways

1. Responsive design makes websites work across different screen sizes.
2. Mobile-first development starts with the smallest screen.
3. Media queries apply styles at selected breakpoints.
4. Flexible layouts and images prevent overflow.
5. Always test layouts on mobile, tablet, and desktop sizes.