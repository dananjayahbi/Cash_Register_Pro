# 🏪 Cash Register Pro

A modern, production-grade Point of Sale (POS) desktop application built with PyQt5. Features a complete cash register system with inventory management, customer tracking, sales reporting, and role-based access control.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.7%2B-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15.9-green.svg)
![Status](https://img.shields.io/badge/status-Production%20Ready-brightgreen.svg)

## ✨ Key Features

### 🔐 Authentication & Security
- **Role-based Access Control**: Admin and Staff user roles with different permissions
- **Secure Login System**: Password hashing with bcrypt encryption
- **Session Management**: Automatic session timeout and secure user sessions
- **Demo Mode**: Quick access with pre-configured demo accounts

### 🛒 Point of Sale System
- **Product Grid Display**: Visual product cards with images, prices, and stock levels
- **Smart Cart Management**: Add, remove, and modify items with real-time calculations
- **Multiple Payment Methods**: Cash, Card, Digital Wallet, Bank Transfer support
- **Tax Calculations**: Automatic tax computation (18% GST default)
- **Transaction Processing**: Complete checkout workflow with receipt generation

### 📊 Business Management
- **Inventory Tracking**: Real-time stock levels with low-stock alerts
- **Customer Management**: Customer profiles with purchase history and loyalty points
- **Sales Analytics**: Comprehensive reports and business insights
- **Category Management**: Organize products by categories with filtering
- **Barcode Support**: Product identification via barcode scanning

### 🎨 Modern Interface
- **Responsive Design**: Clean, modern interface with intuitive navigation
- **Theme Support**: Professional styling with consistent visual elements
- **Dashboard**: Quick overview of key business metrics
- **Search & Filter**: Fast product search and category filtering
- **Real-time Updates**: Live inventory and sales data synchronization

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Clone the repository
git clone https://github.com/yourusername/Cash_Register_Pro.git
cd Cash_Register_Pro

# Run the automated launcher
python launch.py
```

The launcher will:
- ✅ Check Python compatibility
- 📦 Install all dependencies automatically
- 📁 Set up required directories
- 📊 Generate sample data for testing
- 🚀 Launch the application

### Option 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set up directories
mkdir -p resources/images/products data/samples logs backups exports

# Generate sample data
python data/sample_data.py

# Run the application
python main.py
```

## 🔑 Demo Login Credentials

### Admin Access (Full Features)
- **Username**: `admin`
- **Password**: `admin123`
- **Quick Login**: Click "Demo Admin" button

### Staff Access (Limited Features)
- **Username**: `staff`
- **Password**: `staff123`
- **Quick Login**: Click "Demo Staff" button

## 🛠️ System Requirements

- **Python**: 3.7 or higher
- **Operating System**: Windows, macOS, or Linux
- **Memory**: Minimum 4GB RAM
- **Storage**: 100MB free space
- **Display**: 1200x800 minimum resolution

## 📦 Dependencies

### Core Dependencies
- **PyQt5** (5.15.9): GUI framework for desktop interface
- **SQLAlchemy** (2.0.23): Database ORM for data management
- **bcrypt** (4.1.2): Password hashing and security

### Optional Dependencies
- **Pillow** (10.1.0): Image processing for product photos
- **matplotlib** (3.8.2): Charts and analytics visualization
- **reportlab** (4.0.7): PDF report generation

## 📁 Project Structure

```
Cash_Register_Pro/
├── main.py                      # Application entry point
├── launch.py                    # Automated setup and launcher
├── requirements.txt             # Project dependencies
├── settings.py                  # Configuration settings
│
├── src/                         # Source code
│   ├── ui/                      # User interface components
│   │   ├── windows/            # Main application windows
│   │   │   ├── login_window.py    # Authentication interface
│   │   │   └── main_window.py     # Primary application window
│   │   └── components/         # Reusable UI widgets
│   │       ├── pos_widget.py      # Point of sale interface
│   │       ├── settings_widget.py # Settings management
│   │       ├── reports_widget.py  # Analytics and reports
│   │       └── charts_widget.py   # Data visualization
│   │
│   ├── models/                 # Database models
│   │   └── __init__.py         # SQLAlchemy entity definitions
│   │
│   ├── database/              # Database management
│   │   └── database_manager.py # Database operations
│   │
│   └── utils/                 # Utility functions
│       ├── constants.py       # Application constants
│       └── helpers.py         # Helper functions
│
├── data/                      # Data and samples
│   └── sample_data.py         # Sample data generation
│
├── resources/                 # Static resources
│   ├── styles/               # QSS stylesheets
│   │   └── main_style.qss    # Application styling
│   └── images/               # Application images
│       └── products/         # Product images
│
├── docs/                     # Documentation
├── tests/                    # Unit tests
├── scripts/                  # Utility scripts
├── logs/                     # Application logs
├── backups/                  # Database backups
└── exports/                  # Data exports
```

## 🎯 Core Features Deep Dive

### Point of Sale Interface
- **Product Grid**: Visual display of available products with stock levels
- **Shopping Cart**: Dynamic cart with quantity adjustments and real-time totals
- **Payment Processing**: Support for multiple payment methods with change calculation
- **Receipt Generation**: Professional receipts with transaction details
- **Customer Selection**: Associate sales with specific customers

### Inventory Management
- **Stock Tracking**: Real-time inventory levels with automatic updates
- **Low Stock Alerts**: Visual warnings for products below minimum thresholds
- **Product Categories**: Organized product catalog with category filtering
- **Barcode Integration**: Quick product lookup via barcode scanning
- **Bulk Operations**: Mass updates and imports for large inventories

### Customer Relationship Management
- **Customer Profiles**: Detailed customer information and purchase history
- **Loyalty Programs**: Point-based rewards system for repeat customers
- **Customer Types**: Regular, VIP, and Wholesale customer classifications
- **Purchase Analytics**: Track customer buying patterns and preferences

### Business Analytics
- **Sales Reports**: Daily, weekly, monthly sales summaries
- **Product Performance**: Best-selling items and category analysis
- **Revenue Tracking**: Income analysis with tax and discount breakdowns
- **Export Capabilities**: CSV and PDF export for external analysis

### Settings Management
- **Tax Configuration**: Customizable tax rates and calculation methods
- **Payment Methods**: Configure accepted payment options
- **User Management**: Add, edit, and manage system users
- **System Preferences**: Application themes, currency, and regional settings
- **Backup & Restore**: Database backup and restoration capabilities

## 🔧 Configuration

### Database Settings
The application uses SQLite by default for simplicity, but can be configured for other databases:

```python
# In settings.py
DATABASE_URL = "sqlite:///cash_register_pro.db"
# Or for PostgreSQL:
# DATABASE_URL = "postgresql://user:password@localhost/cash_register_pro"
```

### Application Settings
Key configuration options:

```python
# Currency and regional settings
CURRENCY_SYMBOL = "Rs."
TAX_RATE = 18.0  # 18% GST
DATE_FORMAT = "%Y-%m-%d"

# Security settings
SESSION_TIMEOUT = 60  # minutes
MAX_LOGIN_ATTEMPTS = 3

# UI settings
THEME = "light"
WINDOW_SIZE = (1200, 800)
```

## 🧪 Testing

### Sample Data
The application includes comprehensive sample data:
- **16 Sample Products** across 6 categories
- **5 Sample Customers** with different types
- **50 Sample Transactions** for reporting tests
- **Product Images** (generated automatically)

### Running Tests
```bash
# Run unit tests
python -m pytest tests/

# Run specific test module
python -m pytest tests/test_pos_widget.py

# Run with coverage
python -m pytest --cov=src tests/
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes with tests
4. Submit a pull request

### Code Style
- Follow PEP 8 Python style guidelines
- Use type hints where appropriate
- Add docstrings to all functions and classes
- Write unit tests for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support & Troubleshooting

### Common Issues

**PyQt5 Installation Problems:**
```bash
# Windows
pip install PyQt5==5.15.9 --no-cache-dir

# macOS
brew install qt5
pip install PyQt5==5.15.9

# Linux (Ubuntu/Debian)
sudo apt-get install python3-pyqt5
pip install PyQt5==5.15.9
```

**Database Connection Issues:**
- Check that the `data/` directory is writable
- Ensure SQLite is available in your Python installation
- Try deleting `cash_register_pro.db` to recreate the database

**Missing Dependencies:**
```bash
# Reinstall all dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt --upgrade
```

### Getting Help
- 📧 Email: support@cashregisterpro.com
- 💬 Discord: [Join our community](https://discord.gg/cashregisterpro)
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/Cash_Register_Pro/issues)
- 📖 Wiki: [Documentation Wiki](https://github.com/yourusername/Cash_Register_Pro/wiki)

## 🔄 Changelog

### Version 1.0.0 (Current)
- ✅ Complete POS system with cart management
- ✅ User authentication with role-based access
- ✅ Product catalog with category filtering
- ✅ Customer management system
- ✅ Basic reporting and analytics
- ✅ Settings management interface
- ✅ Sample data for testing
- ✅ Professional UI with modern styling

### Upcoming Features (v1.1.0)
- 🔄 Advanced reporting with charts
- 🔄 Barcode scanner integration
- 🔄 Multi-location support
- 🔄 Advanced inventory management
- 🔄 Email receipt system
- 🔄 Data export improvements

## 🙏 Acknowledgments

- **PyQt5 Community** for the excellent GUI framework
- **SQLAlchemy Team** for the robust ORM system
- **Material Design** for UI/UX inspiration
- **Open Source Community** for countless tools and libraries

---

**Built with ❤️ for small businesses worldwide**

*Cash Register Pro - Making retail management simple and efficient*
