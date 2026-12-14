CREATE DATABASE library_practice;
USE library_practice;
SELECT DATABASE();
CREATE TABLE authors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    country VARCHAR(50)
);
DESCRIBE authors;
CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(150) NOT NULL,
    published_year YEAR,
    isbn VARCHAR(20),
    author_id INT,
    rating DECIMAL(4,2)
);
DESCRIBE books;
INSERT INTO authors (name, country)
VALUES
('J.K. Rowling', 'United Kingdom'),
('R.K. Narayan', 'India');
SELECT * FROM authors;
INSERT INTO books
(title, published_year, isbn, author_id, rating)
VALUES
('Harry Potter', 1997, '9780747532699', 1, 8.75),
('Chamber of Secrets', 1998, '9780747538493', 1, 9.00),
('Malgudi Days', 1943, '9788185986172', 2, 8.50);
SELECT * FROM books;

