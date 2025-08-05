"""
Sample Data Generator

This module provides functions to generate sample data for testing the application.
"""

import json
from datetime import datetime, timedelta
import random
from pathlib import Path
from typing import List, Dict, Any

# Default categories for sample data
DEFAULT_CATEGORIES = [
    "Electronics",
    "Clothing", 
    "Food & Beverages",
    "Books",
    "Sports",
    "Home & Garden",
    "Health & Beauty",
    "Toys & Games",
    "Automotive",
    "Other"
]

DEFAULT_PAYMENT_METHODS = [
    "Cash",
    "Credit Card",
    "Debit Card", 
    "Digital Wallet",
    "Bank Transfer",
    "Check"
]


def get_sample_products() -> List[Dict[str, Any]]:
    """Generate sample product data."""
    products = [
        # Electronics
        {
            "name": "Samsung Galaxy S23",
            "category": "Electronics",
            "price": 89999.00,
            "cost": 75000.00,
            "stock_quantity": 25,
            "min_stock_level": 5,
            "barcode": "8801643914158",
            "description": "Latest Samsung flagship smartphone with advanced camera",
            "is_active": True,
            "image_url": "resources/images/products/samsung_s23.png"
        },
        {
            "name": "iPhone 15 Pro",
            "category": "Electronics",
            "price": 134900.00,
            "cost": 110000.00,
            "stock_quantity": 15,
            "min_stock_level": 3,
            "barcode": "0194253777489",
            "description": "Apple's premium smartphone with titanium design",
            "is_active": True,
            "image_url": "resources/images/products/iphone_15.png"
        },
        {
            "name": "Dell Laptop XPS 13",
            "category": "Electronics",
            "price": 125000.00,
            "cost": 100000.00,
            "stock_quantity": 8,
            "min_stock_level": 2,
            "barcode": "8806088880112",
            "description": "Ultra-portable laptop with Intel Core i7 processor",
            "is_active": True,
            "image_url": "resources/images/products/dell_xps13.png"
        },
        {
            "name": "Sony WH-1000XM5",
            "category": "Electronics",
            "price": 29990.00,
            "cost": 22000.00,
            "stock_quantity": 30,
            "min_stock_level": 10,
            "barcode": "4548736140844",
            "description": "Premium noise-canceling wireless headphones",
            "is_active": True,
            "image_url": "resources/images/products/sony_headphones.png"
        },
        
        # Clothing
        {
            "name": "Nike Air Max 270",
            "category": "Clothing",
            "price": 12995.00,
            "cost": 8000.00,
            "stock_quantity": 45,
            "min_stock_level": 15,
            "barcode": "0196149101620",
            "description": "Comfortable running shoes with Air Max technology",
            "is_active": True,
            "image_url": "resources/images/products/nike_airmax.png"
        },
        {
            "name": "Levi's 501 Jeans",
            "category": "Clothing",
            "price": 4999.00,
            "cost": 3000.00,
            "stock_quantity": 60,
            "min_stock_level": 20,
            "barcode": "5400537009799",
            "description": "Classic straight-fit denim jeans",
            "is_active": True,
            "image_url": "resources/images/products/levis_jeans.png"
        },
        {
            "name": "Adidas T-Shirt",
            "category": "Clothing",
            "price": 1999.00,
            "cost": 1200.00,
            "stock_quantity": 80,
            "min_stock_level": 25,
            "barcode": "4059322458446",
            "description": "Comfortable cotton t-shirt with Adidas logo",
            "is_active": True,
            "image_url": "resources/images/products/adidas_tshirt.png"
        },
        
        # Food & Beverages
        {
            "name": "Coca Cola 500ml",
            "category": "Food & Beverages",
            "price": 40.00,
            "cost": 25.00,
            "stock_quantity": 200,
            "min_stock_level": 50,
            "barcode": "8901030837302",
            "description": "Refreshing cola drink in 500ml bottle",
            "is_active": True,
            "image_url": "resources/images/products/coca_cola.png"
        },
        {
            "name": "Lay's Classic Chips",
            "category": "Food & Beverages",
            "price": 20.00,
            "cost": 12.00,
            "stock_quantity": 150,
            "min_stock_level": 40,
            "barcode": "8901030881767",
            "description": "Crispy potato chips with classic salt flavor",
            "is_active": True,
            "image_url": "resources/images/products/lays_chips.png"
        },
        {
            "name": "Nestle KitKat",
            "category": "Food & Beverages",
            "price": 10.00,
            "cost": 6.00,
            "stock_quantity": 300,
            "min_stock_level": 100,
            "barcode": "8901030875216",
            "description": "Crispy wafer chocolate bar",
            "is_active": True,
            "image_url": "resources/images/products/kitkat.png"
        },
        
        # Books
        {
            "name": "Harry Potter Collection",
            "category": "Books",
            "price": 2999.00,
            "cost": 2000.00,
            "stock_quantity": 20,
            "min_stock_level": 5,
            "barcode": "9780439708180",
            "description": "Complete 7-book series by J.K. Rowling",
            "is_active": True,
            "image_url": "resources/images/products/harry_potter.png"
        },
        {
            "name": "The Alchemist",
            "category": "Books",
            "price": 299.00,
            "cost": 180.00,
            "stock_quantity": 35,
            "min_stock_level": 10,
            "barcode": "9780062315007",
            "description": "Bestselling novel by Paulo Coelho",
            "is_active": True,
            "image_url": "resources/images/products/alchemist.png"
        },
        
        # Sports
        {
            "name": "Wilson Tennis Racket",
            "category": "Sports",
            "price": 8999.00,
            "cost": 6500.00,
            "stock_quantity": 12,
            "min_stock_level": 3,
            "barcode": "0887768638917",
            "description": "Professional tennis racket for intermediate players",
            "is_active": True,
            "image_url": "resources/images/products/tennis_racket.png"
        },
        {
            "name": "Football Size 5",
            "category": "Sports",
            "price": 1999.00,
            "cost": 1200.00,
            "stock_quantity": 25,
            "min_stock_level": 8,
            "barcode": "8906022333058",
            "description": "Official size football for professional play",
            "is_active": True,
            "image_url": "resources/images/products/football.png"
        },
        
        # Home & Garden
        {
            "name": "Coffee Maker",
            "category": "Home & Garden",
            "price": 7999.00,
            "cost": 5500.00,
            "stock_quantity": 18,
            "min_stock_level": 5,
            "barcode": "0050946008417",
            "description": "Automatic drip coffee maker with programmable timer",
            "is_active": True,
            "image_url": "resources/images/products/coffee_maker.png"
        },
        {
            "name": "Indoor Plant Pot",
            "category": "Home & Garden",
            "price": 599.00,
            "cost": 350.00,
            "stock_quantity": 40,
            "min_stock_level": 15,
            "barcode": "8901030123456",
            "description": "Ceramic pot perfect for indoor plants",
            "is_active": True,
            "image_url": "resources/images/products/plant_pot.png"
        }
    ]
    
    return products


