from flask import Flask, request, jsonify, render_template, redirect, url_for
import json
import os
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

load_dotenv()

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data.json')

app = Flask(__name__)

#database connection
MONGO_URI = os.environ.get('MONGO_URI')
if not MONGO_URI:
    raise ValueError("No MONGO_URI set for Flask application. Did you create a .env file?")
client = MongoClient(MONGO_URI)
db = client['tutedude_db']
collection = db['submissions']

@app.route('/')
def home():
    return '<h1 style="text-align:center;">Welcome to the Flask API</h1>', 200

@app.route('/api/data', methods=['POST'])
def receive_data():
    data = request.get_json()
    print(data)
    return jsonify({"message": "Data received successfully", "received_data": data}), 200

#creating get data from local json file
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

#creating form page
@app.route('/form')
def show_form():
    return render_template('form.html')

# creating submit process
@app.route('/submit', methods=['POST'])
def submit_data():
    name = request.form.get('name')
    description = request.form.get('description')
    
    if not name or not description:
        return render_template('form.html', error="Both name and description are required."), 400
        
    try:
        collection.insert_one({
            "name": name,
            "description": description
        })
        return redirect(url_for('success'))
    except PyMongoError as e:
        return render_template('form.html', error="Database error:" + str(e)), 500
    except Exception as e:
        return render_template('form.html', error='An unexpected error occurred: ' + str(e)), 500

#creating success page
@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)