"""
ML Model Optimizer - Recommends best ML model for datasets to minimize carbon emissions
"""
import joblib
import os
import numpy as np
import pandas as pd
from datetime import datetime

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                          'data', 'carbon_model.pkl')

_model = None

# Model efficiency ratings (based on your dataset)
MODEL_EFFICIENCY = {
    'quantized': {
        'energy_multiplier': 1.0,  # Most efficient
        'accuracy_tradeoff': 0.95,  # 95% of standard accuracy
        'description': 'Compressed model, lowest carbon footprint',
        'recommended_for': ['large datasets', 'inference-heavy', 'production']
    },
    'efficient': {
        'energy_multiplier': 1.5,  # Medium efficiency
        'accuracy_tradeoff': 0.98,  # 98% of standard accuracy
        'description': 'Optimized model, balanced performance',
        'recommended_for': ['medium datasets', 'balanced workloads', 'training']
    },
    'standard': {
        'energy_multiplier': 2.0,  # Least efficient
        'accuracy_tradeoff': 1.0,   # Full accuracy
        'description': 'Full model, highest accuracy',
        'recommended_for': ['small datasets', 'research', 'accuracy-critical']
    }
}

# Location carbon baselines
LOCATION_BASELINES = {
    'noida-delhi': 750,
    'mumbai': 700,
    'bengaluru': 650
}


def load_model():
    """Load the trained carbon workload model"""
    global _model
    if _model is None:
        model_data = joblib.load(MODEL_PATH)
        # Handle both old (direct model) and new (dict with model) formats
        if isinstance(model_data, dict):
            _model = model_data['model']
        else:
            _model = model_data
    return _model


def analyze_dataset_characteristics(dataset_size, data_type, use_case):
    """
    Analyze dataset to recommend optimal ML model
    
    Args:
        dataset_size: Size in GB or number of samples
        data_type: 'image', 'text', 'tabular', 'time_series'
        use_case: 'training', 'inference', 'research', 'production'
        
    Returns:
        Dictionary with dataset analysis
    """
    # Categorize dataset size
    if dataset_size < 1:
        size_category = 'small'
    elif dataset_size < 10:
        size_category = 'medium'
    else:
        size_category = 'large'
    
    # Estimate computational requirements
    if data_type == 'image':
        compute_factor = 3.0  # Images are compute-intensive
    elif data_type == 'text':
        compute_factor = 2.0
    elif data_type == 'time_series':
        compute_factor = 1.5
    else:  # tabular
        compute_factor = 1.0
    
    # Use case requirements
    accuracy_priority = 'high' if use_case in ['research', 'medical'] else 'medium'
    speed_priority = 'high' if use_case in ['production', 'inference'] else 'medium'
    
    return {
        'size_category': size_category,
        'compute_factor': compute_factor,
        'accuracy_priority': accuracy_priority,
        'speed_priority': speed_priority
    }


def recommend_ml_model(dataset_size, data_type='tabular', use_case='production', 
                       location='noida-delhi', accuracy_requirement=0.90):
    """
    Recommend best ML model type based on dataset and requirements
    
    Args:
        dataset_size: Dataset size in GB
        data_type: Type of data (image, text, tabular, time_series)
        use_case: Intended use (training, inference, research, production)
        location: Deployment location
        accuracy_requirement: Minimum acceptable accuracy (0-1)
        
    Returns:
        Dictionary with recommendations
    """
    # Analyze dataset
    analysis = analyze_dataset_characteristics(dataset_size, data_type, use_case)
    
    # Score each model type
    recommendations = []
    
    for model_type, specs in MODEL_EFFICIENCY.items():
        # Check if model meets accuracy requirement
        if specs['accuracy_tradeoff'] < accuracy_requirement:
            continue
        
        # Estimate energy consumption
        base_energy = dataset_size * analysis['compute_factor'] * specs['energy_multiplier']
        
        # Estimate carbon emissions using model
        carbon_intensity = LOCATION_BASELINES[location] * 0.65  # Average intensity
        estimated_emissions = base_energy * carbon_intensity / 1000  # kg CO2e
        
        # Calculate score (lower is better)
        efficiency_score = specs['energy_multiplier']
        accuracy_score = 2.0 - specs['accuracy_tradeoff']  # Penalty for lower accuracy
        total_score = efficiency_score + accuracy_score
        
        recommendations.append({
            'model_type': model_type,
            'estimated_emissions': float(estimated_emissions),
            'energy_consumption': float(base_energy),
            'accuracy_tradeoff': specs['accuracy_tradeoff'],
            'description': specs['description'],
            'recommended_for': specs['recommended_for'],
            'efficiency_score': float(total_score),
            'carbon_savings_vs_standard': float(
                (MODEL_EFFICIENCY['standard']['energy_multiplier'] - specs['energy_multiplier']) 
                / MODEL_EFFICIENCY['standard']['energy_multiplier'] * 100
            )
        })
    
    # Sort by efficiency score (lower is better)
    recommendations.sort(key=lambda x: x['efficiency_score'])
    
    # Best recommendation
    best = recommendations[0] if recommendations else None
    
    return {
        'dataset_analysis': analysis,
        'best_model': best,
        'all_recommendations': recommendations,
        'location': location,
        'potential_savings': {
            'vs_standard_model': f"{recommendations[0]['carbon_savings_vs_standard']:.1f}%" if recommendations else "0%",
            'annual_savings_kg': float(recommendations[0]['estimated_emissions'] * 365) if recommendations else 0
        }
    }


