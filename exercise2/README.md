# Trustia — Technical Test

## Exercise 1

Single Python file: `exercise1.py`

```bash
python exercise1.py
```

## Exercise 2

Django application for product management and invoicing.

### Setup

```bash
cd exercise2
pip install django
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

### Features

**Products**
- List with pagination (5 per page)
- Create, edit, delete

**Invoices**
- Create an invoice by selecting products and quantities
- Paginated invoice list
- Invoice detail: product list, total units, total amount

### Stack

- Python / Django
- SQLite
- HTML / CSS (no external dependencies)
