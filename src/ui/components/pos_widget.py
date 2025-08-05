"""
Point of Sale Widget

This module contains the main POS interface widget matching the reference design.
"""

import logging
from typing import Dict, Any, List, Optional
from PyQt5.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QSplitter, 
                           QTableWidget, QTableWidgetItem, QPushButton, QLabel,
                           QComboBox, QLineEdit, QGridLayout, QFrame, QScrollArea,
                           QHeaderView, QAbstractItemView, QMessageBox, QSpinBox,
                           QGroupBox, QButtonGroup, QRadioButton)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer, QSize
from PyQt5.QtGui import QFont, QPixmap, QIcon

from database.database_manager import DatabaseManager
from models import Product, Category, Customer, PaymentMethod, Transaction, TransactionItem
from config.settings import Settings


class ProductCard(QFrame):
    """Individual product card widget."""
    
    product_selected = pyqtSignal(object)  # Emit product when selected
    
    def __init__(self, product: Product):
        super().__init__()
        self.product = product
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the product card UI."""
        self.setObjectName("productCard")
        self.setMinimumSize(150, 180)
        self.setMaximumSize(200, 220)
        self.setCursor(Qt.PointingHandCursor)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)
        
        # Product image placeholder
        image_label = QLabel()
        image_label.setObjectName("productImage")
        image_label.setMinimumSize(120, 80)
        image_label.setAlignment(Qt.AlignCenter)
        image_label.setStyleSheet("background-color: #f0f0f0; border: 1px solid #ddd;")
        
        # Try to load product image
        if self.product.image_path:
            pixmap = QPixmap(self.product.image_path)
            if not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(120, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                image_label.setPixmap(scaled_pixmap)
            else:
                image_label.setText("No Image")
        else:
            image_label.setText("No Image")
        
        layout.addWidget(image_label)
        
        # Product name
        name_label = QLabel(self.product.short_name)
        name_label.setObjectName("productName")
        name_label.setWordWrap(True)
        name_label.setAlignment(Qt.AlignCenter)
        name_font = QFont()
        name_font.setPointSize(10)
        name_font.setBold(True)
        name_label.setFont(name_font)
        layout.addWidget(name_label)
        
        # Product price
        price_label = QLabel(f"Rs. {self.product.price:.2f}")
        price_label.setObjectName("productPrice")
        price_label.setAlignment(Qt.AlignCenter)
        price_font = QFont()
        price_font.setPointSize(12)
        price_font.setBold(True)
        price_label.setFont(price_font)
        price_label.setStyleSheet("color: #0078D4;")
        layout.addWidget(price_label)
        
        # Stock quantity (red circle like in reference)
        if self.product.stock_quantity > 0:
            stock_label = QLabel(str(self.product.stock_quantity))
            stock_label.setObjectName("stockBadge")
            stock_label.setAlignment(Qt.AlignCenter)
            stock_label.setFixedSize(25, 25)
            stock_label.setStyleSheet("""
                background-color: #D13438;
                color: white;
                border-radius: 12px;
                font-weight: bold;
                font-size: 10px;
            """)
            # Position in top-right corner
            stock_label.move(self.width() - 35, 10)
    
    def mousePressEvent(self, event):
        """Handle mouse press event."""
        if event.button() == Qt.LeftButton:
            self.product_selected.emit(self.product)


class POSWidget(QWidget):
    """Main Point of Sale widget."""
    
    def __init__(self, user_data: Dict[str, Any]):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.user_data = user_data
        self.db_manager = DatabaseManager()
        
        # Transaction data
        self.current_transaction_items: List[Dict] = []
        self.current_customer_id: Optional[int] = None
        self.subtotal = 0.0
        self.tax_amount = 0.0
        self.discount_amount = 0.0
        self.total_amount = 0.0
        
        # UI references
        self.product_grid: Optional[QScrollArea] = None
        self.transaction_table: Optional[QTableWidget] = None
        self.customer_combo: Optional[QComboBox] = None
        self.category_buttons: List[QPushButton] = []
        
        self.setup_ui()
        self.load_data()
        self.connect_signals()
    
    def setup_ui(self):
        """Set up the POS interface matching the reference design."""
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)
        
        # Create main splitter (3 columns like reference)
        splitter = QSplitter(Qt.Horizontal)
        
        # Left panel - Transaction table
        left_panel = self.create_transaction_panel()
        splitter.addWidget(left_panel)
        
        # Center panel - Product grid
        center_panel = self.create_product_panel()
        splitter.addWidget(center_panel)
        
        # Right panel - Categories and controls
        right_panel = self.create_controls_panel()
        splitter.addWidget(right_panel)
        
        # Set splitter proportions (reference shows roughly 1:2:1)
        splitter.setSizes([400, 600, 300])
        
        main_layout.addWidget(splitter)
    
    def create_transaction_panel(self):
        """Create the left transaction panel."""
        panel = QFrame()
        panel.setObjectName("transactionPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Customer selection
        customer_layout = QHBoxLayout()
        customer_layout.addWidget(QLabel("Customer:"))
        self.customer_combo = QComboBox()
        self.customer_combo.setObjectName("customerCombo")
        customer_layout.addWidget(self.customer_combo)
        layout.addLayout(customer_layout)
        
        # Transaction table
        self.transaction_table = QTableWidget()
        self.transaction_table.setObjectName("transactionTable")
        self.setup_transaction_table()
        layout.addWidget(self.transaction_table)
        
        # Summary section
        summary_frame = self.create_summary_section()
        layout.addWidget(summary_frame)
        
        # Action buttons
        buttons_frame = self.create_action_buttons()
        layout.addWidget(buttons_frame)
        
        return panel
    
    def setup_transaction_table(self):
        """Set up the transaction table."""
        headers = ["Items", "Qty", "Price", "Discount", "Total Disc", "Total", "Delete"]
        self.transaction_table.setColumnCount(len(headers))
        self.transaction_table.setHorizontalHeaderLabels(headers)
        
        # Set column widths
        header = self.transaction_table.horizontalHeader()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(0, QHeaderView.Stretch)  # Items column
        for i in range(1, len(headers)):
            if i == len(headers) - 1:  # Delete column
                self.transaction_table.setColumnWidth(i, 60)
            else:
                self.transaction_table.setColumnWidth(i, 80)
        
        # Table properties
        self.transaction_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.transaction_table.setAlternatingRowColors(True)
    
    def create_summary_section(self):
        """Create the summary section."""
        frame = QFrame()
        frame.setObjectName("summaryFrame")
        layout = QVBoxLayout(frame)
        layout.setSpacing(5)
        
        # Subtotal
        subtotal_layout = QHBoxLayout()
        subtotal_layout.addWidget(QLabel("Subtotal:"))
        self.subtotal_label = QLabel("$ 0.00")
        self.subtotal_label.setAlignment(Qt.AlignRight)
        subtotal_layout.addWidget(self.subtotal_label)
        layout.addLayout(subtotal_layout)
        
        # Tax
        tax_layout = QHBoxLayout()
        tax_layout.addWidget(QLabel("Tax: 10.00%"))
        self.tax_label = QLabel("$ 0.00")
        self.tax_label.setAlignment(Qt.AlignRight)
        tax_layout.addWidget(self.tax_label)
        layout.addLayout(tax_layout)
        
        # Order discount
        discount_layout = QHBoxLayout()
        discount_layout.addWidget(QLabel("Order discount:"))
        self.discount_label = QLabel("$ 0.00")
        self.discount_label.setAlignment(Qt.AlignRight)
        discount_layout.addWidget(self.discount_label)
        layout.addLayout(discount_layout)
        
        # Total
        total_layout = QHBoxLayout()
        total_title = QLabel("Total:")
        total_font = QFont()
        total_font.setBold(True)
        total_font.setPointSize(12)
        total_title.setFont(total_font)
        total_layout.addWidget(total_title)
        
        self.total_label = QLabel("$ 0.00")
        self.total_label.setFont(total_font)
        self.total_label.setAlignment(Qt.AlignRight)
        self.total_label.setStyleSheet("color: #D13438;")
        total_layout.addWidget(self.total_label)
        layout.addLayout(total_layout)
        
        return frame
    
    def create_action_buttons(self):
        """Create action buttons like in reference."""
        frame = QFrame()
        layout = QVBoxLayout(frame)
        layout.setSpacing(10)
        
        # Top row buttons
        top_row = QHBoxLayout()
        
        self.undo_button = QPushButton("Undo")
        self.undo_button.setObjectName("actionButton")
        top_row.addWidget(self.undo_button)
        
        self.print_button = QPushButton("Print or Send email")
        self.print_button.setObjectName("actionButton")
        top_row.addWidget(self.print_button)
        
        layout.addLayout(top_row)
        
        # Bottom row buttons
        bottom_row = QHBoxLayout()
        
        self.clear_button = QPushButton("Clear All")
        self.clear_button.setObjectName("actionButton")
        bottom_row.addWidget(self.clear_button)
        
        self.pay_button = QPushButton("Pay")
        self.pay_button.setObjectName("primaryButton")
        self.pay_button.setMinimumHeight(50)
        bottom_row.addWidget(self.pay_button)
        
        layout.addLayout(bottom_row)
        
        # Discount button
        self.discount_button = QPushButton("Discount")
        self.discount_button.setObjectName("actionButton")
        layout.addWidget(self.discount_button)
        
        return frame
    
    def create_product_panel(self):
        """Create the center product panel."""
        panel = QFrame()
        panel.setObjectName("productPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Header with view controls
        header_layout = QHBoxLayout()
        
        # Product count
        self.product_count_label = QLabel("Product(0)")
        header_layout.addWidget(self.product_count_label)
        
        header_layout.addStretch()
        
        # All items count (like reference)
        all_items_label = QLabel("All(100)")
        all_items_label.setObjectName("allItemsLabel")
        all_items_label.setStyleSheet("background-color: #0078D4; color: white; padding: 5px 10px; border-radius: 3px;")
        header_layout.addWidget(all_items_label)
        
        # Search
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search products by name or barcode...")
        self.search_input.setObjectName("posSearchInput")
        self.search_input.setMinimumHeight(45)
        self.search_input.setMaximumHeight(45)
        self.search_input.setMaximumWidth(300)
        self.search_input.textChanged.connect(self.search_products)
        header_layout.addWidget(self.search_input)
        
        # Barcode scan simulation button
        barcode_btn = QPushButton("📷 Scan")
        barcode_btn.setObjectName("posBarcodeButton")
        barcode_btn.setMinimumHeight(45)
        barcode_btn.setMaximumHeight(45)
        barcode_btn.setMinimumWidth(100)
        barcode_btn.clicked.connect(self.simulate_barcode_scan)
        barcode_btn.setToolTip("Simulate barcode scanning")
        header_layout.addWidget(barcode_btn)
        
        layout.addLayout(header_layout)
        
        # View controls
        view_controls = QHBoxLayout()
        
        view_controls.addWidget(QLabel("View:"))
        
        self.grid_button = QPushButton("Grid")
        self.grid_button.setCheckable(True)
        self.grid_button.setChecked(True)
        view_controls.addWidget(self.grid_button)
        
        self.list_button = QPushButton("List")
        self.list_button.setCheckable(True)
        view_controls.addWidget(self.list_button)
        
        view_controls.addStretch()
        
        # Sort controls
        view_controls.addWidget(QLabel("Sort by:"))
        self.sort_combo = QComboBox()
        self.sort_combo.addItems(["Product name", "Price", "Stock"])
        view_controls.addWidget(self.sort_combo)
        
        self.ascending_button = QPushButton("Ascending")
        self.ascending_button.setCheckable(True)
        self.ascending_button.setChecked(True)
        view_controls.addWidget(self.ascending_button)
        
        self.descending_button = QPushButton("Descending")
        self.descending_button.setCheckable(True)
        view_controls.addWidget(self.descending_button)
        
        layout.addLayout(view_controls)
        
        # Product grid
        self.product_grid = QScrollArea()
        self.product_grid.setObjectName("productGrid")
        self.product_grid.setWidgetResizable(True)
        self.product_grid.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.product_grid.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        # Container for products
        self.product_container = QWidget()
        self.product_layout = QGridLayout(self.product_container)
        self.product_layout.setSpacing(10)
        self.product_grid.setWidget(self.product_container)
        
        layout.addWidget(self.product_grid)
        
        return panel
    
    def create_controls_panel(self):
        """Create the right controls panel."""
        panel = QFrame()
        panel.setObjectName("controlsPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Category buttons (like reference design with colored categories)
        categories_frame = QFrame()
        categories_layout = QVBoxLayout(categories_frame)
        
        # All category button
        all_button = QPushButton("All")
        all_button.setObjectName("categoryButton")
        all_button.setMinimumHeight(40)
        all_button.setCheckable(True)
        all_button.setChecked(True)
        categories_layout.addWidget(all_button)
        self.category_buttons.append(all_button)
        
        # Individual category buttons will be added dynamically
        self.categories_container = QVBoxLayout()
        categories_layout.addLayout(self.categories_container)
        
        categories_layout.addStretch()
        layout.addWidget(categories_frame)
        
        return panel
    
    def load_data(self):
        """Load initial data."""
        self.load_customers()
        self.load_categories()
        self.load_products()
    
    def load_customers(self):
        """Load customers into combo box."""
        session = self.db_manager.get_session()
        try:
            customers = session.query(Customer).filter_by(is_active=True).all()
            self.customer_combo.clear()
            
            for customer in customers:
                self.customer_combo.addItem(customer.name, customer.id)
            
            # Select default customer (Walk-in)
            walk_in_index = self.customer_combo.findText("Walk-in Customer")
            if walk_in_index >= 0:
                self.customer_combo.setCurrentIndex(walk_in_index)
        
        except Exception as e:
            self.logger.error(f"Error loading customers: {e}")
        finally:
            session.close()
    
    def load_categories(self):
        """Load categories as buttons."""
        session = self.db_manager.get_session()
        try:
            categories = session.query(Category).filter_by(is_active=True).all()
            
            # Clear existing category buttons (except "All")
            for i in reversed(range(self.categories_container.count())):
                child = self.categories_container.takeAt(i)
                if child.widget():
                    child.widget().deleteLater()
            
            # Add category buttons
            for category in categories:
                button = QPushButton(category.name)
                button.setObjectName("categoryButton")
                button.setMinimumHeight(40)
                button.setCheckable(True)
                button.clicked.connect(lambda checked, cat=category: self.filter_by_category(cat))
                self.categories_container.addWidget(button)
                self.category_buttons.append(button)
        
        except Exception as e:
            self.logger.error(f"Error loading categories: {e}")
        finally:
            session.close()
    
    def load_products(self, category_filter: Optional[Category] = None):
        """Load products into the grid."""
        session = self.db_manager.get_session()
        try:
            query = session.query(Product).filter_by(is_active=True)
            
            if category_filter:
                query = query.filter_by(category_id=category_filter.id)
            
            products = query.all()
            
            # Clear existing products
            for i in reversed(range(self.product_layout.count())):
                child = self.product_layout.takeAt(i)
                if child.widget():
                    child.widget().deleteLater()
            
            # Add product cards
            row, col = 0, 0
            max_cols = 4  # Adjust based on container width
            
            for product in products:
                card = ProductCard(product)
                card.product_selected.connect(self.add_product_to_transaction)
                self.product_layout.addWidget(card, row, col)
                
                col += 1
                if col >= max_cols:
                    col = 0
                    row += 1
            
            # Update product count
            self.product_count_label.setText(f"Product({len(products)})")
        
        except Exception as e:
            self.logger.error(f"Error loading products: {e}")
        finally:
            session.close()
    
    def filter_by_category(self, category: Category):
        """Filter products by category."""
        # Update category button states
        for button in self.category_buttons:
            button.setChecked(False)
        
        # Find and check the clicked button
        sender = self.sender()
        if sender:
            sender.setChecked(True)
        
        self.load_products(category)
    
    def add_product_to_transaction(self, product: Product):
        """Add a product to the current transaction."""
        # Check if product already exists in transaction
        existing_item = None
        for item in self.current_transaction_items:
            if item['product_id'] == product.id:
                existing_item = item
                break
        
        if existing_item:
            # Increase quantity
            existing_item['quantity'] += 1
            existing_item['total_price'] = existing_item['quantity'] * existing_item['unit_price']
        else:
            # Add new item
            new_item = {
                'product_id': product.id,
                'product_name': product.short_name,
                'quantity': 1,
                'unit_price': product.price,
                'discount_amount': 0.0,
                'total_price': product.price
            }
            self.current_transaction_items.append(new_item)
        
        self.update_transaction_table()
        self.calculate_totals()
    
    def update_transaction_table(self):
        """Update the transaction table with current items."""
        self.transaction_table.setRowCount(len(self.current_transaction_items))
        
        for row, item in enumerate(self.current_transaction_items):
            # Items
            self.transaction_table.setItem(row, 0, QTableWidgetItem(item['product_name']))
            
            # Quantity (editable)
            qty_spinbox = QSpinBox()
            qty_spinbox.setMinimum(1)
            qty_spinbox.setValue(item['quantity'])
            qty_spinbox.valueChanged.connect(lambda value, r=row: self.update_quantity(r, value))
            self.transaction_table.setCellWidget(row, 1, qty_spinbox)
            
            # Price
            self.transaction_table.setItem(row, 2, QTableWidgetItem(f"${item['unit_price']:.2f}"))
            
            # Discount
            self.transaction_table.setItem(row, 3, QTableWidgetItem(f"${item['discount_amount']:.2f}"))
            
            # Total Discount
            self.transaction_table.setItem(row, 4, QTableWidgetItem("$0.00"))
            
            # Total
            self.transaction_table.setItem(row, 5, QTableWidgetItem(f"${item['total_price']:.2f}"))
            
            # Delete button
            delete_button = QPushButton("🗑")
            delete_button.setObjectName("deleteButton")
            delete_button.clicked.connect(lambda checked, r=row: self.remove_item(r))
            self.transaction_table.setCellWidget(row, 6, delete_button)
    
    def update_quantity(self, row: int, quantity: int):
        """Update quantity for a transaction item."""
        if 0 <= row < len(self.current_transaction_items):
            item = self.current_transaction_items[row]
            item['quantity'] = quantity
            item['total_price'] = quantity * item['unit_price']
            self.update_transaction_table()
            self.calculate_totals()
    
    def remove_item(self, row: int):
        """Remove an item from the transaction."""
        if 0 <= row < len(self.current_transaction_items):
            del self.current_transaction_items[row]
            self.update_transaction_table()
            self.calculate_totals()
    
    def calculate_totals(self):
        """Calculate and update totals."""
        self.subtotal = sum(item['total_price'] for item in self.current_transaction_items)
        self.tax_amount = self.subtotal * 0.10  # 10% tax
        self.total_amount = self.subtotal + self.tax_amount - self.discount_amount
        
        # Update labels
        self.subtotal_label.setText(f"$ {self.subtotal:.2f}")
        self.tax_label.setText(f"$ {self.tax_amount:.2f}")
        self.discount_label.setText(f"$ {self.discount_amount:.2f}")
        self.total_label.setText(f"$ {self.total_amount:.2f}")
    
    def connect_signals(self):
        """Connect signals and slots."""
        # Search functionality
        self.search_input.textChanged.connect(self.search_products)
        
        # View toggle buttons
        self.grid_button.clicked.connect(lambda: self.toggle_view("grid"))
        self.list_button.clicked.connect(lambda: self.toggle_view("list"))
        
        # Sort controls
        self.ascending_button.clicked.connect(lambda: self.toggle_sort("asc"))
        self.descending_button.clicked.connect(lambda: self.toggle_sort("desc"))
        
        # Action buttons
        self.clear_button.clicked.connect(self.clear_transaction)
        self.pay_button.clicked.connect(self.process_payment)
        self.undo_button.clicked.connect(self.undo_last_action)
        self.discount_button.clicked.connect(self.apply_discount)
        self.print_button.clicked.connect(self.print_receipt)
        
        # Category "All" button
        if self.category_buttons:
            self.category_buttons[0].clicked.connect(lambda: self.load_products())
    
    def search_products(self, text: str):
        """Search products by name."""
        # Implementation for product search
        pass
    
    def toggle_view(self, view_type: str):
        """Toggle between grid and list view."""
        if view_type == "grid":
            self.grid_button.setChecked(True)
            self.list_button.setChecked(False)
        else:
            self.grid_button.setChecked(False)
            self.list_button.setChecked(True)
    
    def toggle_sort(self, sort_order: str):
        """Toggle sort order."""
        if sort_order == "asc":
            self.ascending_button.setChecked(True)
            self.descending_button.setChecked(False)
        else:
            self.ascending_button.setChecked(False)
            self.descending_button.setChecked(True)
    
    def clear_transaction(self):
        """Clear the current transaction."""
        reply = QMessageBox.question(
            self, "Clear Transaction", 
            "Are you sure you want to clear all items?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.current_transaction_items.clear()
            self.update_transaction_table()
            self.calculate_totals()
    
    def process_payment(self):
        """Process the payment for current transaction."""
        if not self.current_transaction_items:
            QMessageBox.warning(self, "No Items", "Please add items to the transaction.")
            return
        
        # Here you would open a payment dialog
        QMessageBox.information(self, "Payment", f"Processing payment of $ {self.total_amount:.2f}")
        
        # Clear transaction after successful payment
        self.current_transaction_items.clear()
        self.update_transaction_table()
        self.calculate_totals()
    
    def undo_last_action(self):
        """Undo the last action."""
        if self.current_transaction_items:
            self.current_transaction_items.pop()
            self.update_transaction_table()
            self.calculate_totals()
    
    def simulate_barcode_scan(self):
        """Simulate barcode scanning by randomly selecting a product."""
        if not hasattr(self, 'all_products') or not self.all_products:
            QMessageBox.information(self, "No Products", "No products available to scan.")
            return
            
        import random
        random_product = random.choice(self.all_products)
        
        # Show scanning animation/effect
        QMessageBox.information(self, "Barcode Scanned", 
                              f"Scanned: {random_product.name}\nBarcode: {random_product.barcode}")
        
        # Add the scanned product to transaction
        self.add_product_to_transaction(random_product)
    
    def search_products(self):
        """Search and filter products based on search input."""
        search_text = self.search_input.text().lower().strip()
        
        if not search_text:
            # Show all products if search is empty
            self.load_products()
            return
        
        # Filter products based on search text
        filtered_products = []
        for product in self.all_products:
            if (search_text in product.name.lower() or 
                search_text in product.barcode.lower() or
                search_text in product.category.lower()):
                filtered_products.append(product)
        
        # Update product grid with filtered results
        self.display_products(filtered_products)
        self.product_count_label.setText(f"Product({len(filtered_products)})")
    
    def display_products(self, products):
        """Display products in the grid."""
        # Clear existing products
        if self.product_grid:
            # Clear the scroll area content
            widget = self.product_grid.widget()
            if widget:
                widget.deleteLater()
        
        # Create new content widget
        content_widget = QWidget()
        grid_layout = QGridLayout(content_widget)
        grid_layout.setSpacing(15)
        
        # Add product cards
        row, col = 0, 0
        max_cols = 4  # Maximum columns per row
        
        for product in products:
            card = ProductCard(product)
            card.product_selected.connect(self.add_product_to_transaction)
            grid_layout.addWidget(card, row, col)
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
        
        # Set the content widget to scroll area
        self.product_grid.setWidget(content_widget)
    
    def apply_discount(self):
        """Apply discount to the transaction."""
        # Implementation for discount functionality
        pass
    
    def print_receipt(self):
        """Print or email receipt."""
        # Implementation for receipt printing
        pass
