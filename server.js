const express = require('express');
const cors = require('cors');
const fs = require('fs'); // File System module to read our database file

const app = express();
const PORT = 3000;

// Middleware
app.use(cors()); // Allows our front-end to make requests to this server
app.use(express.json()); // Allows the server to understand JSON data from requests

// --- API Endpoint for Login ---
app.post('/login', (req, res) => {
    const { username, password } = req.body;

    // Read our mock database
    fs.readFile('database.json', 'utf8', (err, data) => {
        if (err) {
            return res.status(500).json({ message: 'Error reading database' });
        }

        const database = JSON.parse(data);
        const user = database.users.find(u => u.username === username && u.password === password);

        if (user) {
            // User found, send success response with their role
            res.json({ success: true, role: user.role });
        } else {
            // User not found, send failure response
            res.status(401).json({ success: false, message: 'Invalid username or password' });
        }
    });
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});