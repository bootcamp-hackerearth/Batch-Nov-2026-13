
# Bicycle Manufacturing MRP System

## 1. Project Overview

The Bicycle Manufacturing Material Requirements Planning (MRP) System is a simple command-line application developed using Python.

It helps manage raw materials, bicycle products, inventory, material requirements, and production planning.

The application checks whether sufficient raw materials are available before allowing production.

## 2. Why Did We Choose the Bicycle Manufacturing Example?

We chose bicycle manufacturing because a bicycle consists of several components, such as:

- Bicycle Frame
- Wheels
- Tyres
- Handlebar
- Seat
- Brake Set
- Chain

These components make it easier to understand how a manufacturing company manages raw materials and plans production.

For example, manufacturing one bicycle requires one frame, two wheels, two tyres, and other components.

Using this example, we can practically demonstrate:

- Managing raw materials.
- Maintaining inventory.
- Creating a Bill of Materials (BOM).
- Calculating material requirements.
- Identifying material shortages.
- Planning production.

The example is simple and understandable while covering the important concepts of an MRP system.

## 3. Features

1. Manage raw materials.
2. Add new bicycle products.
3. View the Bill of Materials.
4. Check available inventory.
5. Update material stock.
6. Calculate material requirements.
7. Identify material shortages.
8. Plan production.
9. Deduct materials after successful production.

## 4. Python Concepts Used

### Basic Python
- Variables and data types
- Conditional statements
- Loops
- Functions
- Lists and dictionaries

### Object-Oriented Programming
- Classes and objects
- Constructors (`__init__`)
- Encapsulation
- Inheritance
- Method overriding
- Dunder methods (`__str__`)

### Other Concepts
- Python modules and imports
- Exception handling
- pytest testing

## 5. Project Structure

| File | Description |
|---|---|
| main.py | Main menu and application execution |
| models.py | Material, RawMaterial, and Product classes |
| materials.py | Material management |
| products.py | Bicycle product management |
| bom.py | Bill of Materials details |
| inventory.py | Inventory display and stock updates |
| mrp.py | Material requirement calculations |
| production.py | Production planning and stock deduction |
| tests/ | Automated test cases |

## 6. Object-Oriented Implementation

The project uses classes to represent materials and products.

- Material: Represents a material and manages its stock.
- RawMaterial: Inherits from Material and overrides the display method.
- Product: Represents a bicycle product.

Encapsulation is implemented by keeping the material quantity private and accessing it through methods.

The `__str__()` method provides a readable representation of objects.

## 7. Testing

The project uses pytest for automated testing.

Run all tests using:

```bash
python -m pytest -v
```

Current test result: 34 tests passed.

## 8. How to Run the Application

Open the project folder in the terminal.

Run:

```bash
python main.py
```

Follow the menu options to manage materials, products, inventory, and production.

## 9. Limitations

- Data is stored in memory using Python dictionaries.
- Data resets when the application is closed.
- This is a beginner-level CLI application.
- No database or external storage is implemented.

## 10. Conclusion

This project demonstrates the basic working of a Manufacturing Resource Planning system using Python.

It combines material management, inventory checking, material requirement calculations, production planning, object-oriented programming, and automated testing in one simple command-line application.