def compare_models_for_task(job_size, location, num_tasks=1, schedule_hour=None):
    """
    Compare all model types for a specific task using the trained ML model
    
    Args:
        job_size: Size of the job in GPU hours
        location: Deployment location
        num_tasks: Number of parallel tasks
        schedule_hour: Hour to run (0-23, None for current)
        
    Returns:
        Comparison of all model types
    """
    # Load model data with encoders
    model_data = joblib.load(MODEL_PATH)
    if isinstance(model_data, dict):
        model = model_data['model']
        label_encoders = model_data.get('label_encoders', {})
        feature_columns = model_data.get('feature_columns', [])
    else:
        model = model_data
        label_encoders = {}
        feature_columns = []
    
    if schedule_hour is None:
        schedule_hour = datetime.now().hour
    
    # Calculate renewable fraction for the hour
    base_renew = 20 + 30 * np.sin(2 * np.pi * (schedule_hour - 12) / 24)
    renewable_fraction = np.clip(base_renew, 0, 50)
    
    # Get baseline intensity
    baseline = LOCATION_BASELINES[location]
    carbon_intensity = baseline * (1 - renewable_fraction / 100)
    
    comparisons = []
    
    for model_type in ['quantized', 'efficient', 'standard']:
        # Create prediction input
        df = pd.DataFrame({
            'job_size': [job_size],
            'schedule_hour': [schedule_hour],
            'org_id': [1],
            'num_tasks': [num_tasks],
            'renewable_fraction': [renewable_fraction],
            'carbon_intensity': [carbon_intensity],
            'location': [location],
            'model_type': [model_type]
        })
        
        # Encode categorical variables if encoders are available
        if label_encoders:
            if 'location' in label_encoders and 'location' in df.columns:
                df['location_encoded'] = label_encoders['location'].transform(df['location'])
            if 'model_type' in label_encoders and 'model_type' in df.columns:
                df['model_type_encoded'] = label_encoders['model_type'].transform(df['model_type'])
        
        # Use feature columns if available, otherwise use all numeric columns
        if feature_columns:
            prediction_features = df[feature_columns]
        else:
            # Fallback: use numeric columns
            prediction_features = df.select_dtypes(include=[np.number])
        
        # Predict emissions
        emission = model.predict(prediction_features)[0]
        
        comparisons.append({
            'model_type': model_type,
            'carbon_emissions': float(emission),
            'description': MODEL_EFFICIENCY[model_type]['description'],
            'accuracy_tradeoff': MODEL_EFFICIENCY[model_type]['accuracy_tradeoff']
        })
    
    # Sort by emissions
    comparisons.sort(key=lambda x: x['carbon_emissions'])
    
    # Calculate savings
    standard_emission = next(c['carbon_emissions'] for c in comparisons if c['model_type'] == 'standard')
    best_emission = comparisons[0]['carbon_emissions']
    savings_pct = (1 - best_emission / standard_emission) * 100 if standard_emission > 0 else 0
    
    return {
        'comparisons': comparisons,
        'best_model': comparisons[0],
        'savings': {
            'kg_co2e': float(standard_emission - best_emission),
            'percentage': float(savings_pct)
        },
        'recommendation': f"Use {comparisons[0]['model_type']} model to save {savings_pct:.1f}% carbon emissions"
    }


def get_model_optimization_tips():
    """Get general tips for model optimization"""
    return {
        'tips': [
            "Use quantized models for inference - 50% energy savings",
            "Train during solar hours (10-16) for 20% lower emissions",
            "Choose Bengaluru datacenter - 13% cleaner than Noida",
            "Batch similar tasks together to reduce overhead",
            "Use mixed precision training (FP16) to reduce compute",
            "Enable gradient checkpointing for large models",
            "Prune unnecessary model layers before deployment",
            "Use knowledge distillation for smaller models"
        ],
        'quick_wins': [
            {"action": "Switch to quantized model", "savings": "50%"},
            {"action": "Move to Bengaluru", "savings": "13%"},
            {"action": "Schedule during solar peak", "savings": "20%"}
        ]
    }
