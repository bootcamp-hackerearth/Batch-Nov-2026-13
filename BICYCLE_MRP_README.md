
# Bicycle Manufacturing MRP System

## Project Overview

The Bicycle Manufacturing MRP System is a simple Python-based Command Line Interface (CLI) application designed to manage raw materials, bicycle products, inventory, and production planning.

The application helps calculate the raw materials required to manufacture bicycles and checks whether sufficient stock is available before starting production.

## Features

1. **Material Management**
   - View available raw materials.
   - Add new raw materials.

2. **Product Management**
   - View available bicycle products.
   - Add new bicycle products.

3. **Bill of Materials (BOM)**
   - View the raw materials required to manufacture each bicycle.

4. **Inventory Management**
   - View current material stock.
   - Add stock to inventory.

5. **Material Requirements Planning (MRP)**
   - Calculate raw material requirements based on production quantity.
   - Identify material shortages.

6. **Production Planning**
   - Select a bicycle product.
   - Enter the production quantity.
   - Check material availability.
   - Deduct materials from inventory after successful production.

## Technologies Used

- Python
- Dictionaries
- Functions
- Modules and Packages
- Loops and Conditional Statements
- Exception Handling
- Command Line Interface (CLI)
- Git and GitHub

## Project Structure

```text
MRP_PROJECT/
│
├── main.py
├── materials.py
├── products.py
├── bom.py
├── inventory.py
├── mrp.py
├── production.py
├── README.md
└── .gitignore
```

## How to Run the Project

### Step 1: Open the project folder

Open the MRP_PROJECT folder in Visual Studio Code.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows Command Prompt:

```cmd
venv\Scripts\activate
```

### Step 4: Run the application

```bash
python main.py
```

## Main Menu

```text
===================================
 BICYCLE MANUFACTURING MRP SYSTEM
===================================

1. Manage Materials
2. Manage Products
3. View Bill of Materials
4. Check Inventory
5. Calculate Material Requirements
6. Production Planning
7. Exit
```

## Example

If we plan to manufacture 5 Mountain Bicycles, the application calculates the required materials using the Bill of Materials.

For example:

| Material | Quantity Required |
|---|---:|
| Bicycle Frame | 5 |
| Wheels | 10 |
| Tyres | 10 |
| Handlebar | 5 |
| Seat | 5 |
| Brake Set | 5 |
| Chain | 5 |

The application compares these requirements with available inventory and identifies any shortages.

## Limitations

- Inventory data is stored in Python dictionaries.
- Data is not permanently saved.
- Inventory changes are lost when the application is restarted.
- The application does not use a database or external storage.

## Conclusion

This project demonstrates the basic concepts of Python programming through a simple Bicycle Manufacturing MRP application. It provides basic material management, inventory checking, material requirement calculations, and production planning through a command-line interface.
