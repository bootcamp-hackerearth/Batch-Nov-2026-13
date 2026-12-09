
# Bank Account CLI and Calculator

## Project Description

This project is a Python command-line application that demonstrates
calculator operations, bank account management, exception handling,
JSON file storage, and automated testing using Pytest.

## Features

- Basic calculator operations.
- Deposit money into a bank account.
- Withdraw money from a bank account.
- Check account balance.
- View transaction history.
- Save account details in a JSON file.
- Handle custom exceptions.
- Automated testing using Pytest.

## Technologies Used

- Python
- Pytest
- JSON
- Exception Handling
- File Handling
- Type Hints

## Project Structure

```text
Day15/
├── main.py
├── calculator.py
├── bank_account.py
├── exceptions.py
├── storage.py
├── data.json
├── test_main.py
├── test_bank_account.py
└── README.md
```

## Installation

Install Pytest:

```bash
pip install pytest
```

## Run the Application

```bash
python main.py
```

## Run Tests

Run all tests:

```bash
pytest -v
```

Run CLI tests:

```bash
pytest -v test_main.py
```

Run exception tests:

```bash
pytest -v test_bank_account.py
```

## Testing Concepts

### Fixtures

Fixtures provide reusable test data and setup.

### Parametrization

Parametrization allows the same test function to run with different inputs.

### pytest.raises

pytest.raises checks whether the expected exception is raised.

## Expected Result

The application should support account operations, handle invalid
inputs, save account data in JSON, and pass all automated tests.
