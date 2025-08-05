"""
Sample Data Integration for POS Widget

This module integrates sample data with the existing POS widget structure.
"""

import sys
import os
from typing import List, Dict, Any, Optional

# Add project root to path
project_root = os.path.join(os.path.dirname(__file__), '..', '..', '..')
sys.path.append(project_root)

# Sample product data for demonstration
SAMPLE_PRODUCTS = [
    # Electronics - High Value Items
    {
        "id": 1, "name": "iPhone 15 Pro Max", "category": "Electronics", 
        "price": 159900.00, "cost": 130000.00, "stock_quantity": 12, "min_stock_level": 3,
        "barcode": "0194253777489", "description": "Apple's latest flagship smartphone with titanium design",
        "is_active": True, "image_url": None
    },
    {
        "id": 2, "name": "Samsung Galaxy S24 Ultra", "category": "Electronics",
        "price": 144999.00, "cost": 120000.00, "stock_quantity": 18, "min_stock_level": 5,
        "barcode": "8801643914158", "description": "Premium Samsung smartphone with S Pen",
        "is_active": True, "image_url": None
    },
    {
        "id": 3, "name": "MacBook Air M3", "category": "Electronics",
        "price": 134999.00, "cost": 110000.00, "stock_quantity": 8, "min_stock_level": 2,
        "barcode": "1945376842901", "description": "Apple's latest lightweight laptop",
        "is_active": True, "image_url": None
    },
    {
        "id": 4, "name": "Dell XPS 13 Plus", "category": "Electronics",
        "price": 125000.00, "cost": 100000.00, "stock_quantity": 6, "min_stock_level": 2,
        "barcode": "8806088880112", "description": "Ultra-portable premium laptop",
        "is_active": True, "image_url": None
    },
    {
        "id": 5, "name": "Sony WH-1000XM5", "category": "Electronics",
        "price": 34990.00, "cost": 25000.00, "stock_quantity": 25, "min_stock_level": 8,
        "barcode": "4548736140844", "description": "Industry-leading noise canceling headphones",
        "is_active": True, "image_url": None
    },
    {
        "id": 6, "name": "Apple Watch Series 9", "category": "Electronics",
        "price": 46900.00, "cost": 35000.00, "stock_quantity": 15, "min_stock_level": 5,
        "barcode": "1946284957301", "description": "Advanced fitness and health tracking",
        "is_active": True, "image_url": None
    },
    {
        "id": 7, "name": "iPad Pro 12.9-inch", "category": "Electronics",
        "price": 109900.00, "cost": 85000.00, "stock_quantity": 10, "min_stock_level": 3,
        "barcode": "1947395028461", "description": "Professional tablet with M2 chip",
        "is_active": True, "image_url": None
    },
    {
        "id": 8, "name": "Samsung 65\" QLED TV", "category": "Electronics",
        "price": 184999.00, "cost": 150000.00, "stock_quantity": 4, "min_stock_level": 1,
        "barcode": "8801643719284", "description": "4K Smart TV with Quantum Dot technology",
        "is_active": True, "image_url": None
    },

    # Clothing & Fashion
    {
        "id": 9, "name": "Nike Air Jordan 1", "category": "Clothing",
        "price": 18999.00, "cost": 12000.00, "stock_quantity": 35, "min_stock_level": 10,
        "barcode": "0196149101620", "description": "Classic basketball sneakers",
        "is_active": True, "image_url": None
    },
    {
        "id": 10, "name": "Adidas Ultraboost 23", "category": "Clothing",
        "price": 16999.00, "cost": 11000.00, "stock_quantity": 42, "min_stock_level": 15,
        "barcode": "4059322458446", "description": "Premium running shoes with Boost technology",
        "is_active": True, "image_url": None
    },
    {
        "id": 11, "name": "Levi's 501 Original Jeans", "category": "Clothing",
        "price": 5999.00, "cost": 3500.00, "stock_quantity": 68, "min_stock_level": 20,
        "barcode": "5400537009799", "description": "Iconic straight-fit denim jeans",
        "is_active": True, "image_url": None
    },
    {
        "id": 12, "name": "Ralph Lauren Polo Shirt", "category": "Clothing",
        "price": 4499.00, "cost": 2800.00, "stock_quantity": 55, "min_stock_level": 18,
        "barcode": "3614273847291", "description": "Classic cotton polo with embroidered logo",
        "is_active": True, "image_url": None
    },
    {
        "id": 13, "name": "H&M Casual T-Shirt", "category": "Clothing",
        "price": 799.00, "cost": 400.00, "stock_quantity": 120, "min_stock_level": 40,
        "barcode": "4059322458000", "description": "Comfortable cotton t-shirt",
        "is_active": True, "image_url": None
    },
    {
        "id": 14, "name": "Zara Leather Jacket", "category": "Clothing",
        "price": 12999.00, "cost": 8000.00, "stock_quantity": 15, "min_stock_level": 5,
        "barcode": "8434511829476", "description": "Premium genuine leather jacket",
        "is_active": True, "image_url": None
    },

    # Food & Beverages
    {
        "id": 15, "name": "Coca Cola 500ml", "category": "Food & Beverages",
        "price": 45.00, "cost": 28.00, "stock_quantity": 250, "min_stock_level": 50,
        "barcode": "8901030837302", "description": "Classic cola soft drink",
        "is_active": True, "image_url": None
    },
    {
        "id": 16, "name": "Pepsi 500ml", "category": "Food & Beverages",
        "price": 42.00, "cost": 26.00, "stock_quantity": 230, "min_stock_level": 50,
        "barcode": "8901030881001", "description": "Refreshing cola beverage",
        "is_active": True, "image_url": None
    },
    {
        "id": 17, "name": "Red Bull Energy Drink", "category": "Food & Beverages",
        "price": 175.00, "cost": 120.00, "stock_quantity": 80, "min_stock_level": 20,
        "barcode": "9002490100056", "description": "Energy drink with caffeine and taurine",
        "is_active": True, "image_url": None
    },
    {
        "id": 18, "name": "Lay's Classic Chips", "category": "Food & Beverages",
        "price": 25.00, "cost": 15.00, "stock_quantity": 180, "min_stock_level": 40,
        "barcode": "8901030881767", "description": "Crispy potato chips with classic salt flavor",
        "is_active": True, "image_url": None
    },
    {
        "id": 19, "name": "Oreo Cookies", "category": "Food & Beverages",
        "price": 35.00, "cost": 22.00, "stock_quantity": 150, "min_stock_level": 30,
        "barcode": "7622210951359", "description": "Chocolate sandwich cookies with cream filling",
        "is_active": True, "image_url": None
    },
    {
        "id": 20, "name": "Nescafe Gold Coffee", "category": "Food & Beverages",
        "price": 899.00, "cost": 650.00, "stock_quantity": 45, "min_stock_level": 12,
        "barcode": "7613036932189", "description": "Premium instant coffee",
        "is_active": True, "image_url": None
    },

    # Books & Stationery
    {
        "id": 21, "name": "Harry Potter Complete Set", "category": "Books",
        "price": 3999.00, "cost": 2800.00, "stock_quantity": 25, "min_stock_level": 5,
        "barcode": "9780439708180", "description": "Complete 7-book series by J.K. Rowling",
        "is_active": True, "image_url": None
    },
    {
        "id": 22, "name": "The Alchemist", "category": "Books",
        "price": 399.00, "cost": 250.00, "stock_quantity": 45, "min_stock_level": 10,
        "barcode": "9780062315007", "description": "International bestseller by Paulo Coelho",
        "is_active": True, "image_url": None
    },
    {
        "id": 23, "name": "Atomic Habits", "category": "Books",
        "price": 599.00, "cost": 380.00, "stock_quantity": 32, "min_stock_level": 8,
        "barcode": "9780735211292", "description": "Life-changing guide to building good habits",
        "is_active": True, "image_url": None
    },
    {
        "id": 24, "name": "Moleskine Notebook", "category": "Books",
        "price": 1299.00, "cost": 850.00, "stock_quantity": 38, "min_stock_level": 10,
        "barcode": "8058647628233", "description": "Premium hardcover ruled notebook",
        "is_active": True, "image_url": None
    },

    # Sports & Recreation
    {
        "id": 25, "name": "Wilson Pro Tennis Racket", "category": "Sports",
        "price": 12999.00, "cost": 8500.00, "stock_quantity": 18, "min_stock_level": 4,
        "barcode": "0887768638917", "description": "Professional tennis racket for tournaments",
        "is_active": True, "image_url": None
    },
    {
        "id": 26, "name": "FIFA Official Football", "category": "Sports",
        "price": 2499.00, "cost": 1600.00, "stock_quantity": 30, "min_stock_level": 8,
        "barcode": "8906022333058", "description": "Official size 5 football for professional play",
        "is_active": True, "image_url": None
    },
    {
        "id": 27, "name": "Yoga Mat Premium", "category": "Sports",
        "price": 1899.00, "cost": 1200.00, "stock_quantity": 25, "min_stock_level": 8,
        "barcode": "8906022334001", "description": "Non-slip yoga mat with extra cushioning",
        "is_active": True, "image_url": None
    },
    {
        "id": 28, "name": "Dumbbell Set 20kg", "category": "Sports",
        "price": 4999.00, "cost": 3200.00, "stock_quantity": 15, "min_stock_level": 5,
        "barcode": "8906022335002", "description": "Adjustable dumbbell set for home workout",
        "is_active": True, "image_url": None
    },

    # Home & Garden
    {
        "id": 29, "name": "Philips Air Fryer", "category": "Home & Garden",
        "price": 8999.00, "cost": 6500.00, "stock_quantity": 22, "min_stock_level": 6,
        "barcode": "8710103879541", "description": "Healthy cooking with rapid air technology",
        "is_active": True, "image_url": None
    },
    {
        "id": 30, "name": "Dyson V15 Vacuum", "category": "Home & Garden",
        "price": 54999.00, "cost": 42000.00, "stock_quantity": 8, "min_stock_level": 2,
        "barcode": "5025155058213", "description": "Cordless vacuum with laser dust detection",
        "is_active": True, "image_url": None
    },
    {
        "id": 31, "name": "IKEA Desk Lamp", "category": "Home & Garden",
        "price": 1299.00, "cost": 800.00, "stock_quantity": 35, "min_stock_level": 10,
        "barcode": "5060461510213", "description": "Modern LED desk lamp with adjustable arm",
        "is_active": True, "image_url": None
    },
    {
        "id": 32, "name": "Indoor Plant Set", "category": "Home & Garden",
        "price": 2999.00, "cost": 1800.00, "stock_quantity": 20, "min_stock_level": 6,
        "barcode": "8901030123789", "description": "Collection of 5 air-purifying plants with pots",
        "is_active": True, "image_url": None
    },

    # Health & Beauty
    {
        "id": 33, "name": "L'Oreal Face Serum", "category": "Health & Beauty",
        "price": 1299.00, "cost": 850.00, "stock_quantity": 40, "min_stock_level": 12,
        "barcode": "3600523621309", "description": "Anti-aging serum with hyaluronic acid",
        "is_active": True, "image_url": None
    },
    {
        "id": 34, "name": "Nivea Body Lotion", "category": "Health & Beauty",
        "price": 399.00, "cost": 250.00, "stock_quantity": 65, "min_stock_level": 20,
        "barcode": "4005900630919", "description": "Moisturizing body lotion for all skin types",
        "is_active": True, "image_url": None
    },
    {
        "id": 35, "name": "Oral-B Electric Toothbrush", "category": "Health & Beauty",
        "price": 3999.00, "cost": 2800.00, "stock_quantity": 18, "min_stock_level": 5,
        "barcode": "3014260243913", "description": "Rechargeable electric toothbrush with timer",
        "is_active": True, "image_url": None
    }
]

