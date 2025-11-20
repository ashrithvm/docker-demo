from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory database (a simple list)
items = []

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Hello from inside the Docker container!"})

# READ: Get all items
@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(items)

# CREATE: Add an item
@app.route('/items', methods=['POST'])
def add_item():
    item = request.get_json()
    items.append(item)
    return jsonify({"message": "Item added", "item": item}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)