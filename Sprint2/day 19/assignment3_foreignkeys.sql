-- Assignment 3: Foreign Keys

USE library_practice;

-- Add author_id column to books table
ALTER TABLE books
ADD COLUMN author_id INT;

-- Assign existing books to an author
UPDATE books
SET author_id = 1;

-- Add foreign key constraint
ALTER TABLE books
ADD CONSTRAINT fk_books_authors
FOREIGN KEY (author_id)
REFERENCES authors(author_id)
ON DELETE RESTRICT;

-- RESTRICT prevents deleting an author
-- when books are associated with that author.

-- Test 1: Invalid Foreign Key
-- Tried inserting author_id = 999.
-- ERROR 1452 (23000): Cannot add or update a child row.
-- Foreign key constraint rejected the invalid author ID.

-- Test 2: ON DELETE RESTRICT
-- Tried deleting author_id = 1 (Kalki Krishnamurthy).
-- ERROR 1451 (23000): Cannot delete or update a parent row.
-- Deletion was prevented because books reference this author.

-- Reflection:
-- Foreign keys maintain referential integrity.
-- They prevent invalid references between tables.
-- ON DELETE RESTRICT protects parent records
-- when related child records exist.