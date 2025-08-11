#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Targeting System Debug Test
==========================

This script helps test and debug the targeting system in the Demonling RPG.
Run this to test the combat targeting functionality.

Author: Beginner Developer
Date: 2025
"""

import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the main game
from main import DemonlingApp

def test_targeting_system():
    """Test the targeting system functionality"""
    print("🎯 Testing Demonling RPG Targeting System")
    print("=" * 50)
    
    # Start the game
    app = DemonlingApp()
    
    print("\n📋 Instructions for testing:")
    print("1. Start a new game")
    print("2. Go to Quest Board")
    print("3. Start a quest with multiple enemies (like 'Double Trouble')")
    print("4. In combat, click 'Attack' when there are multiple enemies")
    print("5. You should see enemies highlighted in bright red with 🎯 indicators")
    print("6. Click on an enemy to target it")
    print("7. Check the console for DEBUG messages")
    
    print("\n🔍 Debug Information:")
    print("- Look for 'DEBUG: Entering targeting mode' messages")
    print("- Look for 'DEBUG: Enemy touch detected' messages")
    print("- Look for 'DEBUG: Processing enemy touch' messages")
    
    print("\n🚀 Starting game...")
    app.run()

if __name__ == "__main__":
    test_targeting_system() 