SAMPLE_CUSTOMERS = [
    {
        "id": 1, "name": "John Doe", "email": "john.doe@email.com", 
        "phone": "+91-9876543210", "address": "123 Main Street, City",
        "customer_type": "regular", "loyalty_points": 154
    },
    {
        "id": 2, "name": "Jane Smith", "email": "jane.smith@email.com",
        "phone": "+91-9876543211", "address": "456 Oak Avenue, City",
        "customer_type": "vip", "loyalty_points": 456
    },
    {
        "id": 3, "name": "Mike Johnson", "email": "mike.johnson@email.com",
        "phone": "+91-9876543212", "address": "789 Pine Road, City",
        "customer_type": "wholesale", "loyalty_points": 1250
    },
    {
        "id": 4, "name": "Sarah Wilson", "email": "sarah.wilson@email.com",
        "phone": "+91-9876543213", "address": "321 Elm Street, City",
        "customer_type": "regular", "loyalty_points": 87
    },
    {
        "id": 5, "name": "David Brown", "email": "david.brown@email.com",
        "phone": "+91-9876543214", "address": "654 Maple Drive, City",
        "customer_type": "vip", "loyalty_points": 321
    }
]


def get_sample_products() -> List[Dict[str, Any]]:
    """Get sample products data."""
    return SAMPLE_PRODUCTS


