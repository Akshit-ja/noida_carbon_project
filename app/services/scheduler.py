"""
Scheduling benefit calculations for carbon reduction
"""
import numpy as np
from datetime import datetime, timedelta


def calculate_scheduling_benefit(data):
    """
    Calculate potential carbon reduction through workload scheduling
    
    Args:
        data: Dictionary containing workload and scheduling parameters
        
    Returns:
        Dictionary with scheduling recommendations and benefits
    """
    # Extract scheduling parameters
    workload_type = data.get('workload_type', 'default')
    current_time = data.get('current_time', datetime.now().isoformat())
    workload_size = data.get('workload_size', 0)
    flexibility_hours = data.get('flexibility_hours', 24)
    
    # Calculate carbon intensity over time window
    time_slots = generate_time_slots(current_time, flexibility_hours)
    carbon_intensities = estimate_carbon_intensity(time_slots)
    
    # Find optimal scheduling window
    optimal_slot = find_optimal_slot(carbon_intensities, workload_size)
    current_carbon = carbon_intensities[0] * workload_size
    optimal_carbon = optimal_slot['carbon_footprint']
    
    return {
        'current_carbon_footprint': current_carbon,
        'optimal_carbon_footprint': optimal_carbon,
        'carbon_savings': current_carbon - optimal_carbon,
        'savings_percentage': ((current_carbon - optimal_carbon) / current_carbon * 100) if current_carbon > 0 else 0,
        'recommended_start_time': optimal_slot['time'],
        'time_slots': time_slots,
        'carbon_intensities': carbon_intensities
    }


def generate_time_slots(start_time, hours):
    """Generate time slots for scheduling window"""
    start = datetime.fromisoformat(start_time.replace('Z', '+00:00')) if isinstance(start_time, str) else start_time
    slots = []
    
    for i in range(hours):
        slot_time = start + timedelta(hours=i)
        slots.append(slot_time.isoformat())
    
    return slots


def estimate_carbon_intensity(time_slots):
    """
    Estimate carbon intensity for each time slot
    This is a simplified model - integrate with real-time carbon intensity APIs
    """
    intensities = []
    
    for slot in time_slots:
        time = datetime.fromisoformat(slot.replace('Z', '+00:00'))
        hour = time.hour
        
        # Simplified model: lower intensity during off-peak hours (2am-6am)
        # Higher during peak hours (6pm-10pm)
        if 2 <= hour < 6:
            intensity = np.random.uniform(0.3, 0.5)  # Low carbon intensity
        elif 18 <= hour < 22:
            intensity = np.random.uniform(0.8, 1.0)  # High carbon intensity
        else:
            intensity = np.random.uniform(0.5, 0.7)  # Medium carbon intensity
        
        intensities.append(intensity)
    
    return intensities


def find_optimal_slot(carbon_intensities, workload_size):
    """Find the time slot with lowest carbon footprint"""
    min_index = np.argmin(carbon_intensities)
    
    return {
        'slot_index': int(min_index),
        'carbon_intensity': carbon_intensities[min_index],
        'carbon_footprint': carbon_intensities[min_index] * workload_size,
        'time': None  # Will be filled by caller
    }
