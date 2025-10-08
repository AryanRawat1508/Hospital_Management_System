import sqlite3

# Connect to the database (this will create the file if it doesn't exist)
conn = sqlite3.connect('hospital.db')
cursor = conn.cursor()

# --- Create Tables ---

# Users table for login
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
''')

# Appointments table
cursor.execute('''
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT NOT NULL,
    doctor_name TEXT NOT NULL,
    appointment_time TEXT NOT NULL,
    status TEXT NOT NULL
)
''')

# --- Insert Sample Data ---

# Clear existing data to avoid duplicates when re-running
cursor.execute("DELETE FROM users")
cursor.execute("DELETE FROM appointments")

# Sample users
sample_users = [
    ('admin', 'password123', 'admin'),
    ('doctor_sharma', 'password123', 'doctor'),
    ('patient_kumar', 'password123', 'patient')
]
cursor.executemany("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", sample_users)

# Sample appointments
sample_appointments = [
    ('Aarav Kumar', 'Dr. Anjali Sharma', '10:30 AM', 'Confirmed'),
    ('Priya Singh', 'Dr. Anjali Sharma', '11:00 AM', 'Pending'),
    ('Rohan Gupta', 'Dr. Anjali Sharma', '11:30 AM', 'Confirmed')
]
cursor.executemany("INSERT INTO appointments (patient_name, doctor_name, appointment_time, status) VALUES (?, ?, ?, ?)", sample_appointments)


# Save (commit) the changes and close the connection
conn.commit()
conn.close()

print("Database created and populated successfully.")