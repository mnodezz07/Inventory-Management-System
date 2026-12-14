Python Flask REST API Inventory Management System
# Introduction
Built with Python, Flask, SQLAlchemy and SQLite. The application allows users to manage inventory products, monitor stock levels, update prices, search products and retrieve product information using an external barcode lookup API.

It enables users to:
  Allow users to:
  Add new inventory items.
  View inventory details.
  Update item prices or stock levels.
  Delete products.
  Find item on api.

# Tools
Flask, SQLAlchemy, Marshmallow, REST APIs, Python, Flask-Migrate, Requests and Git & GitHub

## Installation and Setup

# Prerequisites
Ensure you have the following installed:
      Python 3.10 or later.
      pip (Python package manager).
      Git.

# 1. Clone the repository

git clone 
Navigate into the project directory:
cd inventory-management-system

# 2. Create a virtual environment
python3 -m venv .venv

# 3. Activate the virtual environment

Linux/macOS:
source .venv/bin/activate

# 4. Install dependencies

pip install -r requirements.txt
pip install Flask Flask-SQLAlchemy Flask-Migrate requests
Save the dependencies:
  pip freeze > requirements.txt

# Database Migrations

The application uses Flask-Migrate and Alembic to manage database schema changes.

# Initialize migrations
flask --app run.py db init

# Generate a migration
flask --app run.py db migrate -m "Create inventory tables"

# Apply migrations
flask --app run.py db upgrade

# Running the Application
Start the Flask development server:
  python3 run.py
  python -m app.cli

# API Endpoints
1. POST  /api/inventory        Add a new product
2. GET   /api/inventory        Retrieve all products
3. GET   /api/inventory/<id>   Retrieve a specific product
4. PUT   /api/inventory/<id>   Update a product
5. DELETE /api/inventory/<id>  Delete a product
6. GET    /api/inventory/search?q=<query>  Search local inventory
7. GET    /api/inventory/lookup/<barcode>  Look up an external product




# END
