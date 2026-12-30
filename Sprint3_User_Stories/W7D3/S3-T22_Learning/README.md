# W7D3 – S3-T22: Responsive Design & Media Queries

## User story
As a trainee developer, I want to understand Responsive Design & Media Queries in simple steps so that I can confidently start the day’s implementation without confusion.

## Learning
1. Responsive design makes a page usable at different screen widths.
2. The viewport meta tag tells phones to use their actual screen width.
3. Start with a mobile layout (mobile-first).
4. Use flexible widths, Grid or Flexbox instead of fixed pixel widths.
5. Use media queries to change the layout at suitable breakpoints.
6. Check text, navigation, forms and horizontal scrolling at phone and tablet widths.

## Example
```css
.cards { display: grid; grid-template-columns: 1fr; gap: 1rem; }
@media (min-width: 48rem) {
  .cards { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
```
At narrow widths cards stack; at wider widths two cards fit side by side.

## Checklist
- Explain mobile-first design.
- Explain viewport and media queries.
- Identify a fixed-width layout that can overflow.
- Test at phone and tablet widths using browser developer tools.
