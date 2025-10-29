"""
Configuration settings for the application
"""
import os
from datetime import timedelta


class Config:
    """Base configuration"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = False
    TESTING = False
    
    # API settings
    API_TITLE = 'Noida Carbon Workload API'
    API_VERSION = '1.0'
    
    # Model settings
    MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model', 'noida_carbon_workload_model.pkl')
    DATASET_PATH = os.path.join(os.path.dirname(__file__), 'model', 'noida_carbon_workload_dataset.csv')
    
    # CORS settings
    CORS_HEADERS = 'Content-Type'
    
    # Scheduling settings
    DEFAULT_FLEXIBILITY_HOURS = 24
    CARBON_INTENSITY_UPDATE_INTERVAL = timedelta(hours=1)


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    ENV = 'development'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    ENV = 'production'
    
    # Override with production settings
    SECRET_KEY = os.environ.get('SECRET_KEY')


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
