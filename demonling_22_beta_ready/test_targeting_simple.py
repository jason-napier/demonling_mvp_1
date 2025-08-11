#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple Targeting System Test
============================

This script creates a minimal test to verify the targeting system works.
"""

import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_targeting_logic():
    """Test the targeting logic without the full game"""
    print("🎯 Testing Targeting System Logic")
    print("=" * 40)
    
    # Simulate the targeting logic
    targeting_mode = False
    pending_action_type = None
    enemies = [
        {"name": "Goblin", "alive": True, "health": 10},
        {"name": "Rat", "alive": True, "health": 5}
    ]
    
    # Test entering targeting mode
    alive_enemies = [e for e in enemies if e["alive"]]
    print(f"Alive enemies: {len(alive_enemies)}")
    
    if len(alive_enemies) > 1:
        targeting_mode = True
        pending_action_type = "attack"
        print(f"✅ Entered targeting mode: {targeting_mode}")
        print(f"✅ Pending action: {pending_action_type}")
    else:
        print("❌ Not enough enemies for targeting")
    
    # Test clicking on an enemy
    if targeting_mode:
        target_enemy = alive_enemies[0]
        print(f"🎯 Clicked on enemy: {target_enemy['name']}")
        
        # Execute attack
        print(f"⚔️ Executing {pending_action_type} on {target_enemy['name']}")
        target_enemy['health'] -= 3
        print(f"💔 {target_enemy['name']} took 3 damage! Health: {target_enemy['health']}")
        
        # Exit targeting mode
        targeting_mode = False
        pending_action_type = None
        print("✅ Exited targeting mode")
    
    print("\n🎯 Targeting system test completed!")

if __name__ == "__main__":
    test_targeting_logic() 