from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app) # This allows your HTML to talk to this Python script

# Database Connection Configuration
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD", # <--- CHANGE THIS TO YOUR MYSQL PASSWORD
        database="grievance_portal"
    )

# --- ROUTE 1: REGISTER USER ---
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO users (fullname, email, password) VALUES (%s, %s, %s)"
        cursor.execute(query, (data['fullname'], data['email'], data['password']))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "User registered successfully!"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# --- ROUTE 2: SUBMIT COMPLAINT ---
@app.route('/submit_complaint', methods=['POST'])
def submit_complaint():
    data = request.json
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """INSERT INTO complaints (user_name, phone_no, location, category, description) 
                   VALUES (%s, %s, %s, %s, %s)"""
        values = (
            data.get('name', 'Anonymous'),
            data.get('phone', 'Not Provided'),
            data.get('location', 'Unknown'),
            data.get('category'),
            data.get('description')
        )
        cursor.execute(query, values)
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Grievance filed in database!"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    print("Server is running on http://127.0.0.1:5000")
    app.run(debug=True)