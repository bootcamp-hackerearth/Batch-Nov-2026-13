# Day 27 – HTML Forms & Tables

## 1. Introduction

HTML Forms and Tables are important HTML elements used to collect user information and display data in an organized format.

- Forms are used to collect information from users.
- Tables are used to display data in rows and columns.

## 2. HTML Forms

An HTML form allows users to enter and submit information.

Example:
- Student registration form.
- Login form.
- Employee details form.
- Manufacturing item entry form.

### Important Form Tags

| Tag | Purpose |
|---|---|
| `<form>` | Creates a form |
| `<label>` | Provides a name for an input |
| `<input>` | Accepts user data |
| `<textarea>` | Accepts long text |
| `<select>` | Creates a dropdown |
| `<option>` | Defines dropdown options |
| `<button>` | Creates a button |

## 3. HTML Input Types

Common input types:

- text – Enter normal text.
- email – Enter an email address.
- password – Enter a password.
- number – Enter numeric values.
- date – Select a date.
- tel – Enter a phone number.
- radio – Select one option.
- checkbox – Select multiple options.
- submit – Submit the form.

## 4. HTML5 Form Validation

HTML5 provides validation attributes to check user input.

| Attribute | Purpose |
|---|---|
| required | Makes a field compulsory |
| minlength | Sets minimum text length |
| maxlength | Sets maximum text length |
| min | Sets minimum numeric value |
| max | Sets maximum numeric value |
| pattern | Validates input using a pattern |
| placeholder | Displays a hint |

Example:

`<input type="text" required minlength="3">`

This field must contain at least three characters.

## 5. HTML Tables

HTML tables display information in rows and columns.

Example:
- Student marks.
- Employee records.
- Inventory details.
- Production reports.

### Important Table Tags

| Tag | Purpose |
|---|---|
| `<table>` | Creates a table |
| `<tr>` | Creates a row |
| `<th>` | Creates a heading cell |
| `<td>` | Creates a data cell |
| `<thead>` | Groups table headings |
| `<tbody>` | Groups table body |
| `<tfoot>` | Groups footer information |
| `<caption>` | Adds a table title |

### Table Attributes

- colspan – Combines multiple columns.
- rowspan – Combines multiple rows.
- scope – Identifies the heading's row or column scope.

## 6. Application in MFG-CP-01 (MRP Project)

In our Material Requirements Planning project:

- Forms can be used to enter item details.
- Forms can collect inventory information.
- Forms can accept production schedule details.
- Tables can display item information.
- Tables can display BOM details.
- Tables can display inventory and MRP results.

Example:

An inventory form can collect:
- Item ID
- Item name
- Quantity
- Warehouse
- Stock date

The submitted information can be stored in the MySQL database through our Flask API.

## 7. What I Learned

I learned how HTML forms collect information, how input types work, how HTML5 validation checks user input, and how tables organize information.

I also understood how forms and tables can be used in our MRP project to manage items, inventory, BOM and production information.