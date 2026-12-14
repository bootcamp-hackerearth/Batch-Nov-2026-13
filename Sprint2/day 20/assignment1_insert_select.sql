USE library_practice;

-- Assignment 1: INSERT and SELECT

-- 1. Insert 3 authors individually

INSERT INTO authors (author_name, country)
VALUES ('George Orwell', 'United Kingdom');

INSERT INTO authors (author_name, country)
VALUES ('R.K. Narayan', 'India');

INSERT INTO authors (author_name, country)
VALUES ('Alex Michaelides', 'Cyprus');


-- 2. Insert 5 books using a single multi-row INSERT

INSERT INTO books (title, isbn, published_year, status, author_id, publisher)
VALUES
(
    '1984', 'ISBN-DAY20-001', 1949, 'available',
    (SELECT author_id FROM authors WHERE author_name = 'George Orwell'),
    'Secker & Warburg'
),
(
    'Animal Farm', 'ISBN-DAY20-002', 1945, 'available',
    (SELECT author_id FROM authors WHERE author_name = 'George Orwell'),
    'Secker & Warburg'
),
(
    'Malgudi Days', 'ISBN-DAY20-003', 1943, 'available',
    (SELECT author_id FROM authors WHERE author_name = 'R.K. Narayan'),
    'Indian Thought Publications'
),
(
    'The Guide', 'ISBN-DAY20-004', 1958, 'available',
    (SELECT author_id FROM authors WHERE author_name = 'R.K. Narayan'),
    'Viking Press'
),
(
    'The Silent Patient', 'ISBN-DAY20-005', 2022, 'available',
    (SELECT author_id FROM authors WHERE author_name = 'Alex Michaelides'),
    'Celadon Books'
);


-- 3. SELECT with explicit columns

SELECT book_id, title, published_year
FROM books;


-- 4. SELECT with computed and aliased column

SELECT title, published_year,
       (2026 - published_year) AS book_age
FROM books;


-- 5. SELECT DISTINCT

SELECT DISTINCT status
FROM books;


-- 6. Create shortlist table

CREATE TABLE books_shortlist LIKE books;


-- 7. INSERT INTO SELECT

INSERT INTO books_shortlist
SELECT *
FROM books
WHERE published_year > 2020;


-- Verify shortlist

SELECT * FROM books_shortlist;


-- Reflection:
-- Multi-row INSERT reduces the number of SQL statements
-- and makes inserting multiple records faster and easier.