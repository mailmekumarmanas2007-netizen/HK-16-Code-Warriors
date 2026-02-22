// Authentication handling script

async function handleLogin(e) {
    e.preventDefault();

    const phone = document.getElementById('phone').value;
    const password = document.getElementById('password').value;
    const btn = document.getElementById('loginBtn');
    const errorMsg = document.getElementById('loginError');

    btn.disabled = true;
    btn.innerText = 'Logging in...';
    errorMsg.style.display = 'none';

    try {
        const response = await fetch('/api/auth/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ phone, password })
        });

        const data = await response.json();

        if (response.ok) {
            // Save token
            localStorage.setItem('agrointel_token', data.access_token);
            localStorage.setItem('agrointel_user', JSON.stringify(data.user));

            // Redirect to dashboard
            window.location.href = '/dashboard';
        } else {
            errorMsg.innerText = data.message || 'Login failed.';
            errorMsg.style.display = 'block';

            // Re-trigger animation
            errorMsg.style.animation = 'none';
            void errorMsg.offsetWidth;
            errorMsg.style.animation = 'shake 0.5s ease-in-out';
        }
    } catch (err) {
        errorMsg.innerText = 'Network error. Please try again.';
        errorMsg.style.display = 'block';
    } finally {
        btn.disabled = false;
        btn.innerText = 'Login to Dashboard';
    }
}

async function handleRegister(e) {
    e.preventDefault();

    const name = document.getElementById('name').value;
    const phone = document.getElementById('phone').value;
    const password = document.getElementById('password').value;
    const confirm_password = document.getElementById('confirm_password').value;
    const location = document.getElementById('location').value;
    const soil_type = document.getElementById('soil_type').value;
    const role = document.getElementById('role').value;

    const btn = document.getElementById('registerBtn');
    const errorMsg = document.getElementById('registerError');

    const phoneRegex = /^\+91\d{10}$/;
    if (!phoneRegex.test(phone)) {
        showError(errorMsg, "Phone number must be +91 followed by 10 digits.");
        return;
    }

    if (location && !location.toLowerCase().includes('india')) {
        showError(errorMsg, "Service is restricted to locations in India.");
        return;
    }

    if (password !== confirm_password) {
        showError(errorMsg, "Passwords do not match.");
        return;
    }

    btn.disabled = true;
    btn.innerText = 'Creating Account...';
    errorMsg.style.display = 'none';

    try {
        const response = await fetch('/api/auth/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, phone, password, location, soil_type, role })
        });

        const data = await response.json();

        if (response.ok) {
            // Save token
            localStorage.setItem('agrointel_token', data.access_token);
            localStorage.setItem('agrointel_user', JSON.stringify(data.user));

            // Redirect straight to dashboard
            btn.innerText = 'Success! Redirecting...';
            btn.style.backgroundColor = 'var(--success-color)';
            setTimeout(() => {
                window.location.href = '/dashboard';
            }, 1000);
        } else {
            showError(errorMsg, data.message || 'Registration failed.');
            btn.disabled = false;
            btn.innerText = 'Create Account';
        }
    } catch (err) {
        showError(errorMsg, 'Network error. Please try again.');
        btn.disabled = false;
        btn.innerText = 'Create Account';
    }
}

function showError(element, msg) {
    element.innerText = msg;
    element.style.display = 'block';
    element.style.animation = 'none';
    void element.offsetWidth;
    element.style.animation = 'shake 0.5s ease-in-out';
}

function handleLogout() {
    localStorage.removeItem('agrointel_token');
    localStorage.removeItem('agrointel_user');
    window.location.href = '/login';
}

function checkAuth() {
    const token = localStorage.getItem('agrointel_token');
    if (!token && window.location.pathname.includes('/dashboard')) {
        window.location.href = '/login';
    }
}

// Run check on page load if applicable
checkAuth();
