-- Development and test databases are separate.
CREATE DATABASE IF NOT EXISTS trainee_api CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE IF NOT EXISTS trainee_api_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- Run create_all() from Python to create the tables from the ORM models.
