from flask import Flask, request, jsonify

app = Flask(__name__)

# Data dummy untuk simulasi database
data = []

# Endpoint untuk membaca semua data
@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to the CRUD API"}), 200

@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(data), 200

# Endpoint untuk menambahkan data baru
@app.route('/items', methods=['POST'])
def create_item():
    item = request.json
    data.append(item)
    return jsonify({"message": "Item created", "item": item}), 201

# Endpoint untuk memperbarui data berdasarkan ID
@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    if item_id < 0 or item_id >= len(data):
        return jsonify({"error": "Item not found"}), 404
    updated_item = request.json
    data[item_id] = updated_item
    return jsonify({"message": "Item updated", "item": updated_item}), 200

# Endpoint untuk menghapus data berdasarkan ID
@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    if item_id < 0 or item_id >= len(data):
        return jsonify({"error": "Item not found"}), 404
    deleted_item = data.pop(item_id)
    return jsonify({"message": "Item deleted", "item": deleted_item}), 200

# Menjalankan aplikasi
if __name__ == '__main__':
    app.run(debug=True)