def get_sample_customers() -> List[Dict[str, Any]]:
    """Generate sample customer data."""
    customers = [
        {
            "name": "John Doe",
            "email": "john.doe@email.com",
            "phone": "+91-9876543210",
            "address": "123 Main Street, City, State 12345",
            "customer_type": "regular",
            "total_purchases": 15420.50,
            "last_visit": (datetime.now() - timedelta(days=2)).isoformat(),
            "loyalty_points": 154
        },
        {
            "name": "Jane Smith",
            "email": "jane.smith@email.com",
            "phone": "+91-9876543211",
            "address": "456 Oak Avenue, City, State 12346",
            "customer_type": "vip",
            "total_purchases": 45600.75,
            "last_visit": (datetime.now() - timedelta(days=1)).isoformat(),
            "loyalty_points": 456
        },
        {
            "name": "Mike Johnson",
            "email": "mike.johnson@email.com",
            "phone": "+91-9876543212",
            "address": "789 Pine Road, City, State 12347",
            "customer_type": "wholesale",
            "total_purchases": 125000.00,
            "last_visit": (datetime.now() - timedelta(days=5)).isoformat(),
            "loyalty_points": 1250
        },
        {
            "name": "Sarah Wilson",
            "email": "sarah.wilson@email.com",
            "phone": "+91-9876543213",
            "address": "321 Elm Street, City, State 12348",
            "customer_type": "regular",
            "total_purchases": 8750.25,
            "last_visit": (datetime.now() - timedelta(days=7)).isoformat(),
            "loyalty_points": 87
        },
        {
            "name": "David Brown",
            "email": "david.brown@email.com",
            "phone": "+91-9876543214",
            "address": "654 Maple Drive, City, State 12349",
            "customer_type": "vip",
            "total_purchases": 32100.80,
            "last_visit": (datetime.now() - timedelta(days=3)).isoformat(),
            "loyalty_points": 321
        }
    ]
    
    return customers


