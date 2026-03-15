from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# ---------- ROUTES----------

@app.route('/')
def hello_world():
    return "Hello from Flask backend!"


@app.route('/submit', methods=['POST'])
def submit():
    form_data = request.json

    with open('users.json', 'r') as file:
        users = json.load(file)

    users.append(form_data)

    with open('users.json', 'w') as file:
        json.dump(users, file, indent=4)

    return jsonify({"message": "Data submitted successfully"}), 201

@app.route('/read_data', methods=['GET'])
def read_user_data():
    with open('users.json', 'r') as file:
        data = json.load(file)

    return jsonify({
        "data": data,
        "message": "User JSON data read successfully"
    })


# ---------- RUN APP----------

if __name__ == '__main__':
    app.run(port=8000,host='0.0.0.0',debug=True)