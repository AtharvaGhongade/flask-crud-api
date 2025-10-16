# Flask CRUD API (Books)

Simple Flask REST API for basic CRUD operations using SQLite.

## Features
- Add, view, update, and delete books via REST endpoints.
- Automatic SQLite DB creation (`books.db`).
- JSON input/output with basic validation.

## Demo

### 1) Add a book (Postman)
<img width="1920" height="1080" alt="README_postman" src="https://github.com/user-attachments/assets/9d4b6d26-e634-49dc-85bd-4969bf4ada9a" />

*Postman: `POST /books` — shows JSON body and `201 CREATED` response.*

### 2) List all books (Browser)
<img width="1920" height="1040" alt="README_browser" src="https://github.com/user-attachments/assets/90600882-a80d-4d3a-9283-b8257d516bac" />

*Browser: `GET /books` — shows stored books returned as a JSON array.*

## Setup (local)
1. `python -m venv venv`  
2. `.\venv\Scripts\Activate.ps1`  *(Windows PowerShell)*  
3. `pip install -r requirements.txt`  
4. `python app.py`

API runs at: `http://127.0.0.1:5000`

## Quick example (curl)

**Add a book**
```bash
curl -X POST -H "Content-Type: application/json" \
 -d '{"title":"Flask Made Easy","author":"Atharva","price":250}' \
 http://127.0.0.1:5000/books
List books

bash
Copy code
curl http://127.0.0.1:5000/books
Files
app.py – Flask app and DB init

requirements.txt – dependencies

test_requests.py – basic test client

README_assets/ – demo screenshots
