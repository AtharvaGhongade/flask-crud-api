# Flask CRUD API (Books)

Simple Flask REST API for basic CRUD operations using SQLite.

## Features
- GET /books -> list all books
- GET /books/<id> -> get one book
- POST /books -> add a book (JSON: title, author, price)
- PUT /books/<id> -> update a book
- DELETE /books/<id> -> delete a book

## Setup (local)
1. python -m venv venv
2. .\venv\Scripts\Activate.ps1  # on Windows PowerShell
3. pip install -r requirements.txt
4. python app.py

API runs at: http://127.0.0.1:5000

## Files
- `app.py` – Flask app and DB init
- `requirements.txt` – dependencies
- `test_requests.py` – basic test client
- `README.md` – this file

## Resume lines (copy-paste)
- Built a RESTful Flask API with CRUD endpoints and SQLite persistence; created Postman tests and README.
- Implemented input validation, JSON responses, and automated DB initialization for zero-setup demo.
