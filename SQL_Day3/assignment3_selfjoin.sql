-- ASSIGNMENT 3: SELF-JOIN
-- File: assignment3_selfjoin.sql
-- Schema: library_practice

USE library_practice;

-- 1. Add the self-referencing mentor_id column and foreign key.
-- Run this ALTER TABLE only once. If mentor_id already exists, do not run it again.
ALTER TABLE authors
ADD COLUMN mentor_id INT NULL,
ADD CONSTRAINT fk_authors_mentor
    FOREIGN KEY (mentor_id)
    REFERENCES authors(id)
    ON DELETE SET NULL;


-- 2. Assign mentor relationships.
-- Example relationship chain:
-- Author with id 3 -> mentor id 2 -> mentor id 1.
-- Change these IDs if your authors table uses different IDs.
UPDATE authors
SET mentor_id = 1
WHERE id = 2;

UPDATE authors
SET mentor_id = 2
WHERE id = 3;


-- Display author and mentor names.
-- LEFT JOIN keeps authors who do not have a mentor (mentor_id is NULL).
SELECT
    author.id AS author_id,
    author.name AS author_name,
    mentor.name AS mentor_name
FROM authors AS author
LEFT JOIN authors AS mentor
    ON author.mentor_id = mentor.id
ORDER BY author.id;


-- 3. Demonstrate the ambiguity error before qualifying the column.
-- Run this query separately to see the MySQL error:
SELECT name
FROM authors AS author
INNER JOIN authors AS mentor
    ON author.mentor_id = mentor.id;

-- Expected MySQL error:
-- Error Code: 1052. Column 'name' in field list is ambiguous
-- Explanation: Both joined references to authors contain a column named name.
-- MySQL cannot know whether name means author.name or mentor.name.
-- The working query above resolves this by using author.name and mentor.name.


-- STRETCH: Two self-joins, showing author -> mentor -> mentor's mentor.
-- The LEFT JOINs preserve authors even if either mentor level is missing.
SELECT
    author.name AS author_name,
    mentor.name AS mentor_name,
    senior_mentor.name AS mentors_mentor_name
FROM authors AS author
LEFT JOIN authors AS mentor
    ON author.mentor_id = mentor.id
LEFT JOIN authors AS senior_mentor
    ON mentor.mentor_id = senior_mentor.id
ORDER BY author.id;


-- REFLECTION:
-- mentor_id is allowed to be NULL, meaning an author may have no mentor.
-- INNER JOIN would remove authors whose mentor_id is NULL because they have
-- no matching mentor row. LEFT JOIN keeps every author and displays NULL
-- in mentor_name when no mentor is assigned.
