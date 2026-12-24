# W6D1 – HTML5 Document Structure & Semantic Elements

## 1. What is HTML5?

HTML5 is used to create the structure of a web page. It helps us add headings, paragraphs, images, links, forms and other content.

In simple words, HTML creates the basic structure of a website.

## 2. Basic HTML5 Document Structure

Every HTML5 page follows a standard structure.

- `<!DOCTYPE html>` – Tells the browser that the document uses HTML5.
- `<html>` – The root element of the page.
- `<head>` – Contains page information and settings.
- `<title>` – Sets the browser tab title.
- `<meta charset="UTF-8">` – Supports different characters.
- `<meta name="viewport">` – Helps the page fit different screen sizes.
- `<body>` – Contains the content visible on the page.

## 3. What are Semantic Elements?

Semantic elements are HTML elements that clearly describe the purpose of their content.

Important semantic elements:

| Element | Purpose |
|---|---|
| `<header>` | Defines the top section of a page. |
| `<nav>` | Contains navigation links. |
| `<main>` | Contains the main content. |
| `<section>` | Groups related content. |
| `<article>` | Contains independent content. |
| `<aside>` | Contains additional information. |
| `<footer>` | Defines the bottom section. |

## 4. Semantic and Non-Semantic Elements

**Semantic elements:** Clearly describe their purpose.

Examples: `<header>`, `<nav>`, `<main>`, `<section>`.

**Non-semantic elements:** Do not describe the purpose of their content.

Examples:
- `<div>` – Used as a general container.
- `<span>` – Used to group inline content.

## 5. Why do we use Semantic HTML?

- Makes the code easier to understand.
- Improves accessibility.
- Helps search engines understand page content.
- Makes the page easier to maintain.
- Gives the webpage a clear structure.

## 6. How will we use this in MFG-CP-01?

In our Material Requirements Planning (MRP) application, we need a clear page layout.

We will use:

- `<header>` for the MRP application title.
- `<nav>` for Dashboard, Items, BOM, MPS and Inventory links.
- `<main>` for the main MRP content.
- `<section>` for different dashboard and planning sections.
- `<footer>` for application information.

We will combine HTML5 with Bootstrap 5 and CSS to build the page layout.

## 7. Simple Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MRP Application</title>
</head>
<body>

    <header>
        <h1>Material Requirements Planning</h1>
    </header>

    <nav>
        <a href="#">Dashboard</a>
        <a href="#">Items</a>
        <a href="#">BOM</a>
        <a href="#">Inventory</a>
    </nav>

    <main>
        <section>
            <h2>MRP Dashboard</h2>
            <p>Manage materials and production planning.</p>
        </section>
    </main>

    <footer>
        <p>MFG-CP-01 Application</p>
    </footer>

</body>
</html>
```

## 8. What I Learned Today

1. HTML5 provides the basic structure of a webpage.
2. Every HTML page has a standard document structure.
3. Semantic elements give meaning to different parts of a webpage.
4. Semantic HTML improves readability and accessibility.
5. We will use these elements to build the MRP application layout.

---

**Reference:** Sprint 3 – W6D1 | MC-26, Day 26

**Project:** MFG-CP-01 – Material Requirements Planning (MRP)