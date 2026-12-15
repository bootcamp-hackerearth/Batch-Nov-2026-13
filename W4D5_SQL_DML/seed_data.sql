
USE library_db;

-- Add more books
INSERT INTO books (title, author, isbn, published_year)
VALUES
('Python Programming', 'Alex Martin', 'ISBN1003', 2024),
('SQL for Beginners', 'Robert Green', 'ISBN1004', 2023),
('Flask Development', 'James Wilson', 'ISBN1005', 2025);

-- Add more members
INSERT INTO members (member_name, email, phone)
VALUES
('Amit Kumar', 'amit@example.com', '9876543212'),
('Neha Singh', 'neha@example.com', '9876543213');

-- Add more loans
INSERT INTO loans (book_id, member_id, loan_date, return_date)
VALUES
(3, 3, '2026-12-05', NULL),
(4, 4, '2026-12-06', '2026-12-12'),
(5, 1, '2026-12-07', NULL);

-- Verify inserted data
SELECT * FROM books;
SELECT * FROM members;
SELECT * FROM loans;
