from flask import Flask, jsonify, request, abort

app = Flask(__name__)

inventory = {}
next_id = 1


@app.get("/items")
def list_items():
    return jsonify(list(inventory.values()))


@app.get("/items/<int:item_id>")
def get_item(item_id):
    item = inventory.get(item_id)
    if item is None:
        abort(404)
    return jsonify(item)


@app.post("/items")
def create_item():
    global next_id
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        abort(400, "name is required")
    item = {
        "id": next_id,
        "name": name,
        "quantity": int(data.get("quantity", 0)),
        "price": float(data.get("price", 0)),
    }
    inventory[next_id] = item
    next_id += 1
    return jsonify(item), 201


@app.put("/items/<int:item_id>")
def update_item(item_id):
    item = inventory.get(item_id)
    if item is None:
        abort(404)
    data = request.get_json(silent=True) or {}
    if "name" in data:
        item["name"] = data["name"]
    if "quantity" in data:
        item["quantity"] = int(data["quantity"])
    if "price" in data:
        item["price"] = float(data["price"])
    return jsonify(item)


@app.delete("/items/<int:item_id>")
def delete_item(item_id):
    if inventory.pop(item_id, None) is None:
        abort(404)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
