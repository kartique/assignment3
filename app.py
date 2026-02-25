import flask
from flask import request, jsonify
import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data.json')

app = flask.Flask(__name__)

@app.route('/')
def home():
    return '<h1 style="text-align:center;">Welcome to the Flask API</h1>', 200

@app.route('/api/data', methods=['POST'])
def receive_data():
    data = request.get_json()
    print(data)
    return jsonify({"message": "Data received successfully", "received_data": data}), 200

@app.route('/api', methods=['GET'])
def get_data():
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid data format"}), 500

if __name__ == '__main__':
    app.run(debug=True)