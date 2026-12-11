
USE library_practice;


INSERT INTO authors (id, name, country)
VALUES (1, 'R K Narayan', 'India');

INSERT INTO authors (id, name, country)
VALUES (2, 'J K Rowling', 'United Kingdom');

INSERT INTO authors (id, name, country)
VALUES (3, 'Paulo Coelho', 'Brazil');


INSERT INTO books (id, title, published_year, isbn, author_id)
VALUES
(1, 'Malgudi Days', 1982, 'ISBN001', 1),
(2, 'The Guide', 1958, 'ISBN002', 1),
(3, 'Harry Potter', 1997, 'ISBN003', 2),
(4, 'Fantastic Beasts', 2022, 'ISBN004', 2),
(5, 'The Alchemist', 2023, 'ISBN005', 3);

SELECT id, name, country
FROM authors;

SELECT id, title, published_year, isbn, author_id
FROM books;

SELECT
    title,
    published_year,
    CASE
        WHEN published_year >= 2020 THEN 'Yes'
        ELSE 'No'
    END AS is_recent
FROM books;


SELECT DISTINCT author_id
FROM books;


CREATE TABLE IF NOT EXISTS books_shortlist (
    id INT PRIMARY KEY,
    title VARCHAR(255),
    published_year INT,
    isbn VARCHAR(20),
    author_id INT
);



INSERT INTO books_shortlist
    (id, title, published_year, isbn, author_id)
SELECT
    id, title, published_year, isbn, author_id
FROM books
WHERE published_year > 2020;


SELECT id, title, published_year, isbn, author_id
FROM books_shortlist;
