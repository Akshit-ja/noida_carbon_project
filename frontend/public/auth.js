// Authentication JavaScript
// API Base URL - Make it globally accessible
window.API_BASE = window.API_BASE || 'http://localhost:5000';

// Session Management - Make globally accessible
window.currentUser = null;
window.sessionToken = null;
let currentUser = null;
let sessionToken = null;

// Check if user is already logged in on page load
document.addEventListener('DOMContentLoaded', () => {
    const savedToken = localStorage.getItem('sessionToken');
    const savedUser = localStorage.getItem('currentUser');
    
    if (savedToken && savedUser) {
        sessionToken = savedToken;
        window.sessionToken = savedToken;
        currentUser = JSON.parse(savedUser);
        window.currentUser = currentUser;
        verifySession();
    }
});

// Show Register Form
function showRegister() {
    document.getElementById('loginForm').classList.add('hidden');
    document.getElementById('registerForm').classList.remove('hidden');
}

// Show Login Form
function showLogin() {
    document.getElementById('registerForm').classList.add('hidden');
    document.getElementById('loginForm').classList.remove('hidden');
}

// Handle Registration
async function handleRegister(event) {
    event.preventDefault();
    
    const company = document.getElementById('regCompany').value;
    const email = document.getElementById('regEmail').value;
    const password = document.getElementById('regPassword').value;
    
    const submitBtn = event.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<span class="loading"></span> Creating Account...';
    submitBtn.disabled = true;
    
    try {
        const response = await fetch(`${API_BASE}/auth/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                company_name: company,
                email: email,
                password: password
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Show motivational popup
            showMotivationPopup(
                "Welcome Aboard! 🎉",
                data.motivation || "🌱 Welcome aboard! You're taking the first step towards sustainable computing!"
            );
            
            // Auto-login after successful registration
            setTimeout(() => {
                closePopup();
                document.getElementById('loginEmail').value = email;
                document.getElementById('loginPassword').value = password;
                showLogin();
            }, 3000);
        } else {
            alert('Registration failed: ' + (data.message || 'Unknown error'));
        }
    } catch (error) {
        console.error('Registration error:', error);
        alert('Failed to connect to server. Please try again.');
    } finally {
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    }
}

// Handle Login
async function handleLogin(event) {
    event.preventDefault();
    
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    
    const submitBtn = event.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<span class="loading"></span> Logging in...';
    submitBtn.disabled = true;
    
    try {
        const response = await fetch(`${API_BASE}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                email: email,
                password: password
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Save session - Backend returns 'token' not 'session_token'!
            sessionToken = data.token;
            window.sessionToken = data.token;
            currentUser = data.user;
            window.currentUser = data.user;
            localStorage.setItem('sessionToken', sessionToken);
            localStorage.setItem('currentUser', JSON.stringify(currentUser));
            
            // Show motivational popup
            showMotivationPopup(
                "Welcome Back! 🌍",
                data.motivation || `🎉 Welcome back, ${currentUser.company_name}! Ready to save the planet?`
            );
            
            // Transition to dashboard
            setTimeout(() => {
                closePopup();
                showDashboard();
            }, 2500);
        } else {
            alert('Login failed: ' + (data.message || 'Invalid credentials'));
        }
    } catch (error) {
        console.error('Login error:', error);
        alert('Failed to connect to server. Please make sure the backend is running on http://localhost:5000');
    } finally {
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    }
}

