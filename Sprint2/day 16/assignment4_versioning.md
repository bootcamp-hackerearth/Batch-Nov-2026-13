# Assignment 4 – API Versioning

## 1. Breaking and Non-Breaking Changes

| Change | Type | Reason |
|---|---|---|
| Adding optional `publisher` field to book response | Non-breaking | Existing clients can ignore the new optional field. |
| Renaming `title` to `book_title` | Breaking | Existing clients expecting `title` will stop working. |
| Adding GET `/api/v1/books/4/reviews` | Non-breaking | A new endpoint does not affect existing endpoints. |
| Changing `available` from boolean to string enum | Breaking | Existing clients expecting a boolean may fail. |

## 2. Versioning Breaking Changes

### Change 1: Renaming `title` to `book_title`

New v2 URL:

`/api/v2/books`

The v1 API will continue working while clients migrate to v2. We will communicate the change through API documentation and email notifications, and retire v1 after a six-month migration period.

### Change 2: Changing `available` from boolean to string enum

New v2 URL:

`/api/v2/books`

The v1 API will continue returning the original boolean field during the migration period. We will notify clients through release notes and API documentation, and retire v1 after six months.

## 3. Why Start with /api/v1/?

Starting with `/api/v1/` gives the API a clear version from the beginning. Even if we do not plan to release v2 now, future requirements may introduce breaking changes. A new version allows old clients to continue using the existing API while new clients migrate. It also makes API maintenance and documentation easier.

## 4. Deprecation Header

Example response headers:

`Deprecation: true`

`Sunset: Wed, 30 Jun 2027 23:59:59 GMT`

The Deprecation header informs clients that the API version is deprecated. The Sunset header tells clients when the old API will stop working. Clients should check these headers and migrate to the new API version before the sunset date.

## 5. Reflection

Renaming a field is as breaking as deleting it because existing clients may depend on the original field name. If the server changes `title` to `book_title`, client code searching for `title` will no longer find the expected value. This can cause errors even though the information still exists under a different name.