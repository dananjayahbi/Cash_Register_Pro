#!/usr/bin/env python3
"""
Build Script for Cash Register Pro

This script handles building and packaging the application for distribution.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def run_command(command, cwd=None):
    """Run a shell command and return the result."""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd, 
            capture_output=True, 
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running command '{command}': {e}")
        print(f"Error output: {e.stderr}")
        return None


def install_dependencies():
    """Install required dependencies."""
    print("Installing dependencies...")
    return run_command("pip install -r requirements.txt")


def create_executable():
    """Create executable using PyInstaller."""
    print("Creating executable with PyInstaller...")
    
    # PyInstaller command
    command = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name", "CashRegisterPro",
        "--add-data", "resources;resources",
        "--add-data", "src;src",
        "--hidden-import", "PyQt5.sip",
        "--hidden-import", "sqlalchemy.sql.default_comparator",
        "main.py"
    ]
    
    return run_command(" ".join(command))


def clean_build():
    """Clean build artifacts."""
    print("Cleaning build artifacts...")
    
    dirs_to_remove = ["build", "dist", "__pycache__"]
    files_to_remove = ["*.spec"]
    
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"Removed {dir_name}")
    
    # Remove .pyc files
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".pyc"):
                os.remove(os.path.join(root, file))


def main():
    """Main build function."""
    print("=" * 50)
    print("    CASH REGISTER PRO BUILD SCRIPT")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("main.py"):
        print("Error: main.py not found. Please run this script from the project root.")
        return 1
    
    # Install dependencies
    if install_dependencies():
        print("✅ Dependencies installed successfully")
    else:
        print("❌ Failed to install dependencies")
        return 1
    
    # Clean previous builds
    clean_build()
    
    # Create executable
    if create_executable():
        print("✅ Executable created successfully")
        print("📦 Check the 'dist' folder for the executable")
    else:
        print("❌ Failed to create executable")
        return 1
    
    print("\n🎉 Build completed successfully!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
