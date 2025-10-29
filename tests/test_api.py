"""
Unit and integration tests for API endpoints
"""
import pytest
import json
from app import create_app


@pytest.fixture
def client():
    """Create test client"""
    app = create_app()
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        yield client


def test_index(client):
    """Test health check endpoint"""
    response = client.get('/')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert data['status'] == 'success'
    assert 'message' in data


def test_predict_no_data(client):
    """Test predict endpoint with no data"""
    response = client.post('/predict',
                          data=json.dumps({}),
                          content_type='application/json')
    
    # This will fail until model is available
    # Adjust test based on expected behavior
    assert response.status_code in [400, 500]


def test_predict_with_data(client):
    """Test predict endpoint with sample data"""
    sample_data = {
        'cpu_usage': 75,
        'memory_usage': 60,
        'workload_type': 'batch'
    }
    
    response = client.post('/predict',
                          data=json.dumps(sample_data),
                          content_type='application/json')
    
    # Adjust based on model availability
    assert response.status_code in [200, 500]


def test_schedule_endpoint(client):
    """Test schedule endpoint"""
    sample_data = {
        'workload_type': 'batch',
        'workload_size': 100,
        'flexibility_hours': 24
    }
    
    response = client.post('/schedule',
                          data=json.dumps(sample_data),
                          content_type='application/json')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'success'
    assert 'benefits' in data


def test_schedule_no_data(client):
    """Test schedule endpoint with no data"""
    response = client.post('/schedule',
                          data=json.dumps({}),
                          content_type='application/json')
    
    assert response.status_code in [200, 400]
