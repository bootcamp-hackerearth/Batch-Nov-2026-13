# W6D3 – Accessibility & HTML Review

## 1. What is Web Accessibility?

Web accessibility means designing websites so that everyone can use them, including people with disabilities.

It helps users navigate and understand websites using keyboards, screen readers and other assistive technologies.

## 2. Why is Accessibility Important?

- Makes websites usable for more people.
- Improves navigation and readability.
- Helps users who cannot use a mouse.
- Makes web applications easier to understand.
- Improves overall user experience.

## 3. Important Accessibility Concepts

| Concept | Purpose |
|---|---|
| Semantic HTML | Gives meaning to page elements |
| Alt text | Describes images to screen readers |
| Labels | Identify form input fields |
| Keyboard navigation | Allows users to navigate without a mouse |
| Focus indicator | Shows which element is currently selected |
| Colour contrast | Makes text easier to read |
| ARIA attributes | Provide additional accessibility information when needed |

## 4. Keyboard Navigation

A website should be usable with a keyboard.

Important keyboard keys:

- Tab – Move to the next interactive element.
- Shift + Tab – Move to the previous element.
- Enter – Activate a link or button.
- Space – Activate buttons and checkboxes.
- Arrow keys – Navigate certain controls and menus.

A visible focus indicator helps users identify their current position.

## 5. Colour Contrast

Colour contrast is the difference between the foreground and background colours.

Good contrast makes text easier to read.

WCAG AA guidelines generally recommend:
- 4.5:1 contrast for normal text.
- 3:1 contrast for large text.

We can use a contrast checker to identify colours that need improvement.

## 6. HTML Form Accessibility

Forms should be easy to understand and complete.

Important practices:

- Use a `<label>` for every input.
- Connect labels and inputs using `for` and `id`.
- Use appropriate input types.
- Add `required`, `min`, `max` and `pattern` where needed.
- Display understandable validation messages.
- Do not communicate errors using colour alone.

## 7. Lighthouse Audit

Lighthouse is a browser auditing tool available in Chrome DevTools.

It checks:
- Performance
- Accessibility
- Best Practices
- SEO

It provides scores and suggestions to improve a website.

## 8. JavaScript Fetch API

The Fetch API allows JavaScript to communicate with backend APIs.

It can send requests and receive responses without reloading the entire web page.

Example:

```javascript
fetch("/api/v1/mrp/runs", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        mps_id: 1
    })
});
```

Here, JavaScript sends an HTTP POST request to the MRP API.

## 9. Application in MFG-CP-01 (MRP)

Accessibility will help production planners, inventory users and supervisors use the MRP application easily.

Examples:
- Keyboard-accessible navigation.
- Clearly labelled MRP form fields.
- Readable text and sufficient colour contrast.
- Accessible validation messages.
- Form submission using JavaScript Fetch API.
- Clear feedback after an MRP run request.

## 10. Key Learnings

1. Accessibility makes websites usable by different people.
2. Semantic HTML and labels improve accessibility.
3. Keyboard navigation allows users to work without a mouse.
4. Colour contrast improves readability.
5. Lighthouse helps identify accessibility issues.
6. Fetch API connects the frontend with backend services.