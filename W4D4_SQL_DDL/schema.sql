
-- W4D4: Library Management Database

-- Create database
CREATE DATABASE IF NOT EXISTS library_db;

USE library_db;


-- 1. Create books table
CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    author VARCHAR(100) NOT NULL,
    isbn VARCHAR(20) NOT NULL UNIQUE,
    published_year INT,

    CONSTRAINT chk_published_year
    CHECK (
        published_year IS NULL
        OR published_year BETWEEN 1000 AND 2100
    )
);


-- 2. Create members table
CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    member_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    phone VARCHAR(15) UNIQUE
);


-- 3. Create loans table
CREATE TABLE loans (
    loan_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    member_id INT NOT NULL,
    loan_date DATE NOT NULL,
    return_date DATE,

    CONSTRAINT fk_loan_book
    FOREIGN KEY (book_id)
    REFERENCES books(book_id),

    CONSTRAINT fk_loan_member
    FOREIGN KEY (member_id)
    REFERENCES members(member_id),

    CONSTRAINT chk_loan_dates
    CHECK (
        return_date IS NULL
        OR return_date >= loan_date
    )
);


-- Insert books
INSERT INTO books
(title, author, isbn, published_year)
VALUES
('Python Basics', 'John Smith', 'ISBN1001', 2022),
('Database Fundamentals', 'David Lee', 'ISBN1002', 2023);


-- Insert members
INSERT INTO members
(member_name, email, phone)
VALUES
('Rahul Kumar', 'rahul@example.com', '9876543210'),
('Priya Sharma', 'priya@example.com', '9876543211');


-- Insert loans
INSERT INTO loans
(book_id, member_id, loan_date, return_date)
VALUES
(1, 1, '2026-12-01', '2026-12-10'),
(2, 2, '2026-12-02', NULL);


-- Display table records
SELECT * FROM books;

SELECT * FROM members;

SELECT * FROM loans;
