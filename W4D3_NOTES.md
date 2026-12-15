# W4D3 – CRUD APIs, Validation & CORS

## 1. What is CRUD?

CRUD represents four basic operations performed on data in an application.

- **Create:** Add new data.
- **Read:** Display or retrieve existing data.
- **Update:** Modify existing data.
- **Delete:** Remove existing data.

### Example from MFG-CP-01

In our Manufacturing Resource Planning application:

- Create: Add a new inventory item.
- Read: View the available inventory.
- Update: Change the on-hand quantity.
- Delete: Remove an item that is no longer required, subject to project rules.

## 2. What is an API?

API stands for Application Programming Interface.

It allows two applications to communicate with each other.

For example, a frontend application can send a request to a Flask backend. The backend processes the request and returns a response, usually in JSON format.

## 3. HTTP methods used in CRUD

| HTTP method | CRUD operation | Purpose |
|---|---|---|
| POST | Create | Add new data |
| GET | Read | Retrieve data |
| PUT | Update | Modify existing data |
| DELETE | Delete | Remove data |

Example endpoints:

- `GET /api/students` – Get all students.
- `GET /api/students/1` – Get one student.
- `POST /api/students` – Add a student.
- `PUT /api/students/1` – Update a student.
- `DELETE /api/students/1` – Delete a student.

## 4. What is validation?

Validation means checking user input before saving or processing it.

For example, when adding a student:

- Name should not be empty.
- Email should have a valid basic format.
- Age should be a positive number.

In MFG-CP-01, validation helps prevent incorrect item quantities, missing item IDs, invalid dates and other incorrect manufacturing data.

## 5. What is JSON?

JSON stands for JavaScript Object Notation.

It is a common format used to exchange data between frontend and backend applications.

Example:

```json
{
  "name": "Rahul",
  "email": "rahul@example.com",
  "age": 22
}
```

Flask provides `request.get_json()` to read JSON request data and `jsonify()` to return JSON responses.

## 6. What is error handling?

Error handling means returning meaningful messages when something goes wrong.

Common HTTP status codes:

| Status code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created |
| 400 | Invalid request |
| 404 | Resource not found |
| 500 | Internal server error |

Example error response:

```json
{
  "error": "Student not found"
}
```

## 7. What is CORS?

CORS stands for Cross-Origin Resource Sharing.

It is a browser security mechanism that controls whether a frontend running on one origin can access a backend running on another origin.

For example:

- Frontend: `http://localhost:5001`
- Backend: `http://localhost:5000`

Because these are different origins, the backend needs to allow the frontend origin through CORS.

In Flask, we can use the `Flask-CORS` package.

## 8. Important files and features

| File or feature | Purpose |
|---|---|
| `app/__init__.py` | Creates the Flask application |
| `app/routes/students.py` | Contains student API endpoints |
| `run.py` | Starts the Flask server |
| `request.get_json()` | Reads incoming JSON |
| `jsonify()` | Returns JSON responses |
| `Flask-CORS` | Enables permitted cross-origin requests |
| HTTP status codes | Communicate request results |

## 9. How W4D3 applies to MFG-CP-01

Our MFG-CP-01 application manages manufacturing information such as items, inventory, MPS plans and material requirements.

CRUD APIs will allow users to create, view, update and delete permitted records.

Validation will help ensure that the information entered by users follows the project's rules.

Error handling will make the API easier to understand and debug.

CORS will allow an authorized frontend application to communicate with our Flask backend.

## 10. What I learned today

1. CRUD operations are used to manage application data.
2. Flask APIs use HTTP methods such as GET, POST, PUT and DELETE.
3. Validation checks whether incoming data is correct.
4. JSON error handling gives clear feedback when a request fails.
5. CORS controls which browser-based frontend origins can access an API.

**Conclusion:** CRUD APIs, validation and CORS help us build reliable and secure backend applications. These concepts will be used in MFG-CP-01 to manage manufacturing and planning data.
