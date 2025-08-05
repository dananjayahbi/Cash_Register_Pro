# Cash Register Pro

A production-grade Point of Sale (POS) desktop application built with PyQt5, designed for retail businesses in Sri Lanka.

## Features

- **Role-based Authentication**: Staff and Admin user roles with different access levels
- **Point of Sale System**: Complete POS functionality with product grid, transaction management
- **Reports & Analytics**: Comprehensive reporting system with export capabilities
- **Settings Management**: Manage categories, products, currencies, customers, and more
- **Charts & Statistics**: Visual analytics for business insights
- **Modern UI**: Clean, modern interface inspired by contemporary design patterns

## Tech Stack

- **Frontend**: PyQt5 with custom QSS styling
- **Backend**: SQLite database with SQLAlchemy ORM
- **Authentication**: bcrypt password hashing
- **Deployment**: PyInstaller for standalone executables

## Project Structure

```
Cash_Register_Pro/
├── src/
│   ├── ui/
│   │   ├── components/     # Reusable UI components
│   │   ├── windows/        # Main application windows
│   │   └── dialogs/        # Modal dialogs
│   ├── models/             # Database models
│   ├── database/           # Database connection and setup
│   ├── services/           # Business logic services
│   ├── utils/              # Utility functions
│   └── config/             # Configuration files
├── resources/
│   ├── styles/             # QSS stylesheets
│   ├── icons/              # Application icons
│   └── images/             # UI images
├── tests/                  # Unit and integration tests
├── docs/                   # Documentation
└── scripts/                # Build and deployment scripts
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Cash_Register_Pro.git
cd Cash_Register_Pro
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python main.py
```

## Build for Distribution

```bash
python scripts/build.py
```

## Default Login Credentials

- **Admin**: Username: `admin`, Password: `admin123`
- **Staff**: Username: `staff`, Password: `staff123`

## License

MIT License - See LICENSE file for details.
