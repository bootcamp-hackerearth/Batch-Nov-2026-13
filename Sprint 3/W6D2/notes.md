# W6D2 – HTML Forms & Tables

## 1. Introduction
HTML Forms are used to collect information from users. HTML Tables are used to display information in rows and columns.

## 2. HTML Form Elements
- form: Creates a form.
- label: Defines a label for an input.
- input: Accepts user information.
- select: Creates a dropdown list.
- option: Defines dropdown choices.
- textarea: Accepts long text.
- button: Creates a clickable button.

## 3. Input Types
- text
- email
- password
- number
- date
- tel
- radio
- checkbox
- submit

## 4. HTML5 Validation Attributes
- required: Makes the field compulsory.
- minlength: Specifies minimum characters.
- maxlength: Specifies maximum characters.
- min: Specifies minimum numeric value.
- max: Specifies maximum numeric value.
- pattern: Validates input using a pattern.

## 5. HTML Table Elements
- table: Creates a table.
- tr: Creates a row.
- th: Creates a heading.
- td: Creates a data cell.
- thead: Groups table headings.
- tbody: Groups table body.
- tfoot: Groups table footer.
- caption: Adds a table title.
- colspan: Combines columns.
- rowspan: Combines rows.

## 6. JavaScript Fetch API
The fetch() function sends HTTP requests from the frontend to the backend.

Example:
fetch('/api/v1/ingest/states', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(data)
});

## 7. Application in MFG-CP-02
HTML Forms collect machine information from operators. HTML5 validation checks the entered information. JavaScript fetch() sends the machine data to the Flask backend API.

## 8. Learning Outcomes
1. Understand HTML Forms.
2. Use different input types.
3. Apply HTML5 validation.
4. Create tables with grouped headers.
5. Understand frontend and backend communication.

## 9. Conclusion
HTML Forms and Tables are important for collecting, validating and displaying data in web applications.
