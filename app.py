from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import math

app = Flask(__name__)
CORS(app)

products = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "price": 55000},
    {"id": 2, "name": "Headphones", "category": "Electronics", "price": 2500},
    {"id": 3, "name": "Smartphone", "category": "Electronics", "price": 30000},
    {"id": 4, "name": "Mouse", "category": "Electronics", "price": 900},
    {"id": 5, "name": "T-Shirt", "category": "Clothing", "price": 800},
    {"id": 6, "name": "Jeans", "category": "Clothing", "price": 1500},
    {"id": 7, "name": "Jacket", "category": "Clothing", "price": 2200},
    {"id": 8, "name": "Shoes", "category": "Clothing", "price": 1800},
    {"id": 9, "name": "Python Basics", "category": "Books", "price": 500},
    {"id": 10, "name": "Data Science", "category": "Books", "price": 700},
    {"id": 11, "name": "Web Development", "category": "Books", "price": 600},
    {"id": 12, "name": "Machine Learning", "category": "Books", "price": 850}
]

@app.route("/")
def home():
    return jsonify({"message": "Live Query Filter System is running!"})

@app.route("/dashboard")
def dashboard():
    return send_from_directory(".", "index.html")

@app.route("/api/products")
def get_products():
    search = request.args.get("search", "").lower()
    categories = request.args.getlist("category")
    page = max(1, request.args.get("page", 1, type=int))
    limit = max(1, min(100, request.args.get("limit", 4, type=int)))

    filtered = [
        p for p in products
        if search in p["name"].lower()
        and (not categories or p["category"] in categories)
    ]

    total = len(filtered)
    total_pages = math.ceil(total / limit) if total else 0
    start = (page - 1) * limit

    return jsonify({
        "products": filtered[start:start + limit],
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": total_pages
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
