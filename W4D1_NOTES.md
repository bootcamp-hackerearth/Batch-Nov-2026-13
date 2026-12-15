# Flask Basics and HTTP Fundamentals

## 1. What is Flask?

Flask is a Python framework that helps developers build websites and web-based applications. It can also be used to create REST APIs that allow different applications to exchange information.

### Main Features of Flask

- Easy to install and understand.
- Requires less initial setup.
- Helps connect URLs with Python functions.
- Supports GET, POST, PUT, PATCH and DELETE requests.
- Can be extended using additional Python libraries.
- Useful for developing small and medium-sized applications.

## 2. Structure of a Flask Application

A Flask application is generally built using the Flask class.

The main parts of an application are:

1. **Initialization:** Creates the Flask application.
2. **Routing:** Defines the URLs that users can access.
3. **Request Processing:** Reads and handles information sent by clients.
4. **Response:** Sends the required result back to the client.

## 3. Understanding HTTP

HTTP stands for Hypertext Transfer Protocol. It is a communication protocol that allows a client and a server to exchange information.

For example, when someone opens a website:

1. The browser sends a request to the server.
2. The server receives and processes the request.
3. The server prepares the required information.
4. The browser receives the response and displays the result.

## 4. Different HTTP Methods

HTTP methods describe what action a client wants the server to perform.

| Method | Description |
|---|---|
| GET | Used to read information from the server. |
| POST | Used to add a new record. |
| PUT | Used to replace or update an existing record. |
| PATCH | Used to modify selected fields of a record. |
| DELETE | Used to remove an existing record. |

## 5. Working with JSON

JSON stands for JavaScript Object Notation. It is a simple format used to transfer structured information between applications.

Example:

```json
{
    "student_name": "Rahul",
    "course": "Python",
    "marks": 85
}
```

In Flask, JSON data can be received using `request.get_json()` and returned using `jsonify()`.

## 6. Important HTTP Status Codes

A server sends a status code along with its response to indicate whether a request was successful or encountered a problem.

| Code | Meaning |
|---|---|
| 200 | The request was successful. |
| 201 | A new resource was created. |
| 400 | The client sent incorrect or incomplete information. |
| 404 | The requested URL or resource was not found. |
| 405 | The requested HTTP method is not supported for that URL. |
| 500 | An unexpected problem occurred on the server. |

## 7. What is a REST API?

REST stands for Representational State Transfer. A REST API allows two different applications to exchange data through HTTP.

For example, a student management application can use an API to:

- GET – Display student details.
- POST – Register a new student.
- PUT – Replace student information.
- PATCH – Change only the student's email address.
- DELETE – Remove a student record.

## 8. Conclusion

Flask makes it easier to develop Python-based web applications and APIs. Before building a complete API, developers should understand URL routing, HTTP methods, JSON handling, request processing and response status codes.
