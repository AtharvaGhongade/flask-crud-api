\# Flask CRUD API (Books)



Simple Flask REST API for basic CRUD operations using SQLite.



\## Setup

1\. python -m venv venv

2\. .\\venv\\Scripts\\Activate.ps1

3\. pip install -r requirements.txt

4\. python app.py



API runs at http://127.0.0.1:5000



\## Endpoints

\- GET  /books

\- GET  /books/<id>

\- POST /books (JSON: title, author, price)

\- PUT  /books/<id> (JSON: title, author, price)

\- DELETE /books/<id>



