"""
ML model loading and prediction logic
Integrates with the Noida Carbon Workload model trained in Google Colab
"""
import joblib
import os
import numpy as np
import pandas as pd
from datetime import datetime

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                          'data', 'carbon_model.pkl')

_model = None

# Indian grid baselines (from your Colab code)
BASELINE_INTENSITY = {
    'noida-delhi': 750,  # gCO2/kWh
    'mumbai': 700,
    'bengaluru': 650
}


def load_model():
    """Load the trained carbon workload model from Colab"""
    global _model
    
    if _model is None:
        try:
            _model = joblib.load(MODEL_PATH)
            print(f"Model loaded successfully from {MODEL_PATH}")
        except FileNotFoundError:
            print(f"Model file not found at {MODEL_PATH}")
            print("Please download 'noida_carbon_workload_model.pkl' from Colab and place it in the 'model/' folder")
            raise
        except Exception as e:
            print(f"Error loading model: {str(e)}")
            raise
    
    return _model


def calculate_renewable_fraction(schedule_hour):
    """
    Calculate renewable fraction based on hour (matches Colab logic)
    India solar peaks 10-16, avg 20%
    """
    # Base renewable with sine wave for solar (peaks at noon)
    base_renew = 20 + 30 * np.sin(2 * np.pi * (schedule_hour - 12) / 24)
    return np.clip(base_renew, 0, 50)


def calculate_carbon_intensity(location, renewable_fraction):
    """
    Calculate carbon intensity based on location and renewable fraction
    """
    baseline = BASELINE_INTENSITY.get(location, 750)
    carbon_intensity = baseline * (1 - renewable_fraction / 100)
    return carbon_intensity


def predict_carbon_footprint(data):
    """
    Make carbon footprint prediction using the Colab-trained model
    
    Args:
        data: Dictionary with keys:
            - job_size: GPU hours or workload units (float)
            - schedule_hour: Hour of day 0-23 (int, optional - defaults to current hour)
            - location: 'noida-delhi', 'mumbai', or 'bengaluru' (str, optional)
            - model_type: 'standard', 'efficient', or 'quantized' (str, optional)
            - num_tasks: Number of parallel tasks (int, optional)
            - org_id: Organization ID (int, optional)
        
    Returns:
        Dictionary with prediction results
    """
    model_data = load_model()
    model = model_data['model']
    label_encoders = model_data.get('label_encoders', {})
    feature_columns = model_data.get('feature_columns', [])
    
    # Extract and prepare features
    df, location, model_type = prepare_features(data, label_encoders)
    
    # Make prediction using only the model's feature columns
    prediction = model.predict(df[feature_columns])[0]
    
    return {
        'carbon_footprint': float(prediction),
        'unit': 'kg CO2e',
        'location': location,
        'model_type': model_type,
        'schedule_hour': int(df['schedule_hour'].iloc[0]),
        'renewable_fraction': float(df['renewable_fraction'].iloc[0]),
        'carbon_intensity': float(df['carbon_intensity'].iloc[0]),
        'input_data': data
    }


def prepare_features(data, label_encoders=None):
    """
    Extract and format features for model prediction (matches Colab model)
    
    Args:
        data: Dictionary containing input parameters
        label_encoders: Dictionary of LabelEncoders from the model
        
    Returns:
        pandas DataFrame with all required features, original location, original model_type
    """
    if label_encoders is None:
        label_encoders = {}
    
    # Get current hour if not provided
    current_hour = datetime.now().hour
    
    # Extract parameters with defaults
    job_size = float(data.get('job_size', 20))
    schedule_hour = int(data.get('schedule_hour', current_hour))
    location = data.get('location', 'noida-delhi')
    model_type = data.get('model_type', 'standard')
    num_tasks = int(data.get('num_tasks', 1))
    org_id = int(data.get('org_id', 1))
    
    # Calculate derived features
    renewable_fraction = calculate_renewable_fraction(schedule_hour)
    carbon_intensity = calculate_carbon_intensity(location, renewable_fraction)
    
    # Encode categorical variables if encoders provided
    location_encoded = location
    model_type_encoded = model_type
    
    if 'location' in label_encoders:
        try:
            location_encoded = label_encoders['location'].transform([location])[0]
        except:
            location_encoded = 0  # Default if unseen value
    
    if 'model_type' in label_encoders:
        try:
            model_type_encoded = label_encoders['model_type'].transform([model_type])[0]
        except:
            model_type_encoded = 0  # Default if unseen value
    
    # Create DataFrame (must match training features)
    df = pd.DataFrame({
        'job_size': [job_size],
        'schedule_hour': [schedule_hour],
        'num_tasks': [num_tasks],
        'renewable_fraction': [renewable_fraction],
        'location_encoded': [location_encoded],
        'model_type_encoded': [model_type_encoded],
        'carbon_intensity': [carbon_intensity]
    })
    
    return df, location, model_type


def predict_optimal_schedule(data, flexibility_hours=24):
    """
    Find optimal scheduling time within flexibility window
    
    Args:
        data: Base workload parameters
        flexibility_hours: Number of hours to look ahead
        
    Returns:
        Dictionary with optimal schedule and savings
    """
    model_data = load_model()
    model = model_data['model']
    label_encoders = model_data.get('label_encoders', {})
    feature_columns = model_data.get('feature_columns', [])
    current_hour = datetime.now().hour
    
    # Current emission
    current_df, location, model_type = prepare_features(data, label_encoders)
    current_emission = model.predict(current_df[feature_columns])[0]
    
    # Try all hours in flexibility window
    best_hour = current_hour
    best_emission = current_emission
    hourly_predictions = []
    
    for offset in range(flexibility_hours):
        test_hour = (current_hour + offset) % 24
        test_data = data.copy()
        test_data['schedule_hour'] = test_hour
        
        test_df, _, _ = prepare_features(test_data, label_encoders)
        test_emission = model.predict(test_df[feature_columns])[0]
        
        hourly_predictions.append({
            'hour': test_hour,
            'emission': float(test_emission),
            'renewable_fraction': float(test_df['renewable_fraction'].iloc[0])
        })
        
        if test_emission < best_emission:
            best_emission = test_emission
            best_hour = test_hour
    
    savings = current_emission - best_emission
    savings_pct = (savings / current_emission * 100) if current_emission > 0 else 0
    
    return {
        'current_emission': float(current_emission),
        'optimal_emission': float(best_emission),
        'savings': float(savings),
        'savings_percentage': float(savings_pct),
        'current_hour': current_hour,
        'optimal_hour': best_hour,
        'hourly_predictions': hourly_predictions
    }
