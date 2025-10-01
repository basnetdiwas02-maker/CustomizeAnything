from flask import Flask
from flask_cors import CORS
from flasgger import Swagger
from config import Config
from app.routes.products import products_bp
from app.routes.testimonials import testimonials_bp
from app.routes.orders import orders_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize CORS
    CORS(app)
    
    # Initialize Swagger
    swagger = Swagger(app, template={
        "swagger": "2.0",
        "info": {
            "title": "Customize Anything API",
            "description": "API for managing products, orders, and testimonials",
            "version": "1.0.0"
        },
        "schemes": ["http", "https"]
    })
    
    # Register blueprints
    app.register_blueprint(products_bp)
    app.register_blueprint(testimonials_bp)
    app.register_blueprint(orders_bp)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=Config.DEBUG)