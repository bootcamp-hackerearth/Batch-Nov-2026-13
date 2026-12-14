USE library_practice;


ALTER TABLE authors
ADD COLUMN IF NOT EXISTS mentor_id INT NULL;


ALTER TABLE authors
ADD CONSTRAINT fk_author_mentor
FOREIGN KEY (mentor_id)
REFERENCES authors(id)
ON DELETE SET NULL;

SELECT * FROM authors;

UPDATE authors
SET mentor_id = (
    SELECT id FROM (
        SELECT id FROM authors
        ORDER BY id
        LIMIT 1 OFFSET 1
    ) AS mentor
)
WHERE id = (
    SELECT id FROM (
        SELECT id FROM authors
        ORDER BY id
        LIMIT 1
    ) AS author
);

UPDATE authors
SET mentor_id = (
    SELECT id FROM (
        SELECT id FROM authors
        ORDER BY id
        LIMIT 1 OFFSET 2
    ) AS mentor
)
WHERE id = (
    SELECT id FROM (
        SELECT id FROM authors
        ORDER BY id
        LIMIT 1 OFFSET 1
    ) AS author
);


SELECT
    author.name AS author_name,
    mentor.name AS mentor_name
FROM authors AS author
LEFT JOIN authors AS mentor
    ON author.mentor_id = mentor.id;

SELECT
    author.name AS author_name,
    mentor.name AS mentor_name
FROM authors AS author
LEFT JOIN authors AS mentor
    ON author.mentor_id = mentor.id;


SELECT
    author.name AS author_name,
    mentor.name AS mentor_name,
    senior_mentor.name AS mentors_mentor
FROM authors AS author
LEFT JOIN authors AS mentor
    ON author.mentor_id = mentor.id
LEFT JOIN authors AS senior_mentor
    ON mentor.mentor_id = senior_mentor.id;

