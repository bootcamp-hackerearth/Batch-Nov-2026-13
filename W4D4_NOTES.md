# W4D4 – SQL DDL: Databases, Tables & Constraints

## 1. Introduction to SQL

SQL stands for Structured Query Language. It is used to communicate with relational databases.

It helps us create, manage and retrieve information stored in databases.

## 2. What is DDL?

DDL stands for Data Definition Language.

It is used to create and modify the structure of a database.

### Important DDL commands

| Command | Meaning |
|---|---|
| CREATE | Creates a database or table |
| ALTER | Changes an existing table |
| DROP | Deletes a database or table |
| TRUNCATE | Removes all rows from a table |

## 3. What is a database?

A database is an organized collection of information.

Example: MFG-CP-01 uses a database to store manufacturing information such as items, inventory and material requirements.

## 4. What is a table?

A table stores information in rows and columns.

Example: An inventory table stores item IDs and their available quantities.

## 5. What are constraints?

Constraints are rules applied to database columns to maintain correct data.

- PRIMARY KEY: Uniquely identifies each record.
- FOREIGN KEY: Connects two tables.
- NOT NULL: Does not allow empty values.
- UNIQUE: Prevents duplicate values.
- CHECK: Allows only values satisfying a condition.
- DEFAULT: Assigns a default value.

## 6. Primary Key and Foreign Key

A primary key uniquely identifies each row.

A foreign key refers to a key in another table.

Example:

The item table has item_id as its primary key. The inventory table uses item_id as a foreign key to connect inventory records with items.

## 7. SQL Data Types

| Data type | Purpose |
|---|---|
| INT | Whole numbers |
| VARCHAR | Text |
| DECIMAL | Exact decimal values |
| DATE | Date values |
| DATETIME | Date and time |
| BOOLEAN | True or false values |

## 8. What is AUTO_INCREMENT?

AUTO_INCREMENT automatically generates a new numeric ID when a record is inserted.

## 9. What is schema.sql?

A schema.sql file contains SQL commands used to create databases, tables, keys and constraints.

It makes database creation easier and repeatable.

## 10. Application in MFG-CP-01

In MFG-CP-01, SQL DDL is used to create and maintain tables such as:

- item
- bom_line
- inventory
- mps_line
- mrp_run
- requirement

Foreign keys maintain relationships between these tables.

CHECK and NOT NULL constraints help prevent invalid manufacturing data.

## 11. What I learned today

1. DDL defines database structures.
2. CREATE, ALTER, DROP and TRUNCATE are important DDL commands.
3. Tables store information in rows and columns.
4. Constraints maintain data accuracy.
5. Primary and foreign keys maintain relationships between tables.

**Conclusion:** SQL DDL helps us create a structured database and maintain data consistency in the MFG-CP-01 application.
