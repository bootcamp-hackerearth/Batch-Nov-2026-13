# Bicycle Manufacturing MRP System

## 1. Project Overview

The Bicycle Manufacturing Material Requirements Planning (MRP) System is a beginner-friendly command-line application developed using Python.

It helps a small bicycle manufacturing business manage raw materials, bicycle products, inventory, material requirements, and production planning.

The system uses a Bill of Materials (BOM) to calculate the raw materials needed for a production order. It checks the available inventory, identifies shortages, and allows production only when sufficient materials are available.

## 2. Why Did We Choose the Bicycle Manufacturing Example?

We chose bicycle manufacturing because a bicycle is made up of several components, such as:

- Bicycle Frame
- Wheels
- Tyres
- Handlebar
- Seat
- Brake Set
- Chain

This makes it easier to understand how a manufacturing business manages raw materials and plans production.

For example, manufacturing one bicycle requires:
- 1 Bicycle Frame
- 2 Wheels
- 2 Tyres
- 1 Handlebar
- 1 Seat
- 1 Brake Set
- 1 Chain

Using this example, we can demonstrate:

- Managing raw materials.
- Maintaining inventory.
- Creating and using a Bill of Materials (BOM).
- Calculating material requirements for a production order.
- Identifying material shortages.
- Checking whether production can proceed.
- Deducting materials after successful production.

The bicycle example is simple and practical while demonstrating the core ideas of a basic MRP system.

## 3. Features

1. View and manage raw materials.
2. Add new raw materials.
3. View and add bicycle products.
4. View the Bill of Materials.
5. Check available inventory.
6. Update material stock.
7. Calculate material requirements based on production quantity.
8. Identify material shortages.
9. Check material availability before production.
10. Plan production and deduct the required materials when sufficient stock is available.

## 4. Python Concepts Used

### Basic Python

- Variables and data types
- Conditional statements (if, elif, else)
- Loops (for)
- Functions
- Dictionaries
- Exception handling (try and except)

### Object-Oriented Programming (OOP)

- Classes and objects
- Constructors (__init__)
- Encapsulation
- Inheritance
- Method overriding
- Dunder methods (__str__)

### Other Concepts

- Python modules and imports
- Automated testing with pytest
- Test coverage with pytest-cov

## 5. Project Structure

| File or Folder | Description |
|---|---|
| main.py | Main menu and application entry point |
| models.py | Defines Material, RawMaterial, and Product classes |
| materials.py | Stores and manages raw materials |
| products.py | Stores and manages bicycle products |
| bom.py | Defines the Bill of Materials for each bicycle |
| inventory.py | Displays inventory and updates material stock |
| mrp.py | Calculates material requirements and shortages |
| production.py | Checks material availability and handles production stock deduction |
| tests/ | Contains automated test files for the project |

## 6. Object-Oriented Implementation

The project uses classes to represent materials and products.

- Material: Represents a material and manages its name, quantity, and price.
- RawMaterial: Inherits from Material and overrides the display method.
- Product: Represents a bicycle product and stores its name and price.

Encapsulation is implemented by keeping the material quantity private and accessing or modifying it through methods such as get_quantity(), add_stock(), and deduct_stock().

The __str__() method provides a readable string representation of objects.

## 7. Testing

The project uses pytest for automated testing and pytest-cov to measure test coverage.

### Install the testing tools

python -m pip install pytest pytest-cov

### Run all tests

Run this command from the project folder containing main.py:

python -m pytest -v

### Check test coverage

python -m pytest --cov=. --cov-report=term-missing

### Latest Test Results

- Tests passed: 59
- Tests failed: 0
- Overall coverage: 60%

Coverage measures how many executable statements were run by the tests. Some interactive application functions still need additional tests, so 60% coverage does not mean every feature and edge case has been tested.

## 8. How to Run the Application

1. Open the project folder in a terminal.
2. Make sure Python is installed.
3. Run the application:

python main.py

4. Follow the menu options to manage materials, products, inventory, material requirements, and production.

## 9. Limitations

- Data is stored in memory using Python dictionaries.
- Data resets when the application is closed.
- This is a beginner-level command-line application.
- No database or external storage is implemented.
- The application demonstrates basic MRP concepts and is not a complete industrial MRP solution.

## 10. Conclusion

This project demonstrates the basic working of a Material Requirements Planning (MRP) system using a bicycle manufacturing example.

It brings together raw material management, inventory checking, Bill of Materials (BOM), material requirement calculations, shortage identification, production planning, object-oriented programming, and automated testing in one command-line application.