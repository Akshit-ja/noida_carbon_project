"""
Main API endpoints for carbon prediction
Integrates with Noida Carbon Workload ML model
"""
from flask import Blueprint, request, jsonify
from models.carbon_model import (
    load_model, 
    predict_carbon_footprint,
    predict_optimal_schedule
)
from models.auth import verify_session, update_carbon_savings
from services.scheduler import calculate_scheduling_benefit
import random

main_bp = Blueprint('main', __name__)


def require_auth(f):
    """Decorator to require authentication"""
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'status': 'error', 'message': 'Authentication required'}), 401
        
        valid, email = verify_session(token)
        if not valid:
            return jsonify({'status': 'error', 'message': 'Invalid session'}), 401
        
        request.user_email = email
        return f(*args, **kwargs)
    
    decorated.__name__ = f.__name__
    return decorated


@main_bp.route('/')
def index():
    """Health check endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'Noida Carbon Workload API is running',
        'version': '1.0',
        'endpoints': {
            'predict': '/predict - Predict carbon emissions for a workload',
            'schedule': '/schedule - Find optimal scheduling time',
            'optimize': '/optimize - Get multi-location/model recommendations'
        }
    })


@main_bp.route('/predict', methods=['POST'])
@require_auth
def predict():
    """
    Predict carbon footprint based on workload data
    
    Expected JSON input:
    {
        "job_size": 50,              // GPU hours or workload units
        "schedule_hour": 12,          // Hour 0-23 (optional, defaults to now)
        "location": "noida-delhi",    // noida-delhi, mumbai, bengaluru (optional)
        "model_type": "standard",     // standard, efficient, quantized (optional)
        "num_tasks": 3                // Number of tasks (optional)
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'status': 'error',
                'message': 'No data provided. Required: job_size'
            }), 400
        
        if 'job_size' not in data:
            return jsonify({
                'status': 'error',
                'message': 'job_size is required'
            }), 400
        
        # Get prediction from ML model
        prediction = predict_carbon_footprint(data)
        
        # Motivational messages
        motivation_messages = [
            "🌍 Great! You're measuring your carbon impact!",
            "📊 Knowledge is power - now optimize for green!",
            "💡 Understanding emissions is the first step to reducing them!",
            "🎯 You're on the path to sustainable computing!"
        ]
        
        return jsonify({
            'status': 'success',
            'prediction': prediction,
            'motivation': random.choice(motivation_messages)
        })
    
    except FileNotFoundError:
        return jsonify({
            'status': 'error',
            'message': 'Model file not found. Please upload noida_carbon_workload_model.pkl to model/ folder'
        }), 500
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@main_bp.route('/schedule', methods=['POST'])
@require_auth
def schedule():
    """
    Find optimal scheduling time to minimize carbon emissions
    
    Expected JSON input:
    {
        "job_size": 50,
        "location": "noida-delhi",
        "model_type": "standard",
        "flexibility_hours": 24      // How many hours ahead to search
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'status': 'error',
                'message': 'No data provided'
            }), 400
        
        flexibility_hours = int(data.get('flexibility_hours', 24))
        
        # Get optimal schedule using ML model
        result = predict_optimal_schedule(data, flexibility_hours)
        
        # Update user's carbon savings
        savings_kg = result.get('savings', 0)
        update_carbon_savings(request.user_email, savings_kg)
        
        # Motivational messages
        motivation_messages = [
            "🌱 You're finally on the journey to make the Earth green!",
            "🎯 Almost there! Every optimized task counts!",
            "💚 Brilliant! You're becoming a sustainability pro!",
            "🌍 Together, we're fighting climate change!",
            "⭐ Fantastic choice! Mother Earth thanks you!",
            "🌿 You're making a real difference!",
            "🎉 Woohoo! Carbon footprint reduced!"
        ]
        
        return jsonify({
            'status': 'success',
            'schedule': result,
            'motivation': random.choice(motivation_messages)
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@main_bp.route('/optimize', methods=['POST'])
@require_auth
def optimize():
    """
    Get recommendations for best location and model type
    
    Expected JSON input:
    {
        "job_size": 50,
        "num_tasks": 3
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'job_size' not in data:
            return jsonify({
                'status': 'error',
                'message': 'job_size is required'
            }), 400
        
        job_size = data.get('job_size')
        num_tasks = data.get('num_tasks', 1)
        
        # Test all combinations
        locations = ['noida-delhi', 'mumbai', 'bengaluru']
        model_types = ['standard', 'efficient', 'quantized']
        
        recommendations = []
        best_emission = float('inf')
        best_combo = None
        
        for location in locations:
            for model_type in model_types:
                test_data = {
                    'job_size': job_size,
                    'num_tasks': num_tasks,
                    'location': location,
                    'model_type': model_type,
                    'schedule_hour': 12  # Solar peak
                }
                
                prediction = predict_carbon_footprint(test_data)
                emission = prediction['carbon_footprint']
                
                recommendations.append({
                    'location': location,
                    'model_type': model_type,
                    'emission': emission,
                    'renewable_fraction': prediction['renewable_fraction']
                })
                
                if emission < best_emission:
                    best_emission = emission
                    best_combo = {
                        'location': location,
                        'model_type': model_type,
                        'emission': emission
                    }
        
        # Sort by emission
        recommendations.sort(key=lambda x: x['emission'])
        
        # Calculate savings
        worst_emission = recommendations[-1]['emission']
        savings_kg = worst_emission - best_emission
        update_carbon_savings(request.user_email, savings_kg)
        
        # Motivational messages
        motivation_messages = [
            "🎯 Almost there! You're choosing the greenest option!",
            "🌱 You're finally on the journey to make the Earth green!",
            "⚡ Smart optimization! Less emissions, same results!",
            "💚 Brilliant! You're a carbon-cutting champion!",
            "🌍 Perfect! Location and model optimized for sustainability!"
        ]
        
        return jsonify({
            'status': 'success',
            'best_recommendation': best_combo,
            'all_options': recommendations[:5],  # Top 5
            'motivation': random.choice(motivation_messages)
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

