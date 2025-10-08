from flask import Flask, request, jsonify
from flask_cors import CORS
import json

# Initialize the Flask app
app = Flask(__name__)
# Enable CORS to allow communication from the front-end
CORS(app)

# Function to read data from our mock database
def read_database():
    with open('database.json', 'r') as f:
        return json.load(f)

# --- API Endpoint for Login ---
@app.route('/login', methods=['POST'])
def login():
    # Get username and password from the front-end request
    credentials = request.get_json()
    username = credentials.get('username')
    password = credentials.get('password')
    
    database = read_database()
    # Find a user that matches the credentials
    user = next((u for u in database['users'] if u['username'] == username and u['password'] == password), None)
    
    if user:
        # If user is found, return success and their role
        return jsonify({"success": True, "role": user['role']})
    else:
        # If not found, return an error
        return jsonify({"success": False, "message": "Invalid username or password"}), 401

# --- API Endpoint for Doctor Dashboard Data ---
@app.route('/api/doctor/dashboard', methods=['GET'])
def doctor_dashboard():
    database = read_database()
    
    # Prepare the data to send to the front-end
    dashboard_data = {
        "appointmentsToday": len(database['appointments']),
        "activePatients": 42,  # Static for now
        "pendingReports": 3,   # Static for now
        "upcomingAppointments": database['appointments']
    }
    return jsonify(dashboard_data)

# This makes the server run when the script is executed
if __name__ == '__main__':
    app.run(port=3000, debug=True)