from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)
DATABASE = 'hospital.db'

# Function to connect to the database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    return conn

# --- API Endpoint for Login ---
@app.route('/login', methods=['POST'])
def login():
    credentials = request.get_json()
    username = credentials.get('username')
    password = credentials.get('password')
    
    conn = get_db_connection()
    # Query the database for a user that matches the credentials
    user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password)).fetchone()
    conn.close()
    
    if user:
        # If user is found, return success and their role
        return jsonify({"success": True, "role": user['role']})
    else:
        # If not found, return an error
        return jsonify({"success": False, "message": "Invalid username or password"}), 401

# --- API Endpoint for Doctor Dashboard Data ---
@app.route('/api/doctor/dashboard', methods=['GET'])
def doctor_dashboard():
    conn = get_db_connection()
    appointments = conn.execute('SELECT patient_name, appointment_time, status FROM appointments').fetchall()
    conn.close()

    # Convert the database rows to a list of dictionaries
    appointments_list = [dict(row) for row in appointments]
    
    dashboard_data = {
        "appointmentsToday": len(appointments_list),
        "activePatients": 42,  # Static for now
        "pendingReports": 3,   # Static for now
        "upcomingAppointments": appointments_list
    }
    return jsonify(dashboard_data)

if __name__ == '__main__':
    app.run(port=3000, debug=True)