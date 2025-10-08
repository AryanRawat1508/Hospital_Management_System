document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');

    loginForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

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
                if (data.role === 'admin') {
                    window.location.href = 'admin_dashboard.html';
                } else if (data.role === 'doctor') {
                    window.location.href = 'doctor_dashboard.html';
                } else if (data.role === 'patient') {
                    window.location.href = 'patient_dashboard.html';
                }
            } else {
                alert(data.message);
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Could not connect to the server.');
        }
    });
});