from flask import Blueprint, jsonify, render_template, request

web = Blueprint("web", __name__)
items = [
    {"id": 1, "name": "Packing tape", "quantity": 24},
    {"id": 2, "name": "Shipping labels", "quantity": 80},
]


@web.get("/")
def dashboard():
    return render_template("index.html", items=items)


@web.get("/api/items")
def list_items():
    return jsonify(items)


@web.post("/api/items")
def add_item():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    quantity = data.get("quantity", 0)
    if not name:
        return jsonify({"error": "Item name is required"}), 400
    item = {"id": len(items) + 1, "name": name, "quantity": int(quantity)}
    items.append(item)
    return jsonify(item), 201
