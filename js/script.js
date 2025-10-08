document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');

    loginForm.addEventListener('submit', async function(event) {
        event.preventDefault(); 
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        // Send login data to the back-end server
        try {
            const response = await fetch('http://localhost:3000/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ username, password })
            });

            const data = await response.json();

            if (data.success) {
                // If login is successful, redirect based on the role from the server
                if (data.role === 'admin') {
                    window.location.href = 'admin_dashboard.html';
                } else if (data.role === 'doctor') {
                    window.location.href = 'doctor_dashboard.html';
                } else if (data.role === 'patient') {
                    window.location.href = 'patient_dashboard.html';
                }
            } else {
                // If login fails, show an alert
                alert(data.message);
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Could not connect to the server.');
        }
    });
});