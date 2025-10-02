import json
from flask import Flask, jsonify, request

app = Flask(__name__)
BOOKS_FILE = 'books.json'

def load_books():
    with open(BOOKS_FILE, 'r') as f:
        return json.load(f)

def save_books(books):
    with open(BOOKS_FILE, 'w') as f:
        json.dump(books, f, indent=4)

@app.route('/books/', methods=['GET'])
def get_books():
    books = load_books()
    return jsonify(books)

@app.route('/books/<int:id>/', methods=['GET'])
def get_book(id):
    books = load_books()
    book = next((book for book in books if book['id'] == id), None)
    if book:
        return jsonify(book)
    return jsonify({"error": "Book not found"}), 404

@app.route('/books/', methods=['POST'])
def add_book():
    books = load_books()
    data = request.get_json()
    new_book = {
        'id': max(book['id'] for book in books) + 1 if books else 1,
        'title': data['title'],
        'author': data.get('author', ''),
        'price': data.get('price', 0)
    }
    books.append(new_book)
    save_books(books)
    return jsonify(new_book), 201

if __name__ == '__main__':
    app.run(debug=True)
