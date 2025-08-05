"""
Database Manager

This module handles database connection, initialization, and operations.
"""

import logging
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from typing import Optional
import bcrypt

from config.settings import Settings
from models import Base, User, Category, Unit, Product, Customer, PaymentMethod, TaxRate, Currency


class DatabaseManager:
    """Manages database connection and operations."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.engine = None
        self.SessionLocal = None
        self._setup_database()
    
    def _setup_database(self):
        """Set up database engine and session factory."""
        database_url = Settings.get_database_url()
        
        # SQLite specific configuration
        self.engine = create_engine(
            database_url,
            poolclass=StaticPool,
            connect_args={
                "check_same_thread": False,
                "timeout": 20
            },
            echo=False  # Set to True for SQL debugging
        )
        
        # Enable foreign keys for SQLite
        @event.listens_for(self.engine, "connect")
        def set_sqlite_pragma(dbapi_connection, connection_record):
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()
        
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self.logger.info(f"Database engine created: {database_url}")
    
    def get_session(self) -> Session:
        """Get a new database session."""
        return self.SessionLocal()
    
    def initialize_database(self):
        """Initialize database tables and default data."""
        try:
            # Create all tables
            Base.metadata.create_all(bind=self.engine)
            self.logger.info("Database tables created successfully")
            
            # Create default data
            self._create_default_data()
            self.logger.info("Database initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize database: {e}")
            raise
    
    def _create_default_data(self):
        """Create default data if it doesn't exist."""
        session = self.get_session()
        try:
            # Create default users if they don't exist
            self._create_default_users(session)
            
            # Create default categories
            self._create_default_categories(session)
            
            # Create default units
            self._create_default_units(session)
            
            # Create default payment methods
            self._create_default_payment_methods(session)
            
            # Create default currency
            self._create_default_currency(session)
            
            # Create default tax rate
            self._create_default_tax_rate(session)
            
            # Create default customer
            self._create_default_customer(session)
            
            session.commit()
            self.logger.info("Default data created successfully")
            
        except Exception as e:
            session.rollback()
            self.logger.error(f"Failed to create default data: {e}")
            raise
        finally:
            session.close()
    
    def _create_default_users(self, session: Session):
        """Create default admin and staff users."""
        # Check if admin user exists
        admin_user = session.query(User).filter_by(username='admin').first()
        if not admin_user:
            # Hash default password
            password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt(rounds=Settings.BCRYPT_ROUNDS))
            
            admin_user = User(
                username='admin',
                password_hash=password_hash.decode('utf-8'),
                role='admin',
                first_name='System',
                last_name='Administrator',
                email='admin@cashregisterpro.com'
            )
            session.add(admin_user)
            self.logger.info("Default admin user created")
        
        # Check if staff user exists
        staff_user = session.query(User).filter_by(username='staff').first()
        if not staff_user:
            # Hash default password
            password_hash = bcrypt.hashpw('staff123'.encode('utf-8'), bcrypt.gensalt(rounds=Settings.BCRYPT_ROUNDS))
            
            staff_user = User(
                username='staff',
                password_hash=password_hash.decode('utf-8'),
                role='staff',
                first_name='Staff',
                last_name='User',
                email='staff@cashregisterpro.com'
            )
            session.add(staff_user)
            self.logger.info("Default staff user created")
    
    def _create_default_categories(self, session: Session):
        """Create default product categories."""
        for category_name in Settings.DEFAULT_CATEGORIES:
            existing = session.query(Category).filter_by(name=category_name).first()
            if not existing:
                category = Category(name=category_name)
                session.add(category)
        self.logger.info("Default categories created")
    
    def _create_default_units(self, session: Session):
        """Create default units."""
        for unit_name in Settings.DEFAULT_UNITS:
            existing = session.query(Unit).filter_by(name=unit_name).first()
            if not existing:
                unit = Unit(name=unit_name, abbreviation=unit_name[:3])
                session.add(unit)
        self.logger.info("Default units created")
    
    def _create_default_payment_methods(self, session: Session):
        """Create default payment methods."""
        for i, method_name in enumerate(Settings.DEFAULT_PAYMENT_METHODS):
            existing = session.query(PaymentMethod).filter_by(name=method_name).first()
            if not existing:
                payment_method = PaymentMethod(
                    name=method_name,
                    is_default=(i == 0)  # First method is default
                )
                session.add(payment_method)
        self.logger.info("Default payment methods created")
    
    def _create_default_currency(self, session: Session):
        """Create default currency."""
        existing = session.query(Currency).filter_by(code=Settings.DEFAULT_CURRENCY).first()
        if not existing:
            currency = Currency(
                code=Settings.DEFAULT_CURRENCY,
                name="Sri Lankan Rupee",
                symbol="Rs.",
                is_default=True
            )
            session.add(currency)
            self.logger.info("Default currency created")
    
    def _create_default_tax_rate(self, session: Session):
        """Create default tax rate."""
        existing = session.query(TaxRate).filter_by(name="Default").first()
        if not existing:
            tax_rate = TaxRate(
                name="Default",
                rate=Settings.DEFAULT_TAX_RATE * 100,  # Convert to percentage
                is_default=True
            )
            session.add(tax_rate)
            self.logger.info("Default tax rate created")
    
    def _create_default_customer(self, session: Session):
        """Create default walk-in customer."""
        existing = session.query(Customer).filter_by(name="Walk-in Customer").first()
        if not existing:
            customer = Customer(
                name="Walk-in Customer",
                email="",
                phone="",
                address=""
            )
            session.add(customer)
            self.logger.info("Default customer created")
    
    def backup_database(self, backup_path: str) -> bool:
        """Create a backup of the database."""
        try:
            import shutil
            shutil.copy2(Settings.DATABASE_PATH, backup_path)
            self.logger.info(f"Database backed up to: {backup_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to backup database: {e}")
            return False
    
    def restore_database(self, backup_path: str) -> bool:
        """Restore database from backup."""
        try:
            import shutil
            shutil.copy2(backup_path, Settings.DATABASE_PATH)
            self.logger.info(f"Database restored from: {backup_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to restore database: {e}")
            return False
