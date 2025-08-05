#!/usr/bin/env python3
"""
Launch Script for Cash Register Pro

This script handles dependency installation and application startup.
"""

import sys
import subprocess
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    
    # Check if requirements.txt exists
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("❌ requirements.txt not found!")
        return False
    
    try:
        # Install dependencies
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully!")
        return True
    
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        print("\nTrying to install critical packages individually...")
        
        # Try installing critical packages one by one
        critical_packages = [
            "PyQt5==5.15.9",
            "SQLAlchemy==2.0.23",
            "bcrypt==4.1.2"
        ]
        
        for package in critical_packages:
            try:
                subprocess.check_call([
                    sys.executable, "-m", "pip", "install", package
                ])
                print(f"✅ Installed {package}")
            except subprocess.CalledProcessError:
                print(f"❌ Failed to install {package}")
        
        return True  # Continue even if some packages fail

def check_pyqt5():
    """Check if PyQt5 is properly installed."""
    try:
        import PyQt5.QtWidgets
        print("✅ PyQt5 is available!")
        return True
    except ImportError:
        print("❌ PyQt5 not found!")
        print("Please install PyQt5 manually: pip install PyQt5==5.15.9")
        return False

def setup_directories():
    """Create necessary directories."""
    print("\n📁 Setting up directories...")
    
    directories = [
        "resources/images/products",
        "data/samples",
        "logs",
        "backups",
        "exports"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created directory: {directory}")

def generate_sample_data():
    """Generate sample data for testing."""
    print("\n📊 Generating sample data...")
    
    try:
        # Import and run sample data generation
        sys.path.append(os.getcwd())
        from data.sample_data import save_sample_data_to_json, create_sample_product_images
        
        save_sample_data_to_json()
        print("✅ Sample JSON data created!")
        
        # Try to create sample images
        try:
            create_sample_product_images()
            print("✅ Sample product images created!")
        except ImportError:
            print("⚠️  PIL/Pillow not available - sample images not created")
            print("   Install Pillow for product images: pip install Pillow")
        except Exception as e:
            print(f"⚠️  Could not create sample images: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to generate sample data: {e}")
        return False

def launch_application():
    """Launch the main application."""
    print("\n🚀 Launching Cash Register Pro...")
    
    try:
        # Import and run the application
        from main import main
        main()
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("\nTrying alternative launch method...")
        
        # Try running main.py directly
        try:
            subprocess.run([sys.executable, "main.py"])
        except Exception as e2:
            print(f"❌ Failed to launch application: {e2}")
            print("\nPlease check that all dependencies are installed correctly.")
    
    except Exception as e:
        print(f"❌ Application error: {e}")
        print("\nPlease check the logs for more details.")

def show_startup_info():
    """Show startup information."""
    print("=" * 60)
    print("🏪 CASH REGISTER PRO - STARTUP SCRIPT")
    print("=" * 60)
    print("This script will:")
    print("1. Check Python version compatibility")
    print("2. Install required dependencies")
    print("3. Set up project directories")  
    print("4. Generate sample data for testing")
    print("5. Launch the application")
    print("-" * 60)

def show_demo_credentials():
    """Show demo login credentials."""
    print("\n" + "=" * 60)
    print("🔑 DEMO LOGIN CREDENTIALS")
    print("=" * 60)
    print("ADMIN ACCESS:")
    print("  Username: admin")
    print("  Password: admin123")
    print("")
    print("STAFF ACCESS:")
    print("  Username: staff")
    print("  Password: staff123")
    print("")
    print("QUICK LOGIN:")
    print("  Use the 'Demo Admin' or 'Demo Staff' buttons")
    print("  for instant access without typing credentials.")
    print("=" * 60)

def main():
    """Main launcher function."""
    show_startup_info()
    
    # Step 1: Check Python version
    if not check_python_version():
        input("\nPress Enter to exit...")
        return
    
    # Step 2: Install dependencies
    if not install_dependencies():
        print("\n⚠️  Some dependencies may not be installed correctly.")
        response = input("Continue anyway? (y/n): ").lower()
        if response != 'y':
            return
    
    # Step 3: Check PyQt5 specifically
    if not check_pyqt5():
        print("\n⚠️  PyQt5 is required for the GUI interface.")
        response = input("Continue anyway? (y/n): ").lower()
        if response != 'y':
            return
    
    # Step 4: Setup directories
    setup_directories()
    
    # Step 5: Generate sample data
    generate_sample_data()
    
    # Show demo credentials
    show_demo_credentials()
    
    # Step 6: Launch application
    input("\nPress Enter to launch the application...")
    launch_application()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Setup cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        input("Press Enter to exit...")
