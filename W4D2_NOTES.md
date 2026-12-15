# W4D2 – Blueprints & the App Factory
## Foundation Learning Notes

### 1. What is a Blueprint in Flask?

A Blueprint is a way to divide a large Flask application into smaller parts.

Instead of writing all the API routes in one Python file, we can create separate files for different features.

For example, in a student management application:
- One file handles student operations.
- Another file handles teacher operations.
- Another file handles course operations.

Each section can have its own Blueprint.

**Why do we use Blueprints?**

- Keeps the code organized.
- Makes large applications easier to manage.
- Allows different developers to work on separate modules.
- Avoids keeping all routes in one file.
- Makes code reuse easier.

### 2. What is an App Factory?

An App Factory is a Python function that creates and returns a Flask application.

Instead of creating the Flask application directly in the main file, we create it inside a function called `create_app()`.

Example:

```python
from flask import Flask

def create_app():
    app = Flask(__name__)

    return app
```

Here, `create_app()` creates the application whenever it is called.

**Why is it useful?**

- Keeps application initialization in one place.
- Makes testing easier.
- Supports different configurations.
- Helps register multiple Blueprints.
- Makes the application easier to maintain.

### 3. What is Blueprint Registration?

Creating a Blueprint is not enough. We must connect it to the main Flask application.

This process is called Blueprint registration.

Example:

```python
app.register_blueprint(student_bp)
```

After registration, Flask can handle the routes defined inside that Blueprint.

### 4. URL Prefix

A URL prefix adds a common starting path to all routes inside a Blueprint.

Example:

```python
app.register_blueprint(
    student_bp,
    url_prefix="/api/students"
)
```

If the Blueprint contains a route `/`, its complete URL becomes:

`/api/students/`

### 5. Configuration Classes

Configuration classes store the settings required by a Flask application.

For example:
- Debug mode.
- Secret key.
- Database connection URL.
- Testing settings.

We can create different configurations for development, testing and production.

### 6. Environment Variables

Environment variables store application settings outside the Python source code.

For example, database passwords and secret keys should not be directly written inside application files.

We can use the `os` module and `python-dotenv` package to read these values.

Example:

```python
import os

DATABASE_URL = os.getenv("DATABASE_URL")
```

### 7. How These Concepts Work Together

The application follows this flow:

1. The main Python file calls `create_app()`.
2. The factory creates a Flask application.
3. The required configuration is loaded.
4. Blueprints are registered.
5. The application starts.
6. A client sends an HTTP request.
7. Flask finds the matching Blueprint route.
8. The route processes the request and returns a response.

### 8. Application in MFG-CP-01

In our Manufacturing Resource Planning project, the application contains different modules such as:

- Items – manages material and product details.
- BOM – manages Bill of Materials information.
- Inventory – maintains available stock.
- MPS – manages Master Production Schedule records.
- MRP – calculates material requirements.

We can create separate Blueprints for these modules instead of writing all API endpoints in one file.

The App Factory will initialize the application, load configuration settings and register the different Blueprints.

### 9. Conclusion

Blueprints help divide an application into smaller modules, while the App Factory provides a centralized way to create and configure the Flask application.

Both concepts help make the MFG-CP-01 project more organized, maintainable and easier to expand.
