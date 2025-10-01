from flask import Blueprint, jsonify
from app.models.models import Testimonial
from pymongo import MongoClient
from config import Config

testimonials_bp = Blueprint('testimonials', __name__)
mongo = MongoClient(Config.MONGO_URI)
db = mongo.get_database()

@testimonials_bp.route('/api/testimonials', methods=['GET'])
def get_testimonials():
    """
    Get all testimonials
    ---
    tags:
      - Testimonials
    responses:
      200:
        description: A list of testimonials
        schema:
          type: array
          items:
            type: object
            properties:
              client_name:
                type: string
                description: Name of the client
              project_type:
                type: string
                description: Type of project reviewed
              review_text:
                type: string
                description: The testimonial text
              rating:
                type: number
                description: Rating from 1-5
    """
    testimonials = list(db.testimonials.find({}, {'_id': 0}))
    return jsonify(testimonials)