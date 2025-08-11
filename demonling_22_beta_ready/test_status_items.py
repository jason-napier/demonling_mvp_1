#!/usr/bin/env python3
"""
Status Items Test Script
========================

This script tests the status-inflicting items that were added to the shop.
It verifies that each item can properly apply its corresponding status condition.
"""

import sys
import os

# Add the game directory to the path so we can import game modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game.player import Player
from game.inventory import Inventory
from game.status_conditions import StatusType

def test_status_items():
    """
    Test Status Items Function
    ==========================
    
    This function tests all the status-inflicting items to ensure they work correctly.
    """
    
    print("🧪 Testing Status Items...")
    print("=" * 50)
    
    # Create a test player
    player = Player("TestPlayer")
    print(f"👤 Created test player: {player.name}")
    print(f"💚 Health: {player.current_health}/{player.max_health}")
    print()
    
    # Test each status item
    status_items = [
        ("poison_vial", "POISON"),
        ("blood_dagger", "BLEEDING"),
        ("fire_bomb", "BURNING"),
        ("stun_grenade", "STUNNED"),
        ("silence_powder", "SILENCED"),
        ("protection_charm", "PROTECTED"),
        ("regeneration_elixir", "REGENERATING"),
        ("strength_potion", "STRENGTHENED"),
        ("weakness_poison", "WEAKENED"),
        ("vulnerability_dust", "VULNERABLE"),
        ("resistance_armor", "RESISTANT"),
        ("shield_crystal", "SHIELDED"),
        ("mark_rune", "MARKED")
    ]
    
    for item_id, expected_status in status_items:
        print(f"🔍 Testing {item_id}...")
        
        # Add the item to player's inventory
        success = player.inventory.add_item(item_id, 1)
        if not success:
            print(f"❌ Failed to add {item_id} to inventory!")
            continue
        
        # Check if item was added
        item_count = player.inventory.get_item_count(item_id)
        if item_count == 0:
            print(f"❌ {item_id} not found in inventory!")
            continue
        
        print(f"✅ Added {item_id} to inventory")
        
        # Use the item
        result = player.use_item(item_id)
        
        if result["success"]:
            print(f"✅ Used {item_id}: {result['message']}")
            
            # Check if the status was actually applied
            active_statuses = player.get_active_status_conditions()
            status_found = False
            
            for status_type, status_condition in active_statuses.items():
                if status_type.value == expected_status:
                    print(f"✅ Status {expected_status} applied successfully!")
                    print(f"   Duration: {status_condition.duration} turns")
                    print(f"   Intensity: {status_condition.intensity}")
                    status_found = True
                    break
            
            if not status_found:
                print(f"❌ Status {expected_status} was not applied!")
        else:
            print(f"❌ Failed to use {item_id}: {result['message']}")
        
        print()
    
    # Show final status
    print("📊 Final Status Report:")
    print("=" * 30)
    active_statuses = player.get_active_status_conditions()
    if active_statuses:
        for status_type, status_condition in active_statuses.items():
            print(f"💀 {status_type.value}: {status_condition.duration} turns remaining")
    else:
        print("No active status conditions")
    
    print()
    print("🎯 Status Items Test Complete!")

if __name__ == "__main__":
    test_status_items() 