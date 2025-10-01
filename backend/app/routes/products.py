from flask import Blueprint, jsonify, request
from app.models.models import Product
from pymongo import MongoClient
from config import Config

products_bp = Blueprint('products', __name__)
mongo = MongoClient(Config.MONGO_URI)
db = mongo.get_database()

@products_bp.route('/api/products', methods=['GET'])
def get_products():
    """
    Get all products
    ---
    tags:
      - Products
    responses:
      200:
        description: A list of products
        schema:
          type: array
          items:
            type: object
            properties:
              name:
                type: string
                description: The name of the product
              type:
                type: string
                description: Product type (Key or Secondary)
              category:
                type: string
                description: Product category
              description:
                type: string
                description: Product description
              features:
                type: array
                items:
                  type: string
                description: List of product features
              gallery_images:
                type: array
                items:
                  type: string
                description: List of image URLs
    """
    products = list(db.products.find({}, {'_id': 0}))
    return jsonify(products)