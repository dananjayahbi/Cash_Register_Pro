# App Blueprint: Cash Register Pro

## 1. Project Breakdown

**App Name:** Cash Register Pro  
**Platform:** Desktop (Windows)  
**Summary:** Cash Register Pro is a fully interactive cash register application designed for local (Sri Lanka) retail businesses. It provides a robust Point of Sale (POS) system for staff and extensive administrative tools for admins, including reporting, analytics, and settings management. The app features role-based access (Staff and Admin), a modern UI inspired by the reference images, and local SQLite storage for data persistence.

**Primary Use Cases:**  
- **Staff Users:**  
  - Perform sales transactions via the POS system on the Home page.  
  - Customize the application’s color theme for their session via the Options page.  
- **Admin Users:**  
  - Access the POS system on the Home page.  
  - Generate and export business reports via the Reports page.  
  - Visualize business data through charts and statistics on the Charts and Statistics pages.  
  - Manage all business settings (categories, products, currencies, etc.) via the Settings page.  

**Authentication Requirements:**  
- Username/password authentication with SQLite backend.  
- Role-based access control (Staff, Admin).  
- Session management to maintain login state and restrict navigation based on role.  
- Optional: Password hashing with a library like `bcrypt` and account lockout after multiple failed attempts.

---

## 2. Tech Stack Overview

**Frontend Framework:**  
- PyQt5: A Python binding for the Qt framework, used for building the desktop GUI with modern widgets and layouts.

**UI Styling:**  
- Qt Style Sheets (QSS): For customizing widget appearance to match the modern UI design shown in the reference images (blue accents, white/light gray backgrounds, rounded corners).

**Backend (Database):**  
- SQLite: Local database for storing users, products, transactions, settings, etc., managed via Python’s `sqlite3` module or SQLAlchemy ORM.

**Deployment:**  
- PyInstaller: To package the application into standalone executables for Windows.

---

## 3. Core Features

### 3.1 Authentication System
- Login window with username and password fields.  
- Role detection (Staff/Admin) to determine visible header tabs.  
- Logout functionality in the header (visible in reference images).

### 3.2 Home Page (POS System)
- **Description:** Dedicated to the POS system for both Staff and Admin users.  
- **Features:**  
  - Product grid/list with filtering, sorting, and search (e.g., "Grid" and "List" views, as shown in Image 0).  
  - Transaction table with columns: Items, Qty, Price, Discount, Total Disc, Total, Delete (Image 0).  
  - Summary section: Subtotal, Tax, Order Discount, Total (Image 0).  
  - Action buttons: Undo, Clear All, Print/Send Email, Pay (Image 0).  
  - Customer selection dropdown (Image 0).  

### 3.3 Options Page
- **Staff Users:**  
  - Appearance settings: Change color theme (e.g., light/dark) for the session, reverting to default on logout (Image 0 shows a blue-white theme).  
- **Admin Users:**  
  - Same as staff, with potential for additional settings (e.g., system-wide theme defaults) in the future.

### 3.4 Reports Page (Admin Only)
- **Description:** Allows admins to generate and export business reports.  
- **Features:**  
  - Tabbed interface for report types: All, Customer, Payment, Salesperson, Daily Report, etc. (Image 1).  
  - Data table with columns: Order Date, Customer, Qty, Cost, Price, etc. (Image 1).  
  - Export options: PDF, CSV, Print (Image 1 shows download and print icons).  
  - Filters: Date range selector, search, and custom filters (Image 1 sidebar).  
  - Summary metrics: Quantity, Total Cost, Total Tax, etc. (Image 1).

### 3.5 Charts Page (Admin Only)
- **Description:** Displays graphical representations of business data.  
- **Features:**  
  - Charts: Sales over time, top products, revenue by category, etc.  
  - Interactivity: Zoom, pan, and drill-down capabilities.  
  - Data sourced from SQLite transaction records.

### 3.6 Statistics Page (Admin Only)
- **Description:** Provides statistical insights into business performance.  
- **Features:**  
  - Metrics: Average order value, customer retention rate, sales growth, etc.  
  - Comparative analysis over time periods.  

### 3.7 Settings Page (Admin Only)
- **Description:** Central hub for managing business operations with multiple tabs (Images 2–8).  
- **Tabs and Features:**  
  1. **Category:**  
     - CRUD operations for categories (e.g., Books, Clothing; Image 2).  
     - Import/export from CSV (Image 2 buttons).  
  2. **Products:**  
     - Add products via pop-up (fields: Short Name, Long Name, Price, etc.; Image 4).  
     - CRUD operations, import/export from CSV (Image 4 table).  
  3. **Currency:**  
     - Manage currencies (default LKR), add/edit/delete, set default (Image 3).  
  4. **Customer:**  
     - CRUD operations, import/export from CSV (Image 0 customer dropdown).  
  5. **Salesperson:**  
     - CRUD operations, import/export from CSV.  
  6. **Payment:**  
     - Manage payment methods (e.g., Cash, Credit Card; Image 5).  
     - CRUD operations, set default (Image 5).  
  7. **Users:**  
     - Manage system users (Admins, Staff), CRUD operations.  
  8. **Units:**  
     - Manage units (e.g., pt, yd, kg; Image 6), CRUD operations.  
  9. **Backup & Restore:**  
     - Backup SQLite database to file, restore from file (Image 2 sidebar).  
  10. **App Settings:**  
      - Empty page for future use (Image 2 sidebar).  
  11. **Tax Rate:**  
      - Manage tax rates (e.g., 5%, 10%; Image 3), apply to products (Image 1).  
  12. **Invoice Settings:**  
      - Design invoice layout (header, columns, footer; Images 7–8).  
      - Preview panel for real-time updates (Image 7).  
  13. **Promotion:**  
      - Empty page with placeholder form (e.g., Name, Discount Type; Image 9).  

