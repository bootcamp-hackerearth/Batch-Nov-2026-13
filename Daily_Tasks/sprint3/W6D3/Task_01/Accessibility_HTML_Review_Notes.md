
# Accessibility & HTML Review

## 1. HTML Accessibility

HTML Accessibility means designing web pages so that everyone, including people with disabilities, can access and use them.

### Why Accessibility is Important

- Makes websites usable for everyone.
- Helps screen readers understand webpage content.
- Improves keyboard navigation.
- Provides a better user experience.
- Makes websites more inclusive.

## 2. Important Accessibility Concepts

### Semantic HTML

Semantic HTML elements clearly describe their purpose.

Examples:
- `<header>` - Defines the page header.
- `<nav>` - Defines navigation links.
- `<main>` - Defines the main content.
- `<section>` - Groups related content.
- `<article>` - Defines independent content.
- `<footer>` - Defines the page footer.

### Alternative Text (alt)

- The alt attribute provides a text description of an image.
- Screen readers use it to explain images to visually impaired users.

Example:
`<img src="student.jpg" alt="Student studying in a classroom">`

### Labels

- Labels describe form input fields.
- They help users and screen readers understand input purpose.
- The `for` attribute connects a label with an input ID.

Example:
`<label for="email">Email</label>`
`<input type="email" id="email">`

### Keyboard Accessibility

- Users should be able to navigate a website using a keyboard.
- Interactive elements should be reachable using the Tab key.
- Buttons and links should support keyboard interaction.

### ARIA Attributes

ARIA means Accessible Rich Internet Applications.

- ARIA attributes provide additional accessibility information.
- `aria-label` provides an accessible name.
- `aria-describedby` connects an element to its description.
- `aria-hidden` hides decorative or irrelevant content from assistive technologies.

## 3. HTML Review

HTML review means checking HTML code for correctness, structure, readability and accessibility.

### Important HTML Review Points

- Use proper HTML document structure.
- Use semantic elements wherever appropriate.
- Maintain correct heading order.
- Add meaningful alt text to informative images.
- Associate labels with form controls.
- Use meaningful link text.
- Ensure interactive elements are keyboard accessible.
- Avoid unnecessary or duplicate elements.

## 4. Where These Concepts Are Used in MFG-CP-01

- Semantic HTML helps organize manufacturing application pages.
- Labels make forms easier to understand.
- Keyboard accessibility helps users navigate forms and tables.
- Alt text describes meaningful images and icons.
- Proper HTML structure improves maintainability.

## 5. Key Takeaways

- Accessibility makes websites usable by different users.
- Semantic HTML improves webpage structure.
- Alt text describes images.
- Labels improve form accessibility.
- Keyboard navigation supports users who cannot use a mouse.
- ARIA provides additional accessibility information.
- HTML review helps maintain clean and accessible code.
