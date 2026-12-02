# DAY 3 – PYTHON SETUP, VARIABLES & DATA TYPES

## 1. What is Python?
Python is a high-level, interpreted programming language used for software development, automation, data analysis and machine learning.

## 2. Python Setup
To execute Python programs, we need:
- Python Interpreter
- Visual Studio Code
- Python Extension

## 3. Variables
A variable is a named storage location used to store data.

Example:
```python
product_name = "Notebook"
price = 50
quantity = 10
```

## 4. Data Types

Python has different built-in data types.

- int – Integer numbers
- float – Decimal numbers
- str – Text values
- bool – True or False
- list – Collection of elements
- tuple – Ordered immutable collection
- set – Collection of unique elements
- dict – Key-value pairs

## 5. type() Function
The type() function is used to identify the data type of a variable.

Example:
```python
price = 50
print(type(price))
```

Output:
<class 'int'>

## 6. User Input
The input() function is used to receive input from the user.

Example:
```python
name = input("Enter your name: ")
print(name)
```

Note: input() returns a string by default.

## 7. Type Conversion
Type conversion means converting one data type into another.

Example:
```python
age = int(input("Enter age: "))
price = float(input("Enter price: "))
```

## 8. Application in RET-CP-01
Variables and data types are used to store:
- SKU IDs
- Product categories
- Forecast horizon
- Service level
- Approval threshold
- Database configuration

These concepts help us create configuration settings for our Demand Forecasting and Replenishment application.