
# Assignment 3 – Designing a RESTful URL Scheme

## 1. Library Management System REST API

This API manages three resources:
- Books
- Members
- Loans

All URLs use the version prefix /api/v1/.

## 2. Books API

| Method | URL | Purpose | Status code |
|---|---|---|---|
| GET | /api/v1/books | List all books | 200 |
| GET | /api/v1/books/5 | Get book 5 | 200 |
| POST | /api/v1/books | Create a new book | 201 |
| PUT | /api/v1/books/5 | Replace book 5 | 200 |
| DELETE | /api/v1/books/5 | Delete book 5 | 204 |

## 3. Members API

| Method | URL | Purpose | Status code |
|---|---|---|---|
| GET | /api/v1/members | List all members | 200 |
| GET | /api/v1/members/3 | Get member 3 | 200 |
| POST | /api/v1/members | Create a new member | 201 |
| PUT | /api/v1/members/3 | Replace member 3 | 200 |
| DELETE | /api/v1/members/3 | Delete member 3 | 204 |

## 4. Loans API

| Method | URL | Purpose | Status code |
|---|---|---|---|
| GET | /api/v1/members/3/loans | List member 3's active loans | 200 |
| POST | /api/v1/members/3/loans | Create a loan for member 3 | 201 |
| GET | /api/v1/loans/10 | Get loan 10 | 200 |
| PATCH | /api/v1/loans/10 | Update loan 10, such as returning a book | 200 |
| DELETE | /api/v1/loans/10 | Delete loan 10 | 204 |

## 5. PUT Justification

I chose PUT for updating books and members.

PUT replaces the complete resource representation.
The client must send all required fields when updating
a book or member.

PATCH is used for partial updates, such as changing
the return date or status of a loan.

## 6. Correcting Bad URL Schemes

### 1. GET /getBooks

Correct: GET /api/v1/books

Explanation: URLs should use nouns instead of verbs.
The GET method already indicates that we want to retrieve books.

### 2. POST /addNewBook

Correct: POST /api/v1/books

Explanation: POST already indicates resource creation.
The URL should identify the books resource.

### 3. POST /removeBook?id=4

Correct: DELETE /api/v1/books/4

Explanation: DELETE is the appropriate method for removing
a resource, and the book ID belongs in the URL path.

### 4. GET /book/4/getLoans

Correct: GET /api/v1/members/4/loans

Explanation: The URL should use nouns, include the API
version and clearly represent the parent-child relationship.

## 7. Pagination and Filtering

Pagination example:

GET /api/v1/books?page=1&per_page=10

This retrieves the first 10 books.

Filtering example:

GET /api/v1/loans?status=overdue

This retrieves loans whose status is overdue.

Adding optional pagination and filtering parameters
to an existing v1 endpoint is generally non-breaking.
Existing clients can continue using the endpoint without
these parameters.

## 8. Reflection

The nested URL /members/3/loans is useful when we want
to retrieve all loans belonging to member 3.

The top-level URL /loans/10 is useful when we already
know the loan ID and want to access that particular loan
directly, regardless of which member owns it.
