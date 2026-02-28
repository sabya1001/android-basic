from database import SessionLocal, engine, Base
import models
from dependencies import get_password_hash
import uuid

# Ensure tables are created
Base.metadata.create_all(bind=engine)

def seed_database():
    db = SessionLocal()
    try:
        # Check if a seed merchant already exists
        merchant = db.query(models.User).filter(models.User.username == "seed_merchant").first()
        if not merchant:
            print("Creating seed merchant...")
            merchant = models.User(
                username="seed_merchant",
                hashed_password=get_password_hash("password123"),
                role="merchant"
            )
            db.add(merchant)
            db.commit()
            db.refresh(merchant)
            print("Seed merchant created.")

        # Check if products already exist for this merchant
        existing_products_count = db.query(models.Product).filter(models.Product.merchant_id == merchant.id).count()
        if existing_products_count == 0:
            print("Creating 10 seed products...")
            seed_products = [
                {"title": "Wireless Headphones", "description": "Noise-cancelling over-ear headphones.", "price": 199.99, "image_url": "https://example.com/headphones.jpg"},
                {"title": "Smartphone Case", "description": "Durable silicon clear case.", "price": 15.50, "image_url": "https://example.com/case.jpg"},
                {"title": "Gaming Mouse", "description": "High precision RGB gaming mouse.", "price": 49.99, "image_url": "https://example.com/mouse.jpg"},
                {"title": "Mechanical Keyboard", "description": "Tactile blue switches, backlit.", "price": 89.99, "image_url": "https://example.com/keyboard.jpg"},
                {"title": "4K Monitor", "description": "27-inch IPS 4K UHD monitor.", "price": 329.00, "image_url": "https://example.com/monitor.jpg"},
                {"title": "USB-C Hub", "description": "7-in-1 aluminum USB-C hub adapter.", "price": 29.99, "image_url": "https://example.com/hub.jpg"},
                {"title": "Laptop Stand", "description": "Ergonomic aluminum laptop riser.", "price": 24.50, "image_url": "https://example.com/stand.jpg"},
                {"title": "External SSD 1TB", "description": "Portable extreme speed solid state drive.", "price": 119.99, "image_url": "https://example.com/ssd.jpg"},
                {"title": "Webcam 1080p", "description": "HD web camera with microphone.", "price": 39.99, "image_url": "https://example.com/webcam.jpg"},
                {"title": "Bluetooth Speaker", "description": "Waterproof portable wireless speaker.", "price": 59.99, "image_url": "https://example.com/speaker.jpg"},
            ]

            for prod_data in seed_products:
                new_product = models.Product(
                    title=prod_data["title"],
                    description=prod_data["description"],
                    price=prod_data["price"],
                    image_url=prod_data["image_url"],
                    merchant_id=merchant.id
                )
                db.add(new_product)
            db.commit()
            print("10 seed products created successfully!")
        else:
            print(f"Products for seed_merchant already exist ({existing_products_count} found). Skipping product creation.")

    except Exception as e:
        print(f"An error occurred: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
