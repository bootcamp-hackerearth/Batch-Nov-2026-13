# Flask Basics & HTTP Essentials

## 1. Introduction to Flask

Flask is a lightweight Python web framework used to develop web applications and RESTful APIs. It provides essential tools for handling HTTP requests, processing data, and returning responses.

### Key Features
- Lightweight and easy to learn.
- Supports REST API development.
- Provides URL routing.
- Supports extensions for additional functionality.
- Suitable for small and medium-sized applications.

## 2. Flask Application

A Flask application is created using the Flask class.

A basic Flask application contains:
- Application initialization.
- URL routes.
- Request handling.
- Response generation.

## 3. HTTP Protocol

HTTP (Hypertext Transfer Protocol) is an application-layer protocol used for communication between clients and servers.

In a web application:
1. The client sends an HTTP request.
2. The server processes the request.
3. The server sends an HTTP response.
4. The client receives and processes the response.

## 4. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieves existing data from the server. |
| POST | Creates new data on the server. |
| PUT | Updates or replaces existing data. |
| PATCH | Partially updates existing data. |
| DELETE | Removes existing data from the server. |

## 5. JSON Data

JSON (JavaScript Object Notation) is a lightweight data format commonly used for exchanging information between clients and APIs.

Example:

```json
{
  "item_code": "ITEM001",
  "item_name": "Raw Material",
  "quantity": 100
}
```

## 6. HTTP Status Codes

HTTP status codes indicate the result of a client's request.

| Status Code | Description |
|---|---|
| 200 | OK – Request completed successfully. |
| 201 | Created – Resource created successfully. |
| 400 | Bad Request – Invalid request data. |
| 404 | Not Found – Requested resource does not exist. |
| 405 | Method Not Allowed – HTTP method is not supported. |
| 500 | Internal Server Error – Unexpected server-side error. |

## 7. REST API

A REST API allows applications to communicate through HTTP requests and responses.

Common REST API operations include:
- Retrieving resources using GET.
- Creating resources using POST.
- Updating resources using PUT or PATCH.
- Deleting resources using DELETE.

## 8. Summary

Flask provides a simple and flexible approach to developing Python web applications and REST APIs. Understanding HTTP methods, JSON data, request handling, and status codes is essential before implementing API endpoints.