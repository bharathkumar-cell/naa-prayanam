// ============================================
// LOGIN PAGE - JavaScript
// Handles simple username-only login
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    const messageDiv = document.getElementById('message');

    // Handle login form submission
    loginForm.addEventListener('submit', async function(e) {
        e.preventDefault();

        // Get username
        const username = document.getElementById('username').value.trim();

        if (!username) {
            showMessage('Please enter a username', 'error');
            return;
        }

        try {
            // Send login request to backend
            const response = await fetch('/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ username: username })
            });

            const data = await response.json();

            if (data.success) {
                showMessage('Login successful! Redirecting...', 'success');
                // Redirect to main page after 1 second
                setTimeout(() => {
                    window.location.href = '/';
                }, 1000);
            } else {
                showMessage(data.message || 'Login failed', 'error');
            }
        } catch (error) {
            showMessage('Error connecting to server', 'error');
            console.error('Login error:', error);
        }
    });

    // Show message to user
    function showMessage(text, type) {
        messageDiv.textContent = text;
        messageDiv.className = 'message ' + type;
        messageDiv.style.display = 'block';
    }
});
