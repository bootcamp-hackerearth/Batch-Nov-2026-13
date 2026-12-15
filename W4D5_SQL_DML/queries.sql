
USE library_db;

-- Query 1: Display all books
SELECT * FROM books;

-- Query 2: Display all members
SELECT * FROM members;

-- Query 3: Display all loans
SELECT * FROM loans;

-- Query 4: Find books published after 2022
SELECT *
FROM books
WHERE published_year > 2022;

-- Query 5: Sort books by publication year
SELECT *
FROM books
ORDER BY published_year DESC;

-- Query 6: Count the total number of books
SELECT COUNT(*) AS total_books
FROM books;

-- Query 7: Find the number of loans for each member
SELECT member_id, COUNT(*) AS total_loans
FROM loans
GROUP BY member_id;

-- Query 8: Display loan information with book titles
SELECT
    loans.loan_id,
    books.title,
    loans.loan_date,
    loans.return_date
FROM loans
INNER JOIN books
ON loans.book_id = books.book_id;

-- Query 9: Display loan information with member names
SELECT
    loans.loan_id,
    members.member_name,
    loans.loan_date,
    loans.return_date
FROM loans
INNER JOIN members
ON loans.member_id = members.member_id;

-- Query 10: Find books that have not been returned
SELECT
    books.title,
    loans.loan_date
FROM loans
INNER JOIN books
ON loans.book_id = books.book_id
WHERE loans.return_date IS NULL;
