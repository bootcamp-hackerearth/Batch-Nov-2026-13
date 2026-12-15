
-- ASSIGNMENT 3: SELF JOIN

-- TASK 1: Add mentor_id column
ALTER TABLE authors
ADD COLUMN mentor_id INT NULL;

-- Add foreign key
ALTER TABLE authors
ADD CONSTRAINT fk_author_mentor
FOREIGN KEY (mentor_id)
REFERENCES authors(author_id)
ON DELETE SET NULL;


-- TASK 2: Assign mentor relationships
-- Kalki is mentor for George Orwell
-- George Orwell is mentor for R.K. Narayan

UPDATE authors
SET mentor_id = (
    SELECT author_id FROM (
        SELECT author_id FROM authors
        WHERE author_name = 'Kalki Krishnamurthy'
    ) AS temp
)
WHERE author_name = 'George Orwell';

UPDATE authors
SET mentor_id = (
    SELECT author_id FROM (
        SELECT author_id FROM authors
        WHERE author_name = 'George Orwell'
    ) AS temp
)
WHERE author_name = 'R.K. Narayan';


-- TASK 3: SELF JOIN
-- First attempt without aliases:
-- SELECT author_name, author_name FROM authors
-- INNER JOIN authors ON authors.mentor_id = authors.author_id;
-- Expected error: Column 'author_name' in field list is ambiguous.
-- Both tables have the same column name.


-- Correct query using aliases
SELECT
    mentee.author_name AS author_name,
    mentor.author_name AS mentor_name
FROM authors AS mentee
LEFT JOIN authors AS mentor
    ON mentee.mentor_id = mentor.author_id;


-- TASK 4: STRETCH - Two mentor levels
SELECT
    author.author_name AS author_name,
    mentor.author_name AS mentor_name,
    senior_mentor.author_name AS senior_mentor_name
FROM authors AS author
LEFT JOIN authors AS mentor
    ON author.mentor_id = mentor.author_id
LEFT JOIN authors AS senior_mentor
    ON mentor.mentor_id = senior_mentor.author_id;


-- REFLECTION:
-- SELF JOIN joins a table with itself.
-- Aliases identify the two roles of the same table.
-- LEFT JOIN is used because mentor_id can be NULL.
-- It preserves authors who do not have mentors.