// Handle Logout
async function handleLogout() {
    if (!confirm('Are you sure you want to logout?')) {
        return;
    }
    
    try {
        await fetch(`${API_BASE}/auth/logout`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${sessionToken}`
            }
        });
    } catch (error) {
        console.error('Logout error:', error);
    }
    
    // Clear session
    sessionToken = null;
    currentUser = null;
    localStorage.removeItem('sessionToken');
    localStorage.removeItem('currentUser');
    
    // Show auth page
    document.getElementById('dashboard').classList.add('hidden');
    document.getElementById('authPage').classList.remove('hidden');
    
    showMotivationPopup(
        "See You Soon! 👋",
        "🌿 Keep up the great work! Every action counts for a greener future!"
    );
    
    setTimeout(() => {
        closePopup();
    }, 2000);
}

// Verify Session
async function verifySession() {
    try {
        const response = await fetch(`${API_BASE}/auth/verify`, {
            method: 'GET',
            headers: {
                'Authorization': `Bearer ${sessionToken}`
            }
        });
        
        if (response.ok) {
            const data = await response.json();
            currentUser = data.user;
            showDashboard();
        } else {
            // Session invalid, clear and show login
            sessionToken = null;
            currentUser = null;
            localStorage.removeItem('sessionToken');
            localStorage.removeItem('currentUser');
        }
    } catch (error) {
        console.error('Session verification error:', error);
    }
}

// Show Dashboard
function showDashboard() {
    document.getElementById('authPage').classList.add('hidden');
    document.getElementById('dashboard').classList.remove('hidden');
    
    // Update user info
    document.getElementById('companyName').textContent = currentUser.company_name;
    document.getElementById('carbonSaved').textContent = `${currentUser.carbon_saved.toFixed(2)} kg CO₂ saved`;
    document.getElementById('totalCarbonSaved').textContent = currentUser.carbon_saved.toFixed(1);
    
    // Calculate trees equivalent (1 tree absorbs ~21 kg CO2 per year)
    const trees = Math.round(currentUser.carbon_saved / 21);
    document.getElementById('treesEquivalent').textContent = trees;
    
    // Load user profile for latest stats
    loadUserProfile();
}

// Load User Profile
async function loadUserProfile() {
    try {
        const apiBase = window.API_BASE || 'http://localhost:5000';
        const token = window.sessionToken || sessionToken || localStorage.getItem('sessionToken');
        
        console.log('[Profile] Loading profile with token:', token ? 'Present' : 'Missing');
        
        const response = await fetch(`${apiBase}/auth/profile`, {
            method: 'GET',
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        console.log('[Profile] Response status:', response.status);
        
        if (response.ok) {
            const data = await response.json();
            console.log('[Profile] Response data:', data);
            
            // Backend returns 'profile' not 'user'!
            currentUser = data.profile || data.user;
            window.currentUser = currentUser;
            
            // Update stats with safety checks
            if (currentUser && typeof currentUser.carbon_saved === 'number') {
                const carbonSavedEl = document.getElementById('carbonSaved');
                const totalCarbonEl = document.getElementById('totalCarbonSaved');
                const treesEl = document.getElementById('treesEquivalent');
                
                if (carbonSavedEl) carbonSavedEl.textContent = `${currentUser.carbon_saved.toFixed(2)} kg CO₂ saved`;
                if (totalCarbonEl) totalCarbonEl.textContent = currentUser.carbon_saved.toFixed(1);
                
                const trees = Math.round(currentUser.carbon_saved / 21);
                if (treesEl) treesEl.textContent = trees;
                
                console.log('[Profile] Stats updated - Carbon:', currentUser.carbon_saved, 'Trees:', trees);
            } else {
                console.warn('[Profile] User data missing carbon_saved field:', currentUser);
            }
        } else {
            console.error('[Profile] Failed to load profile, status:', response.status);
        }
    } catch (error) {
        console.error('[Profile] Exception while loading profile:', error);
    }
}

// Get Auth Headers - Make globally accessible
window.getAuthHeaders = function() {
    const token = window.sessionToken || sessionToken || localStorage.getItem('sessionToken');
    return {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    };
}

// Make auth functions globally accessible for inline event handlers
window.handleLogin = handleLogin;
window.handleRegister = handleRegister;
window.showLogin = showLogin;
window.showRegister = showRegister;
window.handleLogout = handleLogout;
window.loadUserProfile = loadUserProfile;

console.log('[Auth] Auth.js loaded and functions registered');
