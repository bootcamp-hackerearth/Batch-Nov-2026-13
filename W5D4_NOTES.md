# W5D4 – SQLAlchemy ORM Models & CRUD in Flask

## 1. What is SQLAlchemy?

SQLAlchemy is a Python library used to communicate with relational databases such as MySQL. It allows us to perform database operations using Python code.

## 2. What is ORM?

ORM stands for Object Relational Mapper. It maps Python classes to database tables and Python objects to table records.

## 3. What is a Model?

A model is a Python class that represents a database table. Its attributes represent table columns.

Example:
- `Book` represents the books table.
- `Author` represents the authors table.
- `Member` represents the members table.

## 4. What is Flask-SQLAlchemy?

Flask-SQLAlchemy integrates SQLAlchemy with Flask. It helps configure the database, define models, manage sessions, and perform CRUD operations.

## 5. What is PyMySQL?

PyMySQL is a Python driver that allows Python applications to connect to a MySQL database.

## 6. What is a Relationship?

A relationship connects two database models.

Example: One author can write multiple books. This is a one-to-many relationship.

## 7. What is CRUD?

- Create: Insert a new record.
- Read: Retrieve existing records.
- Update: Modify an existing record.
- Delete: Remove a record.

## 8. Important SQLAlchemy methods

- `db.session.add()`: Add an object to the session.
- `db.session.add_all()`: Add multiple objects.
- `db.session.commit()`: Save changes.
- `db.session.rollback()`: Undo uncommitted changes.
- `Model.query.all()`: Retrieve all records.
- `Model.query.get(id)`: Retrieve a record by primary key.
- `db.session.delete()`: Delete an object.
- `db.create_all()`: Create tables from model definitions.

## 9. Application in MFG-CP-01

SQLAlchemy helps represent manufacturing entities such as Item, BOM, MPS, and Inventory.

It can be used to create, retrieve, update, and delete manufacturing records through Flask API endpoints.

Note: The current project contains SQLAlchemy Core table definitions. Any migration to ORM models must follow the approved project design.

## 10. Five points to explain to the trainer

1. SQLAlchemy connects Python applications with relational databases.
2. ORM allows us to work with database tables using Python classes.
3. Flask-SQLAlchemy integrates database operations with Flask.
4. Relationships connect related models using foreign keys.
5. CRUD APIs allow users to create, read, update, and delete database records.
