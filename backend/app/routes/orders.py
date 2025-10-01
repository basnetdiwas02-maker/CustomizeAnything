import os
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from app.models.models import Order
from pymongo import MongoClient
from config import Config

orders_bp = Blueprint('orders', __name__)
mongo = MongoClient(Config.MONGO_URI)
db = mongo.get_database()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@orders_bp.route('/api/orders/create', methods=['POST'])
def create_order():
    """
    Create a new order
    ---
    tags:
      - Orders
    consumes:
      - multipart/form-data
    parameters:
      - in: formData
        name: customer_name
        type: string
        required: true
        description: Customer's full name
      - in: formData
        name: customer_email
        type: string
        required: true
        description: Customer's email address
      - in: formData
        name: customer_phone
        type: string
        required: true
        description: Customer's phone number
      - in: formData
        name: product_category
        type: string
        required: true
        description: Category of the product being ordered
      - in: formData
        name: custom_message
        type: string
        required: true
        description: Customer's custom message or requirements
      - in: formData
        name: design_file
        type: file
        required: false
        description: Design file for secondary products
    responses:
      201:
        description: Order created successfully
      400:
        description: Invalid input or file type
      500:
        description: Server error
    """
    try:
        # Get form data
        customer_name = request.form.get('customer_name')
        customer_email = request.form.get('customer_email')
        customer_phone = request.form.get('customer_phone')
        product_category = request.form.get('product_category')
        custom_message = request.form.get('custom_message')
        
        # Validate required fields
        if not all([customer_name, customer_email, customer_phone, product_category, custom_message]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Handle file upload
        design_file_path = None
        if 'design_file' in request.files:
            file = request.files['design_file']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                if not os.path.exists(Config.UPLOAD_FOLDER):
                    os.makedirs(Config.UPLOAD_FOLDER)
                file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
                file.save(file_path)
                design_file_path = file_path
        
        # Create order object
        order = Order(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            product_category=product_category,
            custom_message=custom_message,
            design_file_path=design_file_path
        )
        
        # Save to database
        db.orders.insert_one(order.to_dict())
        
        return jsonify({'message': 'Order created successfully'}), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500