from datetime import datetime
from bson import ObjectId

class Product:
    def __init__(self, name, type, category, description, features=None, gallery_images=None):
        self.name = name
        self.type = type  # "Key" or "Secondary"
        self.category = category  # "Websites", "Mugs", etc.
        self.description = description
        self.features = features or []
        self.gallery_images = gallery_images or []
    
    def to_dict(self):
        return {
            "name": self.name,
            "type": self.type,
            "category": self.category,
            "description": self.description,
            "features": self.features,
            "gallery_images": self.gallery_images
        }

class Order:
    def __init__(self, customer_name, customer_email, customer_phone, 
                 product_category, custom_message, design_file_path=None):
        self.customer_name = customer_name
        self.customer_email = customer_email
        self.customer_phone = customer_phone
        self.product_category = product_category
        self.custom_message = custom_message
        self.design_file_path = design_file_path
        self.order_date = datetime.utcnow()
        self.status = "New"
    
    def to_dict(self):
        return {
            "customer_name": self.customer_name,
            "customer_email": self.customer_email,
            "customer_phone": self.customer_phone,
            "product_category": self.product_category,
            "custom_message": self.custom_message,
            "design_file_path": self.design_file_path,
            "order_date": self.order_date,
            "status": self.status
        }

class Testimonial:
    def __init__(self, client_name, project_type, review_text, rating):
        self.client_name = client_name
        self.project_type = project_type
        self.review_text = review_text
        self.rating = rating
    
    def to_dict(self):
        return {
            "client_name": self.client_name,
            "project_type": self.project_type,
            "review_text": self.review_text,
            "rating": self.rating
        }