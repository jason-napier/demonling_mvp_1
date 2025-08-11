#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demonling RPG - Installation Script
===================================

This script helps users install and set up the Demonling RPG game.
It checks dependencies, creates necessary directories, and provides
user-friendly feedback throughout the process.

Author: Beginner Developer
Date: 2025
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def print_header():
    """Print the installation header"""
    print("=" * 60)
    print("🐉 DEMONLING RPG - INSTALLATION SCRIPT")
    print("=" * 60)
    print("Welcome to the Demonling RPG installation!")
    print("This script will help you set up the game properly.")
    print()

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Error: Python 3.8 or higher is required.")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        print("   Please upgrade Python and try again.")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible!")
    return True

def check_pip():
    """Check if pip is available"""
    print("🔍 Checking pip availability...")
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      capture_output=True, check=True)
        print("✅ pip is available!")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: pip is not available.")
        print("   Please install pip and try again.")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    try:
        # Read requirements from requirements.txt
        if not os.path.exists("requirements.txt"):
            print("❌ Error: requirements.txt not found!")
            return False
        
        # Install dependencies
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully!")
            return True
        else:
            print("❌ Error installing dependencies:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error during installation: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = [
        "data",
        "assets/images",
        "assets/images/creatures",
        "assets/images/demongirl"
    ]
    
    for directory in directories:
        try:
            Path(directory).mkdir(parents=True, exist_ok=True)
            print(f"✅ Created directory: {directory}")
        except Exception as e:
            print(f"❌ Error creating directory {directory}: {e}")
            return False
    
    return True

def create_default_config():
    """Create default configuration files if they don't exist"""
    print("⚙️ Setting up configuration...")
    
    # Check if game_config.json exists
    if not os.path.exists("data/game_config.json"):
        print("❌ Error: game_config.json not found!")
        print("   Please make sure you have the complete game files.")
        return False
    
    # Create default save data if it doesn't exist
    if not os.path.exists("data/save_data.json"):
        try:
            default_save = {
                "player": {},
                "quest_system": {
                    "tutorial_completed": False,
                    "tutorial_step": 0,
                    "current_quest_chain": "tutorial_chain",
                    "completed_quests": [],
                    "quest_progress": {}
                }
            }
            
            with open("data/save_data.json", "w", encoding="utf-8") as f:
                json.dump(default_save, f, indent=4, ensure_ascii=False)
            
            print("✅ Created default save data file")
        except Exception as e:
            print(f"❌ Error creating save data: {e}")
            return False
    
    return True

def test_installation():
    """Test if the game can be imported and run"""
    print("🧪 Testing installation...")
    
    try:
        # Try to import main modules
        import kivy
        print(f"✅ Kivy {kivy.__version__} imported successfully")
        
        # Check if main.py exists
        if not os.path.exists("main.py"):
            print("❌ Error: main.py not found!")
            return False
        
        print("✅ All files present and ready!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Test error: {e}")
        return False

def print_success():
    """Print success message and next steps"""
    print()
    print("=" * 60)
    print("🎉 INSTALLATION COMPLETE!")
    print("=" * 60)
    print("Demonling RPG has been installed successfully!")
    print()
    print("🚀 To start the game, run:")
    print("   python main.py")
    print()
    print("📚 For help and documentation:")
    print("   - README.md - Game overview and instructions")
    print("   - BETA_TESTING_GUIDE.md - Testing guide")
    print()
    print("🎮 Enjoy your journey as a demonling!")
    print("   Rise from nothing and become a legend!")
    print()

def print_troubleshooting():
    """Print troubleshooting information"""
    print()
    print("🔧 TROUBLESHOOTING:")
    print("If you encounter issues:")
    print("1. Make sure Python 3.8+ is installed")
    print("2. Try running: pip install --upgrade pip")
    print("3. Check the README.md for detailed instructions")
    print("4. Look for error messages above")
    print()

def main():
    """Main installation function"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        print_troubleshooting()
        return False
    
    # Check pip
    if not check_pip():
        print_troubleshooting()
        return False
    
    # Install dependencies
    if not install_dependencies():
        print_troubleshooting()
        return False
    
    # Create directories
    if not create_directories():
        print_troubleshooting()
        return False
    
    # Create default config
    if not create_default_config():
        print_troubleshooting()
        return False
    
    # Test installation
    if not test_installation():
        print_troubleshooting()
        return False
    
    # Success!
    print_success()
    return True

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n❌ Installation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print_troubleshooting()
        sys.exit(1) 