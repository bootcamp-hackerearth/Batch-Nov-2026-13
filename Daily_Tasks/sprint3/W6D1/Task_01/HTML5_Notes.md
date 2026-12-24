# Sprint 3 – W6D1

## S3-T01: HTML5 Document Structure & Semantic Elements

### 1. Introduction to HTML5

**Definition:**

HTML5 (HyperText Markup Language 5) is a markup language used to structure and present content on web pages.

**Why HTML5 is used:**
- To create web page structures.
- To organize content using semantic elements.
- To create forms and tables.
- To embed images, audio and video.
- To improve accessibility and SEO.
- To integrate with CSS and JavaScript.

**Application in MFG-CP-01:**

HTML5 will be used to structure the MRP application, including its header, navigation, material planning forms, data tables and content sections.
## 2. Basic HTML5 Document Structure

Every HTML5 document follows a standard structure.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My First Webpage</title>
</head>
<body>
    <h1>Welcome to HTML5</h1>
    <p>This is my first webpage.</p>
</body>
</html>
```

### Explanation

- `<!DOCTYPE html>` – Declares the document as HTML5.
- `<html>` – Root element of the webpage.
- `lang="en"` – Specifies the document language.
- `<head>` – Contains metadata and page information.
- `<meta charset="UTF-8">` – Defines character encoding.
- `<meta name="viewport">` – Supports responsive layouts.
- `<title>` – Defines the browser tab title.
- `<body>` – Contains the visible webpage content.

### Important Concepts

**DOCTYPE:** Helps the browser render the document in standards mode.

**Head:** Contains information about the webpage.

**Body:** Contains the content displayed to users.

**Viewport:** Helps webpages adapt to different screen sizes.
## 3. HTML5 Semantic Elements

### Definition

Semantic HTML elements clearly describe the meaning and purpose of their content to browsers and developers.

### Important Semantic Elements

| Element | Purpose |
|---|---|
| `<header>` | Defines introductory or header content |
| `<nav>` | Defines navigation links |
| `<main>` | Defines the main content of a webpage |
| `<section>` | Groups related content |
| `<article>` | Defines independent, self-contained content |
| `<aside>` | Defines supplementary content |
| `<footer>` | Defines footer information |

### Practical Application

In the MFG-CP-01 MRP application:

- Header – Application title.
- Nav – Dashboard navigation.
- Main – Main application workspace.
- Section – Material planning content.
- Article – Independent information blocks.
- Aside – Additional information.
- Footer – Copyright information.

### Advantages of Semantic HTML

1. Improves accessibility.
2. Helps search engines understand webpage structure.
3. Makes code easier to read and maintain.
4. Provides meaningful document organization.