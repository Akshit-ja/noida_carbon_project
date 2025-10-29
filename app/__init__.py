"""
Application factory for Flask app
"""
from flask import Flask
from flask_cors import CORS


def create_app(config_name='default'):
    """Create and configure the Flask application"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object('config')
    
    # Enable CORS for frontend communication
    CORS(app)
    
    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.auth_routes import auth_bp
    from app.routes.optimizer_routes import optimizer_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(optimizer_bp)
    
    return app