---

## 4. User Flow

**Login Process:**  
1. Launch app, enter username/password in login window.  
2. System authenticates and identifies role (Staff/Admin).  
3. Redirect to Home page with role-specific header tabs.  

**Staff User Flow:**  
- **Home Page:** Perform POS transactions (select products, process payment, print receipt).  
- **Options Page:** Adjust color theme for session (e.g., toggle between light/dark).  

**Admin User Flow:**  
- **Home Page:** Perform POS transactions.  
- **Reports Page:** Select report type, apply filters, export data.  
- **Charts Page:** View and interact with business charts.  
- **Statistics Page:** Analyze statistical metrics.  
- **Settings Page:** Navigate tabs to manage categories, products, etc.  
- **Options Page:** Adjust session theme (future: manage system-wide settings).  

**Typical POS Transaction:**  
1. Select products from grid/list (Image 0).  
2. Enter quantities, apply discounts (Image 0).  
3. Calculate total with tax (Image 0).  
4. Select payment method and process payment (Image 0).  
5. Print or email receipt (Image 0).  

---

## 5. Design & UI/UX Guidelines

**Layout Principles:**  
- **Header:** Horizontal navigation bar with tabs based on role (Images 0–9).  
- **Sidebar:** Vertical menu for Settings page tabs (Images 2–9).  
- **Main Content:** Tabbed or table-based layouts (e.g., Image 1 Reports, Image 2 Settings).  
- **Pop-ups:** Modal dialogs for adding/editing items (Image 4).  

**Color Scheme (Inspired by Reference Images):**  
- Base: White/light gray background (`#FFFFFF`, `#F0F0F0`).  
- Accents: Blue for active elements/buttons (`#0078D4`).  
- Text: Black/gray for readability (`#000000`, `#666666`).  
- Highlights: Red for counts/badges (e.g., Image 0 stock quantities).  

**UI Components (PyQt Widgets):**  
- `QTabBar`: Header navigation (Images 0–9).  
- `QListWidget`: Sidebar for Settings tabs (Images 2–9).  
- `QTableWidget`: Data tables (e.g., Reports Image 1, Settings Image 5).  
- `QComboBox`: Dropdowns (e.g., Image 4 product add).  
- `QPushButton`: Action buttons (e.g., Image 0 POS buttons).  
- `QDialog`: Pop-up windows (Image 4).  

**Micro-interactions:**  
- Button hover effects (e.g., darken blue on hover).  
- Real-time invoice preview updates (Image 7).  
- Toast notifications for save/delete actions.  

**Accessibility:**  
- Keyboard navigation support (e.g., Tab key for focus).  
- High-contrast colors (blue on white).  
- Tooltips for buttons/icons (e.g., Image 1 sidebar icons).  

**Modern UI Implementation (Point 24):**  
- Use QSS to style widgets:  
  - Rounded corners (`border-radius: 5px;`).  
  - Shadows (`box-shadow: 0 2px 4px rgba(0,0,0,0.1);`).  
  - Consistent padding/margins (`padding: 10px;`).  
- Match reference image layouts (e.g., 3-column POS in Image 0, sidebar + content in Image 2).  

---

## 6. Development Setup

**Requirements:**  
- Python 3.8+  
- PyQt5 (`pip install PyQt5`)  
- SQLite (included with Python)  
- Optional: SQLAlchemy (`pip install SQLAlchemy`) for ORM, `bcrypt` (`pip install bcrypt`) for password hashing.

**Steps:**  
1. Install dependencies:  
   ```bash
   pip install PyQt5 SQLAlchemy bcrypt
   ```  
2. Set up project structure:  
   - `main.py`: Application entry point.  
   - `ui/`: Directory for UI classes (e.g., `login.py`, `home.py`).  
   - `models/`: Database models (e.g., `user.py`, `product.py`).  
   - `database.py`: SQLite connection and schema.  
   - `styles.qss`: QSS stylesheet file.  
3. Initialize SQLite database with tables:  
   - Users (username, password_hash, role).  
   - Products (name, price, category, etc.).  
   - Transactions, Categories, etc.  
4. Run the app:  
   ```bash
   python main.py
   ```  
5. Package with PyInstaller:  
   ```bash
   pyinstaller --onefile main.py
   ```

**Recommended Tools:**  
- Qt Designer: For designing UI layouts visually (convert `.ui` files to `.py` with `pyuic5`).  
- SQLite Browser: For database management and testing.  
- VSCode Extensions: Python, PyQt5 snippets.

---

This blueprint provides a detailed plan for building Cash Register Pro, ensuring all requirements (points 01–24) are met with a modern UI inspired by your reference images. The app will be fully interactive, leveraging PyQt5’s capabilities for a seamless desktop experience.