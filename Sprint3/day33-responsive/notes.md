# W7D3 – Responsive Design & Media Queries

## 1. What is Responsive Design?

Responsive design means creating websites that adjust
automatically to different screen sizes.

It makes websites usable on mobile, tablet and desktop.

## 2. What are Media Queries?

Media queries apply different CSS styles depending on
screen width and device characteristics.

Example:

@media (max-width: 768px) {
    .container {
        grid-template-columns: 1fr;
    }
}

## 3. Important Concepts

- Viewport: The visible browser area.
- Breakpoint: The screen width where a layout changes.
- Media query: Applies CSS based on screen conditions.
- Mobile-first: Designing for mobile before larger screens.
- Overflow: Controls content exceeding its container.
- flex-wrap: Allows Flexbox items to move to another row.

## 4. Common Responsive Widths

- Mobile: 375px
- Tablet: 768px
- Desktop: 1280px

## 5. Responsive Layout Techniques

- Use flexible widths instead of fixed widths.
- Use CSS Grid and Flexbox.
- Use max-width: 100%.
- Use media queries for different screen sizes.
- Prevent unwanted horizontal scrolling.

## 6. What is Debounce?

Debounce delays an action until the user stops typing
for a specified amount of time.

Example: A 300ms debounce delays filtering until
300 milliseconds after the last keystroke.

It reduces unnecessary operations.

## 7. Application in MFG-CP-01

Responsive design will be used to:

- Arrange dashboard cards.
- Make navigation mobile-friendly.
- Adjust item forms and item lists.
- Make BOM and MPS pages responsive.
- Make planned orders tables scrollable.

A search input with 300ms debounce will be added
to the Items list.

## 8. What I Learned

I learned how responsive design adapts websites to
different screen sizes, how media queries define
breakpoints, and how mobile-first design improves
usability.

I also learned how debounce reduces unnecessary
filtering while searching.