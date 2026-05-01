from app.database import SessionLocal
from app.models import models
from app.auth_utils import get_password_hash
from app.services.visual_search import visual_service
import requests
import io

def generate_product_embedding(image_url):
    try:
        response = requests.get(image_url, timeout=10)
        if response.status_code == 200:
            return visual_service.generate_embedding(response.content)
    except Exception as e:
        print(f"Failed to generate embedding for {image_url}: {e}")
    return None

def seed_data():
    db = SessionLocal()
    try:
        # 1. Create a test user if not exists
        # user = db.query(models.User).filter(models.User.email == "test@example.com").first()
        # if not user:
        #     user = models.User(
        #         email="test@example.com",
        #         password_hash="dummy_hash", # Skip hashing for now due to bcrypt issue
        #         segment="trend-follower"
        #     )
        #     db.add(user)
        #     db.commit()
        #     db.refresh(user)
        #     print(f"Created user: {user.email}")
            
        #     # Create alert preferences for the user
        #     prefs = models.AlertPreference(user_id=user.id)
        #     db.add(prefs)
        #     db.commit()

        # 2. Create some products
        if db.query(models.Product).count() > 0:
            db.query(models.Product).delete()
            db.commit()

        print("Generating products and AI embeddings...")
        raw_products = [
            # Footwear
            {"name": "Classic White Sneakers", "category": "Footwear", "brand": "Nike", "price": 89.99, "inventory": 10, "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&q=80"},
            {"name": "Running Shoes", "category": "Footwear", "brand": "Adidas", "price": 110.00, "inventory": 15, "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&q=80"},
            {"name": "Casual Loafers", "category": "Footwear", "brand": "Clarks", "price": 75.00, "inventory": 12, "image_url": "https://images.unsplash.com/photo-1533867617858-e7b97e060509?w=800&q=80"},
            
            # Apparel
            {"name": "Denim Jacket", "category": "Apparel", "brand": "Levi's", "price": 120.00, "inventory": 5, "image_url": "https://images.unsplash.com/photo-1551537482-f2075a1d41f2?w=800&q=80"},
            {"name": "Cotton T-Shirt", "category": "Apparel", "brand": "Uniqlo", "price": 19.99, "inventory": 50, "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=800&q=80"},
            {"name": "Slim Fit Chinos", "category": "Apparel", "brand": "Dockers", "price": 55.00, "inventory": 20, "image_url": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=800&q=80"},

            # Accessories
            {"name": "Leather Backpack", "category": "Accessories", "brand": "Fossil", "price": 150.00, "inventory": 8, "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80"},
            {"name": "Aviator Sunglasses", "category": "Accessories", "brand": "Ray-Ban", "price": 165.00, "inventory": 10, "image_url": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=800&q=80"},
            {"name": "Smart Watch", "category": "Accessories", "brand": "Apple", "price": 399.00, "inventory": 5, "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&q=80"},

            # Electronics
            {"name": "Wireless Headphones", "category": "Electronics", "brand": "Sony", "price": 299.99, "inventory": 15, "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&q=80"},
            {"name": "Bluetooth Speaker", "category": "Electronics", "brand": "JBL", "price": 129.00, "inventory": 20, "image_url": "https://images.unsplash.com/photo-1589003020612-61a010255e53?w=800&q=80"},
            {"name": "Noise Cancelling Earbuds", "category": "Electronics", "brand": "Bose", "price": 249.00, "inventory": 10, "image_url": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=800&q=80"},
        ]

        products = []
        for p_data in raw_products:
            print(f"Processing {p_data['name']}...")
            embedding = generate_product_embedding(p_data['image_url'])
            product = models.Product(
                name=p_data['name'],
                category=p_data['category'],
                brand=p_data['brand'],
                price=p_data['price'],
                inventory=p_data['inventory'],
                image_url=p_data['image_url'],
                embedding=embedding
            )
            products.append(product)

        db.add_all(products)
        db.commit()
        print(f"Added {len(products)} products with AI embeddings")
            
    except Exception as e:
        print(f"Error seeding: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
