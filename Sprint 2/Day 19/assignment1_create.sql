
CREATE DATABASE IF NOT EXISTS library_practice;

USE library_practice;


DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS authors;


CREATE TABLE authors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country VARCHAR(60) NOT NULL
);


CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    published_year SMALLINT,
    isbn VARCHAR(17),
    author_id INT NOT NULL,
    rating DECIMAL(4,2)
);

DESCRIBE authors;

DESCRIBE books;


INSERT INTO authors (name, country)
VALUES
('R.K. Narayan', 'India'),
('J.K. Rowling', 'United Kingdom');




INSERT INTO books
(title, published_year, isbn, author_id, rating)
VALUES
('Malgudi Days', 1943, '9788185986173', 1, 8.75),
('The Guide', 1958, '9780143039648', 1, 9.00),
('Harry Potter', 1997, '9780747532699', 2, 9.25);




SELECT * FROM authors;



SELECT * FROM books;




SELECT
    books.id,
    books.title,
    books.published_year,
    books.isbn,
    books.author_id,
    authors.name AS author_name,
    books.rating
FROM books
JOIN authors
ON books.author_id = authors.id;

SELECT * FROM books;

SELECT * FROM authors;