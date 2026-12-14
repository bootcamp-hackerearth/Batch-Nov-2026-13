-- Assignment 2: SQL Constraints

USE library_practice;

-- Drop existing books table
DROP TABLE books;

-- Recreate books table with constraints
CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    isbn VARCHAR(20) UNIQUE NOT NULL,
    published_year INT NOT NULL CHECK (published_year BETWEEN 1450 AND 2100),
    status VARCHAR(20) DEFAULT 'unrated'
);

-- Test 1: UNIQUE constraint
-- First ISBN001 insert: SUCCESS
-- Second ISBN001 insert:
-- ERROR 1062 (23000): Duplicate entry 'ISBN001' for key 'books.isbn'

-- Test 2: NOT NULL constraint
-- Missing ISBN:
-- ERROR 1364 (HY000): Field 'isbn' doesn't have a default value

-- Test 3: CHECK constraint
-- Published year 2200:
-- ERROR 3819 (HY000): Check constraint 'books_chk_1' is violated.

-- Test 4: DEFAULT constraint
-- Inserted a valid book without specifying status.
-- Result: status automatically became 'unrated'.

-- Verify records
-- SELECT * FROM books;

-- Reflection:
-- UNIQUE prevents duplicate values.
-- NOT NULL ensures mandatory values are provided.
-- CHECK restricts values based on a condition.
-- DEFAULT automatically supplies a value when omitted.