from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Mock Database
products = [
    {"id": 1, "name": "Men's Batik Shirt", "price": 2500, "img": "..."},
    {"id": 2, "name": "Women's Saree", "price": 8500, "img": "..."}
]

@app.route('/')
def index():
    return render_template('index.html') # Serve the HTML file above

@app.route('/api/products', methods=['GET'])
def get_products():
    return jsonify(products)

@app.route('/api/add_product', methods=['POST'])
def add_product():
    data = request.json
    products.append(data)
    return jsonify({"success": True, "message": "Product added"})

if __name__ == '__main__':
    app.run(debug=True)