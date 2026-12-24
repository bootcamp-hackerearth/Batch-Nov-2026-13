# W6D2 – HTML Forms & Tables

## 1. What are HTML Forms?

HTML forms are used to collect information from users through a web page.

Examples:
- Student registration forms
- Login forms
- Item entry forms
- Inventory data entry forms

The main HTML element is `<form>`.

## 2. Important Form Elements

| Element | Purpose |
|---|---|
| `<form>` | Creates a form |
| `<label>` | Provides a name for an input |
| `<input>` | Accepts user information |
| `<select>` | Provides a dropdown list |
| `<textarea>` | Accepts longer text |
| `<button>` | Creates a clickable button |

## 3. HTML Input Types

Different input types collect different kinds of information.

- `text` – Names and other text.
- `email` – Email addresses.
- `number` – Numeric values.
- `date` – Dates.
- `password` – Passwords.
- `radio` – Select one option.
- `checkbox` – Select multiple options.

## 4. HTML Form Validation

HTML provides built-in validation attributes to check user input.

| Attribute | Purpose |
|---|---|
| `required` | Makes a field compulsory |
| `minlength` | Sets minimum text length |
| `maxlength` | Sets maximum text length |
| `min` | Sets minimum numeric value |
| `max` | Sets maximum numeric value |
| `pattern` | Checks input against a specified pattern |
| `type` | Specifies the expected input type |

Validation helps prevent incomplete or incorrectly formatted information from being submitted.

## 5. What are HTML Tables?

HTML tables display information in rows and columns.

They are useful when information needs to be presented in an organized format.

Important table elements:

| Element | Purpose |
|---|---|
| `<table>` | Creates a table |
| `<tr>` | Creates a row |
| `<th>` | Creates a heading cell |
| `<td>` | Creates a data cell |
| `<thead>` | Groups header rows |
| `<tbody>` | Groups table body rows |
| `<tfoot>` | Groups footer rows |
| `colspan` | Combines multiple columns |
| `rowspan` | Combines multiple rows |

## 6. Example: Student Results Table

A student results table can display student names, subject marks and total marks.

The table can use:
- `<thead>` for column headings.
- `<tbody>` for student records.
- `<tfoot>` for summary information.

Grouped headings can be created using `colspan`.

## 7. Application in MFG-CP-01 (MRP)

HTML forms and tables are useful in our Material Requirements Planning application.

**Forms can be used for:**
- Entering item information.
- Adding inventory quantities.
- Entering production schedule details.
- Submitting MRP run requests.

**Tables can be used for:**
- Displaying item records.
- Showing BOM components.
- Viewing MPS records.
- Displaying inventory information.
- Showing MRP results.

## 8. Practical Example

An inventory entry form may collect:

- Item name
- Item code
- Available quantity
- Reorder level

After submission, the inventory information can be displayed in an HTML table.

## 9. Key Learnings

1. HTML forms collect information from users.
2. Input types specify what kind of information is expected.
3. Validation attributes help check user input.
4. HTML tables organize information into rows and columns.
5. Forms and tables help build user-friendly MRP screens.