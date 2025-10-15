from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DATA_FILE = "data.json"

# Initialize data.json if not exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def calculate_score(product):
    score = 0
    material = product.get("material", "").lower()
    packaging = product.get("packaging", "").lower()
    energy = product.get("energy", "").lower()
    recyclable = product.get("recyclable", False)

    # Example scoring logic
    score += 40 if material in ["recycled", "bamboo", "organic"] else 10
    score += 20 if packaging in ["minimal", "recyclable"] else 5
    score += 20 if energy == "renewable" else 5
    score += 20 if recyclable else 0

    return min(score, 100)

@app.route("/api/products", methods=["POST"])
def add_product():
    product = request.get_json()
    if not product.get("name"):
        return jsonify({"error": "Product name is required"}), 400

    product["id"] = int(json.dumps(load_data().__len__() + 1))
    product["score"] = calculate_score(product)

    data = load_data()
    data.append(product)
    save_data(data)

    return jsonify(product), 201

@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify(load_data()), 200

@app.route("/api/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    data = load_data()
    new_data = [p for p in data if p["id"] != id]
    save_data(new_data)
    return jsonify({"message": "Deleted successfully"}), 200

@app.route("/", methods=["GET"])
def index():
    return jsonify({"message": "Sustainability Score Calculator API is running!"})

if __name__ == "__main__":
    app.run(debug=True)
