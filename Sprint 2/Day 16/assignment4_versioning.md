
# Assignment 4 – Versioning and Breaking Changes

## 1. Classification of API Changes

### (a) Adding an optional publisher field

Classification: NON-BREAKING

Reason:
Adding an optional publisher field does not affect existing
clients because the existing fields remain unchanged.

### (b) Renaming title to book_title

Classification: BREAKING

Reason:
Existing clients expecting the title field will fail because
the original field name is no longer available.

### (c) Adding a new GET reviews endpoint

Classification: NON-BREAKING

Reason:
Adding a new endpoint does not affect existing endpoints
or existing client applications.

### (d) Changing available from boolean to string enum

Classification: BREAKING

Reason:
Existing clients expecting True or False may not understand
string values such as "available" or "unavailable".

---

## 2. V2 URLs and Deprecation Plan

### Breaking Change 1: Renaming title to book_title

New V2 URLs:

GET /api/v2/books
GET /api/v2/books/1

V2 will return the field book_title instead of title.

Deprecation Plan:

V1 will continue working for 6 months after V2 is released.
Users will be informed through API documentation, email
announcements and response headers about the migration.
After 6 months, V1 will be discontinued.

### Breaking Change 2: Changing available data type

New V2 URLs:

GET /api/v2/books
GET /api/v2/books/1

V2 will return available as a string enum instead of
a boolean value.

Deprecation Plan:

V1 will remain available for existing clients during
the 6-month migration period.
Users will receive advance notifications and documentation
explaining how to migrate to V2.
After the announced deadline, V1 will be discontinued.

Both breaking changes can be introduced together in V2.

---

## 3. Why Flask REST API Should Start with /api/v1/

Starting the Flask REST API with /api/v1/ is a good
practice because it makes future API versioning easier.
If breaking changes are introduced, we can create /api/v2/
without affecting applications using V1. Existing clients
can continue using V1 while new clients use V2.
This improves backward compatibility and makes API
maintenance easier.

---

## 4. Stretch Task – Deprecation Header

Example response headers:

Deprecation: @1793404800
Sunset: Sat, 30 Jun 2027 23:59:59 GMT

The Deprecation header indicates that the API is deprecated.
The Sunset header tells clients when the API is expected
to become unavailable.

A well-behaved client should read these headers, check
the sunset date and migrate to V2 before V1 is discontinued.

---

## 5. Reflection

Renaming a field is a breaking change because existing
clients depend on the original field name. When the API
renames title to book_title, clients searching for title
will no longer find it and may produce errors.

From the client's point of view, the original field has
been deleted. Therefore, a new API version should be
introduced for this change.
