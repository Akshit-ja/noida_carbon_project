"""
Authentication routes for login, register, logout
"""
from flask import Blueprint, request, jsonify
from models.auth import (
    register_user,
    login_user,
    logout_user,
    verify_session,
    get_user_profile
)

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """
    Register new user/company
    
    Expected JSON:
    {
        "email": "company@example.com",
        "password": "secure_password",
        "company_name": "GreenTech Solutions"
    }
    """
    try:
        data = request.get_json()
        
        email = data.get('email')
        password = data.get('password')
        company_name = data.get('company_name')
        
        if not all([email, password, company_name]):
            return jsonify({
                'status': 'error',
                'message': 'Email, password, and company name are required'
            }), 400
        
        success, message, user_data = register_user(email, password, company_name)
        
        if success:
            return jsonify({
                'status': 'success',
                'message': message,
                'user': user_data,
                'motivation': "🌱 Welcome aboard! You're taking the first step towards sustainable computing!"
            }), 201
        else:
            return jsonify({
                'status': 'error',
                'message': message
            }), 400
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login user
    
    Expected JSON:
    {
        "email": "company@example.com",
        "password": "secure_password"
    }
    """
    try:
        data = request.get_json()
        
        email = data.get('email')
        password = data.get('password')
        
        if not all([email, password]):
            return jsonify({
                'status': 'error',
                'message': 'Email and password are required'
            }), 400
        
        success, message, token, user_data = login_user(email, password)
        
        if success:
            return jsonify({
                'status': 'success',
                'message': message,
                'token': token,
                'user': user_data,
                'motivation': f"🎉 Welcome back, {user_data['company_name']}! Ready to save the planet?"
            })
        else:
            return jsonify({
                'status': 'error',
                'message': message
            }), 401
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        if not token:
            return jsonify({
                'status': 'error',
                'message': 'No session token provided'
            }), 400
        
        success, message = logout_user(token)
        
        return jsonify({
            'status': 'success' if success else 'error',
            'message': message
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@auth_bp.route('/profile', methods=['GET'])
def profile():
    """Get user profile"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        if not token:
            return jsonify({
                'status': 'error',
                'message': 'Authentication required'
            }), 401
        
        valid, email = verify_session(token)
        
        if not valid:
            return jsonify({
                'status': 'error',
                'message': 'Invalid or expired session'
            }), 401
        
        profile_data = get_user_profile(email)
        
        if not profile_data:
            return jsonify({
                'status': 'error',
                'message': 'User not found'
            }), 404
        
        return jsonify({
            'status': 'success',
            'profile': profile_data
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@auth_bp.route('/verify', methods=['GET'])
def verify():
    """Verify session token"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        if not token:
            return jsonify({
                'status': 'error',
                'message': 'No token provided',
                'valid': False
            }), 401
        
        valid, email = verify_session(token)
        
        if valid:
            user_data = get_user_profile(email)
            return jsonify({
                'status': 'success',
                'valid': True,
                'user': user_data
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Invalid or expired token',
                'valid': False
            }), 401
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e),
            'valid': False
        }), 500
