-- Shared database setup for Assignments 1, 2, 3 and 4.
-- Run this file in MySQL Workbench.
-- It does not DROP tables or delete existing data.

CREATE DATABASE IF NOT EXISTS library_practice;
USE library_practice;

CREATE TABLE IF NOT EXISTS authors (
    id INT NOT NULL AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    country VARCHAR(50) NULL,
    email VARCHAR(255) NULL,
    PRIMARY KEY (id),
    CONSTRAINT uq_authors_email UNIQUE (email)
);

CREATE TABLE IF NOT EXISTS books (
    id INT NOT NULL AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    author_id INT NOT NULL,
    PRIMARY KEY (id),
    INDEX ix_books_author_id (author_id),
    CONSTRAINT fk_books_author
        FOREIGN KEY (author_id) REFERENCES authors(id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS reviews (
    id INT NOT NULL AUTO_INCREMENT,
    book_id INT NOT NULL,
    content TEXT NOT NULL,
    PRIMARY KEY (id),
    INDEX ix_reviews_book_id (book_id),
    CONSTRAINT fk_reviews_book
        FOREIGN KEY (book_id) REFERENCES books(id)
        ON DELETE CASCADE
);

-- Verify schema and existing records.
DESCRIBE authors;
DESCRIBE books;
DESCRIBE reviews;

SELECT * FROM authors;
SELECT * FROM books;
SELECT * FROM reviews;
