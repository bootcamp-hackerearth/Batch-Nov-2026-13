# Assignment 3 – RESTful URL Design

## 1. Library REST API Design

Base URL: `/api/v1`

| Method | URL | Purpose | Status Code |
|---|---|---|---|
| GET | `/api/v1/books` | Get all books | 200 OK |
| GET | `/api/v1/books/4` | Get one book | 200 OK |
| POST | `/api/v1/books` | Create a new book | 201 Created |
| PUT | `/api/v1/books/4` | Replace all details of a book | 200 OK |
| DELETE | `/api/v1/books/4` | Delete a book | 204 No Content |
| GET | `/api/v1/members` | Get all members | 200 OK |
| GET | `/api/v1/members/2` | Get one member | 200 OK |
| POST | `/api/v1/members` | Create a new member | 201 Created |
| PUT | `/api/v1/members/2` | Replace all details of a member | 200 OK |
| DELETE | `/api/v1/members/2` | Delete a member | 204 No Content |
| GET | `/api/v1/members/2/loans` | Get a member's active loans | 200 OK |

### Why PUT?

I chose PUT for updating books and members because it replaces the complete resource. PUT is idempotent, so sending the same update multiple times produces the same final resource state.

## 2. Rewriting Bad URL Schemes

**Bad URL:** `GET /getBooks`

**Better URL:** `GET /api/v1/books`

Reason: URLs should use nouns instead of verbs. GET already describes the action.

**Bad URL:** `POST /addNewBook`

**Better URL:** `POST /api/v1/books`

Reason: POST creates a new book in the books collection.

**Bad URL:** `POST /removeBook?id=4`

**Better URL:** `DELETE /api/v1/books/4`

Reason: DELETE is the correct HTTP method for removing a resource, and the book ID identifies it.

**Bad URL:** `GET /book/4/getLoans`

**Better URL:** `GET /api/v1/books/4/loans`

Reason: The URL uses resource names and represents the relationship between a book and its loans.

## 3. Pagination and Filtering

Pagination example:

`GET /api/v1/books?page=1&per_page=10`

Filtering example:

`GET /api/v1/loans?status=overdue`

These are non-breaking changes because they add optional query parameters. Existing clients can continue using the original URLs without these parameters.

## 4. Reflection

A top-level `/api/v1/loans/10` route is also useful because a loan is an independent resource. A client can use `/api/v1/members/2/loans` to get a particular member's loans, and `/api/v1/loans/10` to access one specific loan directly.