// Login Page JavaScript
const API_URL = 'http://localhost:5000';

// Demo credentials for testing
const DEMO_USERS = [
    { username: 'demo', password: 'demo123', name: 'Demo User' },
    { username: 'admin', password: 'admin123', name: 'Admin User' },
    { username: 'test@example.com', password: 'test123', name: 'Test User' }
];

// Toggle password visibility
function togglePassword() {
    const passwordInput = document.getElementById('password');
    const toggleIcon = document.querySelector('.toggle-password');
    
    if (passwordInput.type === 'password') {
        passwordInput.type = 'text';
        toggleIcon.textContent = '🙈';
    } else {
        passwordInput.type = 'password';
        toggleIcon.textContent = '👁️';
    }
}

// Show message to user
function showMessage(message, type = 'success') {
    // Remove existing message
    const existingMessage = document.querySelector('.message');
    if (existingMessage) {
        existingMessage.remove();
    }
    
    // Create new message
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    messageDiv.textContent = message;
    
    // Insert before form
    const form = document.getElementById('loginForm');
    form.parentNode.insertBefore(messageDiv, form);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        messageDiv.remove();
    }, 5000);
}

// Validate credentials
function validateCredentials(username, password) {
    // Check against demo users
    const user = DEMO_USERS.find(u => 
        (u.username === username || u.username === username.toLowerCase()) && 
        u.password === password
    );
    
    return user;
}

// Handle demo login (skip authentication)
function handleDemoLogin() {
    showMessage('🚀 Entering demo mode...', 'info');
    
    // Store demo session
    sessionStorage.setItem('userSession', JSON.stringify({
        username: 'guest',
        name: 'Guest User',
        loginTime: new Date().toISOString(),
        isDemo: true
    }));
    
    // Redirect after short delay
    setTimeout(() => {
        window.location.href = 'index.html';
    }, 1000);
}

// Handle forgot password
function handleForgotPassword(event) {
    event.preventDefault();
    showMessage('📧 Password reset link would be sent to your email. (Demo: Use demo/demo123)', 'info');
}

// Handle login form submission
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;
    const remember = document.getElementById('remember').checked;
    
    // Validation
    if (!username || !password) {
        showMessage('❌ Please enter both username and password', 'error');
        return;
    }
    
    // Add loading state
    const submitBtn = document.querySelector('.btn-login');
    const originalContent = submitBtn.innerHTML;
    submitBtn.classList.add('loading');
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<span class="spinner"></span> Signing in...';
    
    // Simulate API call delay
    setTimeout(() => {
        // Validate credentials
        const user = validateCredentials(username, password);
        
        if (user) {
            // Success
            showMessage(`✅ Welcome back, ${user.name}!`, 'success');
            
            // Store session
            const sessionData = {
                username: user.username,
                name: user.name,
                loginTime: new Date().toISOString(),
                isDemo: false
            };
            
            if (remember) {
                localStorage.setItem('userSession', JSON.stringify(sessionData));
            } else {
                sessionStorage.setItem('userSession', JSON.stringify(sessionData));
            }
            
            // Redirect to main app
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1500);
            
        } else {
            // Failed
            submitBtn.classList.remove('loading');
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalContent;
            
            showMessage('❌ Invalid username or password. Try: demo/demo123', 'error');
            
            // Shake animation
            const loginBox = document.querySelector('.login-box');
            loginBox.style.animation = 'shake 0.5s';
            setTimeout(() => {
                loginBox.style.animation = '';
            }, 500);
        }
    }, 1500);
});

// Add shake animation
const style = document.createElement('style');
style.textContent = `
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-10px); }
        75% { transform: translateX(10px); }
    }
`;
document.head.appendChild(style);

// Check if already logged in
window.addEventListener('load', () => {
    const session = sessionStorage.getItem('userSession') || localStorage.getItem('userSession');
    
    if (session) {
        try {
            const userData = JSON.parse(session);
            showMessage(`👋 Welcome back, ${userData.name}! Redirecting...`, 'info');
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1500);
        } catch (e) {
            console.error('Invalid session data');
        }
    }
    
    console.log('🔐 Login Page Loaded');
    console.log('💡 Demo Credentials:');
    DEMO_USERS.forEach(user => {
        console.log(`   - ${user.username} / ${user.password}`);
    });
});

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Alt + D for demo login
    if (e.altKey && e.key === 'd') {
        e.preventDefault();
        handleDemoLogin();
    }
    
    // Alt + F for forgot password
    if (e.altKey && e.key === 'f') {
        e.preventDefault();
        handleForgotPassword(e);
    }
});

// Auto-fill demo credentials (for testing)
if (window.location.search.includes('demo')) {
    document.getElementById('username').value = 'demo';
    document.getElementById('password').value = 'demo123';
    showMessage('💡 Demo credentials auto-filled!', 'info');
}
