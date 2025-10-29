"""
Authentication and User Management
"""
import os
import hashlib
import secrets
from datetime import datetime, timedelta
import json

# Simple file-based user storage (for demo - use database in production)
USERS_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                          'data', 'users.json')

# In-memory session storage (use Redis in production)
_sessions = {}


def hash_password(password):
    """Hash password with SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def generate_session_token():
    """Generate secure session token"""
    return secrets.token_urlsafe(32)


def load_users():
    """Load users from file"""
    os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
    
    if not os.path.exists(USERS_FILE):
        # Create demo accounts
        demo_users = {
            'demo@greencompute.com': {
                'password': hash_password('demo123'),
                'company_name': 'GreenTech Solutions',
                'created_at': datetime.now().isoformat(),
                'org_id': 1,
                'subscription': 'premium'
            },
            'admin@ecofriendly.in': {
                'password': hash_password('admin123'),
                'company_name': 'EcoFriendly IT Services',
                'created_at': datetime.now().isoformat(),
                'org_id': 2,
                'subscription': 'enterprise'
            }
        }
        save_users(demo_users)
        return demo_users
    
    with open(USERS_FILE, 'r') as f:
        return json.load(f)


def save_users(users):
    """Save users to file"""
    os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)


def register_user(email, password, company_name):
    """
    Register new user
    
    Returns:
        (success: bool, message: str, user_data: dict)
    """
    users = load_users()
    
    if email in users:
        return False, "Email already registered", None
    
    # Create new user
    users[email] = {
        'password': hash_password(password),
        'company_name': company_name,
        'created_at': datetime.now().isoformat(),
        'org_id': len(users) + 1,
        'subscription': 'free',
        'carbon_saved': 0,
        'tasks_scheduled': 0
    }
    
    save_users(users)
    
    return True, "Registration successful", {
        'email': email,
        'company_name': company_name,
        'org_id': users[email]['org_id']
    }


def login_user(email, password):
    """
    Authenticate user and create session
    
    Returns:
        (success: bool, message: str, session_token: str, user_data: dict)
    """
    users = load_users()
    
    if email not in users:
        return False, "Invalid email or password", None, None
    
    user = users[email]
    
    if user['password'] != hash_password(password):
        return False, "Invalid email or password", None, None
    
    # Create session
    token = generate_session_token()
    _sessions[token] = {
        'email': email,
        'created_at': datetime.now(),
        'expires_at': datetime.now() + timedelta(hours=24)
    }
    
    # Return user data (without password)
    user_data = {
        'email': email,
        'company_name': user['company_name'],
        'org_id': user['org_id'],
        'subscription': user.get('subscription', 'free'),
        'carbon_saved': user.get('carbon_saved', 0),
        'tasks_scheduled': user.get('tasks_scheduled', 0)
    }
    
    return True, "Login successful", token, user_data


def verify_session(token):
    """
    Verify session token
    
    Returns:
        (valid: bool, user_email: str or None)
    """
    if token not in _sessions:
        return False, None
    
    session = _sessions[token]
    
    # Check expiration
    if datetime.now() > session['expires_at']:
        del _sessions[token]
        return False, None
    
    return True, session['email']


def logout_user(token):
    """Logout user by removing session"""
    if token in _sessions:
        del _sessions[token]
        return True, "Logged out successfully"
    return False, "Invalid session"


def get_user_profile(email):
    """Get user profile data"""
    users = load_users()
    
    if email not in users:
        return None
    
    user = users[email]
    return {
        'email': email,
        'company_name': user['company_name'],
        'org_id': user['org_id'],
        'subscription': user.get('subscription', 'free'),
        'carbon_saved': user.get('carbon_saved', 0),
        'tasks_scheduled': user.get('tasks_scheduled', 0),
        'member_since': user['created_at']
    }


def update_carbon_savings(email, carbon_saved):
    """Update user's carbon savings"""
    users = load_users()
    
    if email in users:
        users[email]['carbon_saved'] = users[email].get('carbon_saved', 0) + carbon_saved
        users[email]['tasks_scheduled'] = users[email].get('tasks_scheduled', 0) + 1
        save_users(users)
        return True
    
    return False
