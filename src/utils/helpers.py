"""
Utility Functions

This module contains utility functions used throughout the application.
"""

import logging
import os
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import hashlib


def format_currency(amount: float, currency_symbol: str = "Rs.") -> str:
    """Format a number as currency."""
    return f"{currency_symbol} {amount:,.2f}"


def format_date(date_obj: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Format a datetime object as a string."""
    return date_obj.strftime(format_str)


def generate_transaction_number() -> str:
    """Generate a unique transaction number."""
    now = datetime.now()
    timestamp = now.strftime("%Y%m%d%H%M%S")
    return f"TXN{timestamp}"


def generate_barcode(product_name: str, product_id: int) -> str:
    """Generate a barcode for a product."""
    # Simple barcode generation using hash
    combined = f"{product_name}_{product_id}_{datetime.now().isoformat()}"
    hash_object = hashlib.md5(combined.encode())
    return hash_object.hexdigest()[:13].upper()


def validate_email(email: str) -> bool:
    """Validate an email address."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone: str) -> bool:
    """Validate a phone number."""
    import re
    # Basic phone validation (adjust regex as needed for your region)
    pattern = r'^\+?[\d\s\-\(\)]{10,15}$'
    return re.match(pattern, phone) is not None


def calculate_tax(amount: float, tax_rate: float) -> float:
    """Calculate tax amount."""
    return amount * (tax_rate / 100)


def calculate_discount(amount: float, discount_rate: float) -> float:
    """Calculate discount amount."""
    return amount * (discount_rate / 100)


def sanitize_filename(filename: str) -> str:
    """Sanitize a filename for safe storage."""
    import re
    # Remove invalid characters
    sanitized = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Limit length
    return sanitized[:255]


def ensure_directory_exists(directory_path: Path) -> bool:
    """Ensure a directory exists, create if it doesn't."""
    try:
        directory_path.mkdir(parents=True, exist_ok=True)
        return True
    except Exception as e:
        logging.error(f"Failed to create directory {directory_path}: {e}")
        return False


def get_file_size_mb(file_path: Path) -> float:
    """Get file size in megabytes."""
    try:
        size_bytes = file_path.stat().st_size
        return size_bytes / (1024 * 1024)
    except Exception:
        return 0.0


def backup_file(source_path: Path, backup_dir: Path) -> Optional[Path]:
    """Create a backup copy of a file."""
    try:
        ensure_directory_exists(backup_dir)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"{source_path.stem}_{timestamp}{source_path.suffix}"
        backup_path = backup_dir / backup_filename
        
        import shutil
        shutil.copy2(source_path, backup_path)
        return backup_path
    except Exception as e:
        logging.error(f"Failed to backup file {source_path}: {e}")
        return None


def parse_csv_row(row: str, delimiter: str = ",") -> list:
    """Parse a CSV row into a list of values."""
    import csv
    import io
    
    reader = csv.reader(io.StringIO(row), delimiter=delimiter)
    return next(reader, [])


def export_to_csv(data: list, headers: list, file_path: Path) -> bool:
    """Export data to CSV file."""
    try:
        import csv
        with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(headers)
            writer.writerows(data)
        return True
    except Exception as e:
        logging.error(f"Failed to export CSV to {file_path}: {e}")
        return False


def import_from_csv(file_path: Path) -> Optional[Dict[str, Any]]:
    """Import data from CSV file."""
    try:
        import csv
        data = []
        headers = []
        
        with open(file_path, 'r', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            headers = next(reader, [])
            data = list(reader)
        
        return {
            'headers': headers,
            'data': data,
            'row_count': len(data)
        }
    except Exception as e:
        logging.error(f"Failed to import CSV from {file_path}: {e}")
        return None


def generate_invoice_html(transaction_data: Dict[str, Any]) -> str:
    """Generate HTML for invoice printing."""
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Invoice #{transaction_number}</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .header {{ text-align: center; margin-bottom: 30px; }}
            .invoice-details {{ margin-bottom: 20px; }}
            .items-table {{ width: 100%; border-collapse: collapse; }}
            .items-table th, .items-table td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            .items-table th {{ background-color: #f2f2f2; }}
            .totals {{ margin-top: 20px; text-align: right; }}
            .footer {{ margin-top: 30px; text-align: center; font-size: 12px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>{store_name}</h1>
            <p>{store_address}</p>
            <p>{store_phone}</p>
        </div>
        
        <div class="invoice-details">
            <p><strong>Invoice #:</strong> {transaction_number}</p>
            <p><strong>Date:</strong> {transaction_date}</p>
            <p><strong>Customer:</strong> {customer_name}</p>
        </div>
        
        <table class="items-table">
            <thead>
                <tr>
                    <th>Item</th>
                    <th>Qty</th>
                    <th>Price</th>
                    <th>Total</th>
                </tr>
            </thead>
            <tbody>
                {items_rows}
            </tbody>
        </table>
        
        <div class="totals">
            <p><strong>Subtotal:</strong> {subtotal}</p>
            <p><strong>Tax:</strong> {tax_amount}</p>
            <p><strong>Total:</strong> {total_amount}</p>
        </div>
        
        <div class="footer">
            <p>Thank you for your business!</p>
        </div>
    </body>
    </html>
    """
    
    # Format items rows
    items_rows = ""
    for item in transaction_data.get('items', []):
        items_rows += f"""
        <tr>
            <td>{item['product_name']}</td>
            <td>{item['quantity']}</td>
            <td>{format_currency(item['unit_price'])}</td>
            <td>{format_currency(item['total_price'])}</td>
        </tr>
        """
    
    return html_template.format(
        store_name=transaction_data.get('store_name', 'Cash Register Pro'),
        store_address=transaction_data.get('store_address', ''),
        store_phone=transaction_data.get('store_phone', ''),
        transaction_number=transaction_data.get('transaction_number', ''),
        transaction_date=transaction_data.get('transaction_date', ''),
        customer_name=transaction_data.get('customer_name', 'Walk-in Customer'),
        items_rows=items_rows,
        subtotal=format_currency(transaction_data.get('subtotal', 0)),
        tax_amount=format_currency(transaction_data.get('tax_amount', 0)),
        total_amount=format_currency(transaction_data.get('total_amount', 0))
    )


class SessionManager:
    """Manage user sessions and timeouts."""
    
    def __init__(self, timeout_minutes: int = 60):
        self.timeout_minutes = timeout_minutes
        self.sessions: Dict[str, Dict[str, Any]] = {}
    
    def create_session(self, user_id: int, user_data: Dict[str, Any]) -> str:
        """Create a new user session."""
        session_id = hashlib.md5(f"{user_id}_{datetime.now()}".encode()).hexdigest()
        self.sessions[session_id] = {
            'user_id': user_id,
            'user_data': user_data,
            'created_at': datetime.now(),
            'last_activity': datetime.now()
        }
        return session_id
    
    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get session data if valid."""
        session = self.sessions.get(session_id)
        if not session:
            return None
        
        # Check if session expired
        if self.is_session_expired(session_id):
            self.destroy_session(session_id)
            return None
        
        # Update last activity
        session['last_activity'] = datetime.now()
        return session
    
    def is_session_expired(self, session_id: str) -> bool:
        """Check if a session has expired."""
        session = self.sessions.get(session_id)
        if not session:
            return True
        
        timeout_delta = timedelta(minutes=self.timeout_minutes)
        return datetime.now() - session['last_activity'] > timeout_delta
    
    def destroy_session(self, session_id: str) -> bool:
        """Destroy a session."""
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False
    
    def cleanup_expired_sessions(self):
        """Clean up expired sessions."""
        expired_sessions = [
            session_id for session_id in self.sessions.keys()
            if self.is_session_expired(session_id)
        ]
        
        for session_id in expired_sessions:
            self.destroy_session(session_id)