def get_sample_customers() -> List[Dict[str, Any]]:
    """Get sample customers data."""
    return SAMPLE_CUSTOMERS


def get_categories() -> List[str]:
    """Get unique categories from sample products."""
    categories = set()
    for product in SAMPLE_PRODUCTS:
        categories.add(product['category'])
    return sorted(list(categories))


def get_products_by_category(category: str) -> List[Dict[str, Any]]:
    """Get products filtered by category."""
    if category == "All Categories":
        return SAMPLE_PRODUCTS
    return [p for p in SAMPLE_PRODUCTS if p['category'] == category]


def search_products(query: str) -> List[Dict[str, Any]]:
    """Search products by name or description."""
    query = query.lower()
    results = []
    for product in SAMPLE_PRODUCTS:
        if (query in product['name'].lower() or 
            query in product.get('description', '').lower() or
            query in product['category'].lower()):
            results.append(product)
    return results


def get_product_by_id(product_id: int) -> Optional[Dict[str, Any]]:
    """Get a product by its ID."""
    for product in SAMPLE_PRODUCTS:
        if product['id'] == product_id:
            return product
    return None


def get_product_by_barcode(barcode: str) -> Optional[Dict[str, Any]]:
    """Get a product by its barcode."""
    for product in SAMPLE_PRODUCTS:
        if product['barcode'] == barcode:
            return product
    return None


