

USE library_practice;


ALTER TABLE books
ADD CONSTRAINT fk_books_authors
FOREIGN KEY (author_id)
REFERENCES authors(id)
ON DELETE RESTRICT
ON UPDATE CASCADE;


SHOW CREATE TABLE books;



SELECT * FROM authors;

SELECT * FROM books;


SELECT * FROM books WHERE author_id = 1;

SELECT * FROM authors WHERE id = 1;


CREATE TABLE mentors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    mentor_id INT,

    CONSTRAINT fk_mentor_self
    FOREIGN KEY (mentor_id)
    REFERENCES mentors(id)
    ON DELETE SET NULL
);


INSERT INTO mentors (name, mentor_id)
VALUES ('Senior Mentor', NULL);

INSERT INTO mentors (name, mentor_id)
VALUES ('Junior Mentor', 1);

INSERT INTO mentors (name, mentor_id)
VALUES ('Trainee', 2);


SELECT
    trainee.id,
    trainee.name,
    mentor.name AS mentor_name
FROM mentors trainee
LEFT JOIN mentors mentor
ON trainee.mentor_id = mentor.id;