def get_sample_transactions() -> List[Dict[str, Any]]:
    """Generate sample transaction data."""
    base_date = datetime.now() - timedelta(days=30)
    transactions = []
    
    for i in range(50):
        transaction_date = base_date + timedelta(days=random.randint(0, 30))
        
        # Random number of items (1-5)
        num_items = random.randint(1, 5)
        subtotal = 0
        items = []
        
        sample_products = get_sample_products()
        selected_products = random.sample(sample_products, min(num_items, len(sample_products)))
        
        for product in selected_products:
            quantity = random.randint(1, 3)
            unit_price = product['price']
            total_price = unit_price * quantity
            subtotal += total_price
            
            items.append({
                'product_name': product['name'],
                'quantity': quantity,
                'unit_price': unit_price,
                'total_price': total_price
            })
        
        tax_rate = 18.0  # 18% GST
        tax_amount = subtotal * (tax_rate / 100)
        total_amount = subtotal + tax_amount
        
        # Random discount (0-20%)
        discount_rate = random.choice([0, 5, 10, 15, 20])
        discount_amount = total_amount * (discount_rate / 100)
        final_amount = total_amount - discount_amount
        
        transaction = {
            'transaction_number': f"TXN{transaction_date.strftime('%Y%m%d')}{i+1:03d}",
            'transaction_date': transaction_date.isoformat(),
            'customer_name': random.choice(['Walk-in Customer'] + [c['name'] for c in get_sample_customers()]),
            'payment_method': random.choice(['Cash', 'Card', 'Digital Wallet']),
            'subtotal': subtotal,
            'tax_rate': tax_rate,
            'tax_amount': tax_amount,
            'discount_rate': discount_rate,
            'discount_amount': discount_amount,
            'total_amount': final_amount,
            'amount_paid': final_amount + random.uniform(0, 100),  # Sometimes overpaid
            'change_amount': max(0, (final_amount + random.uniform(0, 100)) - final_amount),
            'status': random.choice(['completed', 'completed', 'completed', 'refunded']),  # Mostly completed
            'items': items,
            'cashier': random.choice(['Admin User', 'Staff User']),
            'notes': random.choice(['', 'Customer requested receipt', 'Loyalty points applied', 'Bulk purchase discount'])
        }
        
        transactions.append(transaction)
    
    return transactions


def get_sample_categories() -> List[Dict[str, Any]]:
    """Generate sample category data."""
    categories = []
    
    for i, category_name in enumerate(DEFAULT_CATEGORIES):
        category = {
            'name': category_name,
            'description': f"Products in the {category_name} category",
            'is_active': True,
            'sort_order': i + 1,
            'created_at': datetime.now().isoformat()
        }
        categories.append(category)
    
    return categories


def create_sample_product_images():
    """Create placeholder product images."""
    images_dir = Path("resources/images/products")
    images_dir.mkdir(parents=True, exist_ok=True)
    
    # Create simple colored rectangles as product images
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        products = get_sample_products()
        colors = [
            '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7',
            '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E9'
        ]
        
        for i, product in enumerate(products):
            # Create a simple colored image with product name
            img = Image.new('RGB', (300, 300), color=colors[i % len(colors)])
            draw = ImageDraw.Draw(img)
            
            # Try to use a font, fallback to default if not available
            try:
                font = ImageFont.truetype("arial.ttf", 16)
            except:
                font = ImageFont.load_default()
            
            # Add product name to image
            text = product['name']
            if len(text) > 20:
                text = text[:17] + "..."
            
            # Get text bounding box
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            # Center the text
            x = (300 - text_width) // 2
            y = (300 - text_height) // 2
            
            draw.text((x, y), text, fill='white', font=font)
            
            # Save image
            image_path = images_dir / f"{product['name'].replace(' ', '_').lower()}.png"
            img.save(image_path)
            
        print(f"Created {len(products)} sample product images in {images_dir}")
        
    except ImportError:
        print("PIL (Pillow) not available. Creating text files as image placeholders.")
        # Create text files as placeholders
        for product in get_sample_products():
            placeholder_path = images_dir / f"{product['name'].replace(' ', '_').lower()}.txt"
            with open(placeholder_path, 'w') as f:
                f.write(f"Placeholder for {product['name']} image")


def save_sample_data_to_json():
    """Save all sample data to JSON files for easy loading."""
    data_dir = Path("data/samples")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Save products
    products_file = data_dir / "products.json"
    with open(products_file, 'w', encoding='utf-8') as f:
        json.dump(get_sample_products(), f, indent=2, ensure_ascii=False)
    
    # Save customers
    customers_file = data_dir / "customers.json"
    with open(customers_file, 'w', encoding='utf-8') as f:
        json.dump(get_sample_customers(), f, indent=2, ensure_ascii=False)
    
    # Save transactions
    transactions_file = data_dir / "transactions.json"
    with open(transactions_file, 'w', encoding='utf-8') as f:
        json.dump(get_sample_transactions(), f, indent=2, ensure_ascii=False)
    
    # Save categories
    categories_file = data_dir / "categories.json"
    with open(categories_file, 'w', encoding='utf-8') as f:
        json.dump(get_sample_categories(), f, indent=2, ensure_ascii=False)
    
    print(f"Sample data saved to {data_dir}")


if __name__ == "__main__":
    # Generate sample data when script is run directly
    save_sample_data_to_json()
    create_sample_product_images()
