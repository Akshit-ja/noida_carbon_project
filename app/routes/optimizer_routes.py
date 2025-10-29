"""
ML Model Optimizer routes
"""
from flask import Blueprint, request, jsonify
from models.ml_model_optimizer import (
    recommend_ml_model,
    compare_models_for_task,
    get_model_optimization_tips
)
from models.auth import verify_session, update_carbon_savings

optimizer_bp = Blueprint('optimizer', __name__, url_prefix='/optimizer')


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


@optimizer_bp.route('/recommend', methods=['POST'])
@require_auth
def recommend():
    """
    Recommend optimal ML model for dataset
    
    Expected JSON:
    {
        "dataset_size": 5.2,          // GB
        "data_type": "image",          // image, text, tabular, time_series
        "use_case": "production",      // training, inference, research, production
        "location": "noida-delhi",
        "accuracy_requirement": 0.90   // 0-1
    }
    """
    try:
        data = request.get_json()
        
        dataset_size = float(data.get('dataset_size', 1))
        data_type = data.get('data_type', 'tabular')
        use_case = data.get('use_case', 'production')
        location = data.get('location', 'noida-delhi')
        accuracy_requirement = float(data.get('accuracy_requirement', 0.90))
        
        result = recommend_ml_model(
            dataset_size=dataset_size,
            data_type=data_type,
            use_case=use_case,
            location=location,
            accuracy_requirement=accuracy_requirement
        )
        
        # Calculate potential carbon savings
        if result['best_model']:
            annual_savings = result['potential_savings']['annual_savings_kg']
            trees_equivalent = annual_savings / 21  # 1 tree absorbs ~21kg CO2/year
            
            motivation_messages = [
                f"🌳 By choosing {result['best_model']['model_type']}, you'll save {annual_savings:.0f} kg CO2 annually - equivalent to planting {trees_equivalent:.0f} trees!",
                f"💚 Excellent choice! This could reduce your carbon footprint by {result['best_model']['carbon_savings_vs_standard']:.0f}%!",
                f"🎯 You're on the path to sustainable AI! Keep making green choices!",
                f"⚡ Smart optimization! You're helping build a greener future!"
            ]
            
            import random
            motivation = random.choice(motivation_messages)
        else:
            motivation = "🌱 Every optimization counts! Let's build sustainable AI together!"
        
        return jsonify({
            'status': 'success',
            'recommendation': result,
            'motivation': motivation,
            'impact': {
                'annual_carbon_saved_kg': result['potential_savings']['annual_savings_kg'],
                'trees_equivalent': result['potential_savings']['annual_savings_kg'] / 21,
                'cars_off_road_days': result['potential_savings']['annual_savings_kg'] / 12  # Avg car: 12kg CO2/day
            }
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@optimizer_bp.route('/compare', methods=['POST'])
@require_auth
def compare():
    """
    Compare all model types for a specific task
    
    Expected JSON:
    {
        "job_size": 50,
        "location": "noida-delhi",
        "num_tasks": 3,
        "schedule_hour": 12
    }
    """
    try:
        data = request.get_json()
        
        job_size = float(data.get('job_size', 10))
        location = data.get('location', 'noida-delhi')
        num_tasks = int(data.get('num_tasks', 1))
        schedule_hour = data.get('schedule_hour')  # None = current hour
        
        result = compare_models_for_task(
            job_size=job_size,
            location=location,
            num_tasks=num_tasks,
            schedule_hour=schedule_hour
        )
        
        # Update user's carbon savings if they choose best model
        savings_kg = result['savings']['kg_co2e']
        update_carbon_savings(request.user_email, savings_kg)
        
        motivation_messages = [
            "🎉 Amazing! You're making eco-friendly choices!",
            "🌟 Almost there! Your carbon footprint is shrinking!",
            "💪 You're a sustainability champion!",
            "🌍 Together, we're saving the planet one task at a time!"
        ]
        
        import random
        
        return jsonify({
            'status': 'success',
            'comparison': result,
            'motivation': random.choice(motivation_messages)
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@optimizer_bp.route('/tips', methods=['GET'])
def tips():
    """Get ML model optimization tips"""
    try:
        tips_data = get_model_optimization_tips()
        
        return jsonify({
            'status': 'success',
            'tips': tips_data,
            'motivation': "💡 Small changes, big impact! Let's optimize for a greener tomorrow!"
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500
