"""
Database Models

This module contains SQLAlchemy models for the Cash Register Pro application.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class User(Base):
    """User model for authentication and authorization."""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)  # 'admin' or 'staff'
    first_name = Column(String(50))
    last_name = Column(String(50))
    email = Column(String(100))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<User(username='{self.username}', role='{self.role}')>"


class Category(Base):
    """Product category model."""
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    products = relationship("Product", back_populates="category")
    
    def __repr__(self):
        return f"<Category(name='{self.name}')>"


class Unit(Base):
    """Unit of measurement model."""
    __tablename__ = 'units'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    abbreviation = Column(String(10))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    products = relationship("Product", back_populates="unit")
    
    def __repr__(self):
        return f"<Unit(name='{self.name}')>"


class Product(Base):
    """Product model."""
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    short_name = Column(String(100), nullable=False)
    long_name = Column(String(255))
    barcode = Column(String(50), unique=True)
    price = Column(Float, nullable=False)
    cost_price = Column(Float, default=0.0)
    stock_quantity = Column(Integer, default=0)
    min_stock_level = Column(Integer, default=0)
    category_id = Column(Integer, ForeignKey('categories.id'))
    unit_id = Column(Integer, ForeignKey('units.id'))
    image_path = Column(String(255))
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    category = relationship("Category", back_populates="products")
    unit = relationship("Unit", back_populates="products")
    transaction_items = relationship("TransactionItem", back_populates="product")
    
    def __repr__(self):
        return f"<Product(short_name='{self.short_name}', barcode='{self.barcode}')>"


class Customer(Base):
    """Customer model."""
    __tablename__ = 'customers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100))
    phone = Column(String(20))
    address = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    transactions = relationship("Transaction", back_populates="customer")
    
    def __repr__(self):
        return f"<Customer(name='{self.name}')>"


class PaymentMethod(Base):
    """Payment method model."""
    __tablename__ = 'payment_methods'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    is_active = Column(Boolean, default=True)
    is_default = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    transactions = relationship("Transaction", back_populates="payment_method")
    
    def __repr__(self):
        return f"<PaymentMethod(name='{self.name}')>"


class Transaction(Base):
    """Transaction/Sale model."""
    __tablename__ = 'transactions'
    
    id = Column(Integer, primary_key=True)
    transaction_number = Column(String(50), unique=True, nullable=False)
    customer_id = Column(Integer, ForeignKey('customers.id'))
    user_id = Column(Integer, ForeignKey('users.id'))  # Salesperson
    payment_method_id = Column(Integer, ForeignKey('payment_methods.id'))
    subtotal = Column(Float, nullable=False)
    tax_amount = Column(Float, default=0.0)
    discount_amount = Column(Float, default=0.0)
    total_amount = Column(Float, nullable=False)
    amount_paid = Column(Float, nullable=False)
    change_amount = Column(Float, default=0.0)
    status = Column(String(20), default='completed')  # completed, refunded, cancelled
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    customer = relationship("Customer", back_populates="transactions")
    user = relationship("User")
    payment_method = relationship("PaymentMethod", back_populates="transactions")
    items = relationship("TransactionItem", back_populates="transaction", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Transaction(number='{self.transaction_number}', total='{self.total_amount}')>"


class TransactionItem(Base):
    """Transaction item model (individual products in a transaction)."""
    __tablename__ = 'transaction_items'
    
    id = Column(Integer, primary_key=True)
    transaction_id = Column(Integer, ForeignKey('transactions.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    discount_amount = Column(Float, default=0.0)
    total_price = Column(Float, nullable=False)
    
    # Relationships
    transaction = relationship("Transaction", back_populates="items")
    product = relationship("Product", back_populates="transaction_items")
    
    def __repr__(self):
        return f"<TransactionItem(product_id={self.product_id}, quantity={self.quantity})>"


class TaxRate(Base):
    """Tax rate configuration model."""
    __tablename__ = 'tax_rates'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    rate = Column(Float, nullable=False)  # Percentage (e.g., 5.0 for 5%)
    is_active = Column(Boolean, default=True)
    is_default = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<TaxRate(name='{self.name}', rate={self.rate}%)>"


class Currency(Base):
    """Currency model."""
    __tablename__ = 'currencies'
    
    id = Column(Integer, primary_key=True)
    code = Column(String(3), unique=True, nullable=False)  # USD, LKR, etc.
    name = Column(String(50), nullable=False)
    symbol = Column(String(5), nullable=False)
    is_default = Column(Boolean, default=False)
    exchange_rate = Column(Float, default=1.0)  # Rate relative to base currency
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Currency(code='{self.code}', name='{self.name}')>"


class Settings(Base):
    """Application settings model."""
    __tablename__ = 'app_settings'
    
    id = Column(Integer, primary_key=True)
    key = Column(String(100), unique=True, nullable=False)
    value = Column(Text)
    description = Column(Text)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Settings(key='{self.key}', value='{self.value}')>"
