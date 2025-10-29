"""
GreenCompute Backend Server
Run this file to start the sustainable computing platform API
"""
from flask import Flask
from flask_cors import CORS
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    
    # Enable CORS for frontend access
    CORS(app, resources={
        r"/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Configuration
    app.config['SECRET_KEY'] = 'greencompute-sustainable-ai-2024'
    app.config['JSON_SORT_KEYS'] = False
    
    # Register blueprints
    try:
        import sys
        import os
        # Add current directory to path
        current_dir = os.path.dirname(os.path.abspath(__file__))
        if current_dir not in sys.path:
            sys.path.insert(0, current_dir)
        
        from routes.main import main_bp
        from routes.auth_routes import auth_bp
        from routes.optimizer_routes import optimizer_bp
        
        app.register_blueprint(main_bp)
        app.register_blueprint(auth_bp, url_prefix='/auth')
        app.register_blueprint(optimizer_bp, url_prefix='/optimizer')
        
        print("✅ All routes registered successfully!")
        
    except ImportError as e:
        print(f"⚠️ Warning: Could not import routes - {e}")
        print("Make sure all required files are present")
        import traceback
        traceback.print_exc()
    
    return app


if __name__ == '__main__':
    print("=" * 60)
    print("🌍 GreenCompute - Sustainable AI Platform")
    print("=" * 60)
    print("\n🚀 Starting backend server...\n")
    
    # Create data directory if it doesn't exist
    data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    os.makedirs(data_dir, exist_ok=True)
    print(f"✅ Data directory ready: {data_dir}")
    
    # Create app
    app = create_app()
    
    # Print available endpoints
    print("\n📡 Available Endpoints:")
    print("  - http://localhost:5000/              (Health check)")
    print("  - http://localhost:5000/auth/login    (Authentication)")
    print("  - http://localhost:5000/schedule      (Task scheduling)")
    print("  - http://localhost:5000/optimizer/    (ML optimization)")
    
    print("\n🧪 Demo Account:")
    print("  Email: demo@greencompute.com")
    print("  Password: demo123")
    
    print("\n" + "=" * 60)
    print("✨ Backend is ready! Open frontend to start saving CO₂!")
    print("=" * 60 + "\n")
    
    # Run server
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=True
    )