def format_currency(amount: float) -> str:
    """Format amount as currency."""
    return f"Rs. {amount:,.2f}"


def check_stock_availability(product_id: int, requested_qty: int) -> bool:
    """Check if enough stock is available."""
    product = get_product_by_id(product_id)
    if product:
        return product['stock_quantity'] >= requested_qty
    return False


def get_low_stock_products(threshold: int = None) -> List[Dict[str, Any]]:
    """Get products with low stock."""
    low_stock = []
    for product in SAMPLE_PRODUCTS:
        min_level = threshold or product.get('min_stock_level', 10)
        if product['stock_quantity'] <= min_level:
            low_stock.append(product)
    return low_stock


# Product icons/emojis for display
PRODUCT_ICONS = {
    "Electronics": "📱",
    "Clothing": "👕",
    "Food & Beverages": "🥤",
    "Books": "📚",
    "Sports": "⚽",
    "Home & Garden": "🏠",
    "Health & Beauty": "💄",
    "Toys & Games": "🎮",
    "Automotive": "🚗",
    "Other": "📦"
}


def get_category_icon(category: str) -> str:
    """Get icon for category."""
    return PRODUCT_ICONS.get(category, "📦")


def get_product_icon(product: Dict[str, Any]) -> str:
    """Get icon for product based on category."""
    return get_category_icon(product.get('category', 'Other'))


# Sample transaction data for demonstration
def create_sample_transaction(cart_items: List[Dict[str, Any]], 
                            customer_id: int = None,
                            payment_method: str = "Cash") -> Dict[str, Any]:
    """Create a sample transaction from cart items."""
    from datetime import datetime
    import random
    
    # Calculate totals
    subtotal = sum(item['price'] * item['quantity'] for item in cart_items)
    tax_rate = 0.18  # 18% GST
    tax_amount = subtotal * tax_rate
    total = subtotal + tax_amount
    
    # Generate transaction data
    transaction = {
        'id': random.randint(10000, 99999),
        'transaction_number': f"TXN{datetime.now().strftime('%Y%m%d%H%M%S')}",
        'date': datetime.now().isoformat(),
        'customer_id': customer_id,
        'items': cart_items,
        'subtotal': subtotal,
        'tax_rate': tax_rate,
        'tax_amount': tax_amount,
        'discount_amount': 0,
        'total_amount': total,
        'payment_method': payment_method,
        'status': 'completed',
        'cashier': 'Demo User'
    }
    
    return transaction


if __name__ == "__main__":
    # Test the sample data functions
    print("Sample Products:")
    for product in get_sample_products()[:5]:
        print(f"- {product['name']}: {format_currency(product['price'])}")
    
    print(f"\nCategories: {get_categories()}")
    
    print(f"\nLow Stock Products: {len(get_low_stock_products())}")
    
    print("\nSample Search (Samsung):")
    results = search_products("Samsung")
    for product in results:
        print(f"- {product['name']}")
