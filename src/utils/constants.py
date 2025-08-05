"""
Constants and Enums

This module defines constants and enumerations used throughout the application.
"""

from enum import Enum


class UserRole(Enum):
    """User role enumeration."""
    ADMIN = "admin"
    STAFF = "staff"


class TransactionStatus(Enum):
    """Transaction status enumeration."""
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


class PaymentMethod(Enum):
    """Payment method enumeration."""
    CASH = "cash"
    CARD = "card"
    MOBILE = "mobile"
    BANK_TRANSFER = "bank_transfer"
    CHECK = "check"


class ProductStatus(Enum):
    """Product status enumeration."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    OUT_OF_STOCK = "out_of_stock"
    DISCONTINUED = "discontinued"


class TaxType(Enum):
    """Tax type enumeration."""
    PERCENTAGE = "percentage"
    FIXED_AMOUNT = "fixed_amount"


class DiscountType(Enum):
    """Discount type enumeration."""
    PERCENTAGE = "percentage"
    FIXED_AMOUNT = "fixed_amount"


class CustomerType(Enum):
    """Customer type enumeration."""
    REGULAR = "regular"
    VIP = "vip"
    WHOLESALE = "wholesale"


class NotificationType(Enum):
    """Notification type enumeration."""
    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"


# Application Constants
APP_NAME = "Cash Register Pro"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Your Company"
APP_DESCRIPTION = "Professional Point of Sale System"

# Database Constants
DATABASE_FILE = "cash_register_pro.db"
BACKUP_FOLDER = "backups"
EXPORT_FOLDER = "exports"
LOGS_FOLDER = "logs"

# UI Constants
WINDOW_MIN_WIDTH = 1200
WINDOW_MIN_HEIGHT = 800
SIDEBAR_WIDTH = 250
HEADER_HEIGHT = 60
FOOTER_HEIGHT = 30

# Colors (Material Design inspired)
COLORS = {
    'primary': '#2196F3',
    'primary_dark': '#1976D2',
    'primary_light': '#BBDEFB',
    'secondary': '#FF9800',
    'secondary_dark': '#F57C00',
    'secondary_light': '#FFE0B2',
    'success': '#4CAF50',
    'warning': '#FF9800',
    'error': '#F44336',
    'info': '#2196F3',
    'background': '#FAFAFA',
    'surface': '#FFFFFF',
    'surface_dark': '#F5F5F5',
    'text_primary': '#212121',
    'text_secondary': '#757575',
    'text_disabled': '#BDBDBD',
    'border': '#E0E0E0',
    'border_dark': '#BDBDBD',
    'shadow': 'rgba(0, 0, 0, 0.1)',
    'overlay': 'rgba(0, 0, 0, 0.5)'
}

# Icons (using Unicode symbols)
ICONS = {
    'home': '🏠',
    'pos': '🛒',
    'products': '📦',
    'customers': '👥',
    'reports': '📊',
    'settings': '⚙️',
    'logout': '🚪',
    'add': '➕',
    'edit': '✏️',
    'delete': '🗑️',
    'save': '💾',
    'cancel': '❌',
    'search': '🔍',
    'filter': '🔽',
    'export': '📤',
    'import': '📥',
    'print': '🖨️',
    'refresh': '🔄',
    'user': '👤',
    'lock': '🔒',
    'unlock': '🔓',
    'eye': '👁️',
    'eye_off': '🙈',
    'calendar': '📅',
    'clock': '🕐',
    'money': '💰',
    'cart': '🛒',
    'receipt': '🧾',
    'barcode': '📊',
    'category': '📁',
    'tag': '🏷️',
    'star': '⭐',
    'heart': '❤️',
    'info': 'ℹ️',
    'warning': '⚠️',
    'error': '❌',
    'success': '✅',
    'question': '❓',
    'exclamation': '❗',
    'arrow_up': '⬆️',
    'arrow_down': '⬇️',
    'arrow_left': '⬅️',
    'arrow_right': '➡️',
    'chevron_up': '🔼',
    'chevron_down': '🔽',
    'chevron_left': '◀️',
    'chevron_right': '▶️',
    'menu': '☰',
    'close': '✖️',
    'check': '✓',
    'plus': '+',
    'minus': '-',
    'multiply': '×',
    'divide': '÷',
    'equals': '=',
    'percent': '%',
    'dollar': '$',
    'euro': '€',
    'pound': '£',
    'yen': '¥',
    'rupee': '₹'
}

# Date/Time Formats
DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M:%S"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
DISPLAY_DATE_FORMAT = "%B %d, %Y"
DISPLAY_TIME_FORMAT = "%I:%M %p"
DISPLAY_DATETIME_FORMAT = "%B %d, %Y at %I:%M %p"

# Number Formats
CURRENCY_SYMBOL = "Rs."
DECIMAL_PLACES = 2
THOUSAND_SEPARATOR = ","

# File Extensions
ALLOWED_IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
ALLOWED_DOCUMENT_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt']
ALLOWED_EXPORT_EXTENSIONS = ['.csv', '.xlsx', '.pdf']

# Validation Rules
MIN_PASSWORD_LENGTH = 6
MAX_USERNAME_LENGTH = 50
MAX_PRODUCT_NAME_LENGTH = 100
MAX_CUSTOMER_NAME_LENGTH = 100
MAX_DESCRIPTION_LENGTH = 500
MAX_FILE_SIZE_MB = 10

# Default Values
DEFAULT_TAX_RATE = 10.0
DEFAULT_DISCOUNT_RATE = 0.0
DEFAULT_CURRENCY = "INR"
DEFAULT_TIMEZONE = "Asia/Kolkata"
DEFAULT_LANGUAGE = "en"
DEFAULT_THEME = "light"

# Session Settings
SESSION_TIMEOUT_MINUTES = 60
MAX_LOGIN_ATTEMPTS = 3
LOGIN_LOCKOUT_MINUTES = 15

# Database Settings
MAX_CONNECTIONS = 10
CONNECTION_TIMEOUT = 30
QUERY_TIMEOUT = 30

# Pagination
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# Cache Settings
CACHE_TIMEOUT_MINUTES = 30
MAX_CACHE_SIZE = 1000

# Logging Settings
LOG_LEVEL = "INFO"
MAX_LOG_FILE_SIZE_MB = 50
MAX_LOG_FILES = 5

# Report Settings
REPORT_DATE_RANGE_DAYS = 30
MAX_REPORT_RECORDS = 10000

# Backup Settings
AUTO_BACKUP_ENABLED = True
BACKUP_RETENTION_DAYS = 30
MAX_BACKUP_FILES = 10

# Export Settings
MAX_EXPORT_RECORDS = 50000
EXPORT_TIMEOUT_MINUTES = 10

# Notification Settings
NOTIFICATION_DURATION_SECONDS = 5
MAX_NOTIFICATIONS = 10

# Print Settings
DEFAULT_PRINTER = None
RECEIPT_WIDTH = 80  # characters
RECEIPT_PAPER_SIZE = "A4"

# Barcode Settings
BARCODE_PREFIX = "CRP"
BARCODE_LENGTH = 13

# Product Image Settings
MAX_IMAGE_WIDTH = 800
MAX_IMAGE_HEIGHT = 600
IMAGE_QUALITY = 85
THUMBNAIL_SIZE = (150, 150)

# Low Stock Settings
LOW_STOCK_THRESHOLD = 10
CRITICAL_STOCK_THRESHOLD = 5

# Categories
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

# Payment Methods
DEFAULT_PAYMENT_METHODS = [
    "Cash",
    "Credit Card",
    "Debit Card",
    "Digital Wallet",
    "Bank Transfer",
    "Check"
]

# Tax Rates (by region/country)
DEFAULT_TAX_RATES = {
    "GST": 18.0,
    "VAT": 20.0,
    "Sales Tax": 8.25,
    "No Tax": 0.0
}

# Currency Symbols
CURRENCY_SYMBOLS = {
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
    "JPY": "¥",
    "INR": "₹",
    "CNY": "¥",
    "CAD": "C$",
    "AUD": "A$",
    "CHF": "CHF",
    "SEK": "kr"
}

# Time Zones
COMMON_TIMEZONES = [
    "UTC",
    "US/Eastern",
    "US/Central",
    "US/Mountain",
    "US/Pacific",
    "Europe/London",
    "Europe/Paris",
    "Europe/Berlin",
    "Asia/Tokyo",
    "Asia/Shanghai",
    "Asia/Kolkata",
    "Australia/Sydney"
]

# Languages
SUPPORTED_LANGUAGES = {
    "en": "English",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
    "it": "Italiano",
    "pt": "Português",
    "ru": "Русский",
    "zh": "中文",
    "ja": "日本語",
    "ko": "한국어",
    "ar": "العربية",
    "hi": "हिन्दी"
}

# Themes
AVAILABLE_THEMES = [
    "light",
    "dark",
    "blue",
    "green",
    "purple",
    "orange"
]

# HTTP Status Codes (for API integration)
HTTP_STATUS = {
    'OK': 200,
    'CREATED': 201,
    'NO_CONTENT': 204,
    'BAD_REQUEST': 400,
    'UNAUTHORIZED': 401,
    'FORBIDDEN': 403,
    'NOT_FOUND': 404,
    'METHOD_NOT_ALLOWED': 405,
    'CONFLICT': 409,
    'INTERNAL_SERVER_ERROR': 500,
    'SERVICE_UNAVAILABLE': 503
}

# Regular Expressions
REGEX_PATTERNS = {
    'email': r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    'phone': r'^\+?[\d\s\-\(\)]{10,15}$',
    'username': r'^[a-zA-Z0-9_]{3,20}$',
    'product_code': r'^[A-Z0-9]{3,20}$',
    'barcode': r'^[0-9]{8,15}$',
    'postal_code': r'^[0-9]{5,10}$',
    'credit_card': r'^[0-9]{13,19}$',
    'cvv': r'^[0-9]{3,4}$'
}
