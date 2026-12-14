-- Assignment 1: Create Library Database

CREATE DATABASE library_practice;

USE library_practice;

-- Authors table
-- VARCHAR is used because author names and countries have limited length.

CREATE TABLE authors (
    author_id INT AUTO_INCREMENT PRIMARY KEY,
    author_name VARCHAR(100) NOT NULL,
    country VARCHAR(50)
);

-- Books table
-- VARCHAR is used for short titles.
-- TEXT is used for longer book descriptions.

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    published_year INT,
    author_id INT
);

-- Authors table structure
-- DESCRIBE authors;
-- author_id: INT, PRIMARY KEY, AUTO_INCREMENT
-- author_name: VARCHAR(100), NOT NULL
-- country: VARCHAR(50)

-- Books table structure
-- DESCRIBE books;
-- book_id: INT, PRIMARY KEY, AUTO_INCREMENT
-- title: VARCHAR(150), NOT NULL
-- description: TEXT
-- published_year: INT
-- author_id: INT

-- Insert authors
INSERT INTO authors (author_name, country)
VALUES
('Kalki Krishnamurthy', 'India'),
('J.K. Rowling', 'United Kingdom');

-- Insert books
INSERT INTO books (title, description, published_year, author_id)
VALUES
('Ponniyin Selvan', 'Historical Tamil novel', 1950, 1),
('Sivagamiyin Sabatham', 'Historical fiction novel', 1944, 1),
('Harry Potter', 'Fantasy novel about a young wizard', 1997, 2);

-- Verify records
SELECT * FROM authors;
SELECT * FROM books;

-- Reflection:
-- VARCHAR is suitable for short, limited-length text.
-- TEXT is suitable for longer descriptions.
-- Primary keys uniquely identify each author and book.