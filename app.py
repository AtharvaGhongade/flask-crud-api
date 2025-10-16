
import sqlite3
import os
from flask import Flask, request, jsonify, g

DATABASE = 'books.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        # connect and return rows as dict-like objects
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def init_db():
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        conn.execute('''
            CREATE TABLE books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                price REAL
            )
        ''')
        conn.commit()
        conn.close()
        print("Initialized new database:", DATABASE)
    else:
        print("Database already exists:", DATABASE)

app = Flask(__name__)

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/books', methods=['GET'])
def get_books():
    rows = query_db('SELECT * FROM books ORDER BY id')
    books = [dict(row) for row in rows]
    return jsonify(books), 200

@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    row = query_db('SELECT * FROM books WHERE id=?', (book_id,), one=True)
    if row is None:
        return jsonify({'error': 'Book not found'}), 404
    return jsonify(dict(row)), 200

@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'JSON with "title" required'}), 400

    title = data['title']
    author = data.get('author', '')
    try:
        price = float(data.get('price', 0))
    except (TypeError, ValueError):
        return jsonify({'error': 'price must be a number'}), 400

    db = get_db()
    cur = db.execute('INSERT INTO books (title, author, price) VALUES (?, ?, ?)',
                     (title, author, price))
    db.commit()
    book_id = cur.lastrowid
    row = query_db('SELECT * FROM books WHERE id=?', (book_id,), one=True)
    return jsonify(dict(row)), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()
    if not data:
        return jsonify({'error': 'JSON body required'}), 400

    row = query_db('SELECT * FROM books WHERE id=?', (book_id,), one=True)
    if row is None:
        return jsonify({'error': 'Book not found'}), 404

    title = data.get('title', row['title'])
    author = data.get('author', row['author'])
    try:
        price = float(data.get('price', row['price']))
    except (TypeError, ValueError):
        return jsonify({'error': 'price must be a number'}), 400

    db = get_db()
    db.execute('UPDATE books SET title=?, author=?, price=? WHERE id=?',
               (title, author, price, book_id))
    db.commit()
    row = query_db('SELECT * FROM books WHERE id=?', (book_id,), one=True)
    return jsonify(dict(row)), 200

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    row = query_db('SELECT * FROM books WHERE id=?', (book_id,), one=True)
    if row is None:
        return jsonify({'error': 'Book not found'}), 404

    db = get_db()
    db.execute('DELETE FROM books WHERE id=?', (book_id,))
    db.commit()
    return jsonify({'message': 'Book deleted'}), 200

if __name__ == '__main__':
    init_db()
    # debug=True is helpful for development; remove or set False for production
    app.run(host='127.0.0.1', port=5000, debug=True)
