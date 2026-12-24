# W6D3 – Accessibility & HTML Review

## 1. What is Accessibility?

Accessibility means designing websites so that everyone can use them easily, including people with disabilities.

## 2. Why is Accessibility Important?

- Makes websites easier to use.
- Helps people who use screen readers.
- Allows users to navigate using a keyboard.
- Makes text and buttons easier to understand.
- Improves the overall user experience.

## 3. Important Concepts

### Semantic HTML
Use meaningful HTML elements such as:
- `<header>` – Page header.
- `<nav>` – Navigation links.
- `<main>` – Main page content.
- `<section>` – Related content.
- `<footer>` – Footer information.

### Keyboard Navigation
Users should be able to navigate a website without a mouse.

Important keys:
- Tab – Move to the next element.
- Shift + Tab – Move to the previous element.
- Enter – Activate links and buttons.
- Space – Activate buttons and checkboxes.

### Colour Contrast
Text and background colours should have sufficient contrast so users can read content easily.

### ARIA
ARIA attributes provide additional information to assistive technologies.

Example: `aria-label="Run MRP"`

### Lighthouse
Lighthouse is a Chrome DevTools tool used to check website quality, including accessibility.

## 4. HTML Form Accessibility

- Every input should have a proper label.
- Buttons should have meaningful text.
- Required fields should use the `required` attribute.
- Use suitable input types such as `number` and `date`.
- Display clear error messages.

## 5. Application in MFG-CP-01

In our MRP application, the MRP Run page allows users to enter the planning horizon and start an MRP calculation.

We will:
- Add proper labels to form fields.
- Use HTML5 validation attributes.
- Make the form keyboard accessible.
- Use readable colours and sufficient contrast.
- Submit the form using JavaScript `fetch()`.
- Connect it to `POST /api/v1/mrp/runs`.

## 6. Practical Example

```html
<label for="horizon">Planning Horizon (weeks)</label>

<input
    type="number"
    id="horizon"
    name="horizon"
    min="1"
    max="26"
    value="12"
    required
>

<button type="submit">Run MRP</button>
```

This example ensures that the planning horizon is entered as a number between 1 and 26.

## 7. What I Learned

1. Accessibility makes websites usable by more people.
2. Semantic HTML improves page structure.
3. Keyboard navigation helps users who cannot use a mouse.
4. Colour contrast improves readability.
5. Lighthouse helps identify accessibility problems.