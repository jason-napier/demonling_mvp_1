#!/usr/bin/env python3
"""
Targeting System Test Script
============================

This script tests the targeting system for status items in combat.
It verifies that status items can be used to target enemies.
"""

import sys
import os

# Add the game directory to the path so we can import game modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game.player import Player
from game.enemy import Enemy
from game.inventory import Inventory

def test_targeting_system():
    """
    Test Targeting System Function
    =============================
    
    This function tests the targeting system for status items.
    """
    
    print("🎯 Testing Targeting System for Status Items...")
    print("=" * 60)
    
    # Create a test player
    player = Player("TestPlayer")
    print(f"👤 Created test player: {player.name}")
    print(f"💚 Health: {player.current_health}/{player.max_health}")
    
    # Create a test enemy
    enemy = Enemy("goblin")
    print(f"👹 Created test enemy: {enemy.name}")
    print(f"💚 Enemy Health: {enemy.current_health}/{enemy.max_health}")
    print()
    
    # Add a status item to player's inventory
    status_item_id = "poison_vial"
    success = player.inventory.add_item(status_item_id, 1)
    if success:
        print(f"✅ Added {status_item_id} to player inventory")
    else:
        print(f"❌ Failed to add {status_item_id} to inventory")
        return
    
    # Test applying status to enemy
    print(f"\n🔍 Testing status application to enemy...")
    
    # Get item data
    item_data = player.inventory.item_config.get(status_item_id, {})
    if item_data.get("effect") == "apply_status":
        status_type_str = item_data.get("value")
        print(f"📦 Item effect: {item_data.get('effect')}")
        print(f"📦 Status type: {status_type_str}")
        
        try:
            # Import status condition functions
            from game.status_conditions import (
                create_poison, create_bleeding, create_burning, create_stun,
                create_weakened, create_vulnerable, create_regeneration,
                create_protected, create_silenced, create_shielded, create_marked,
                create_strengthened, create_resistant
            )
            
            # Map status types to their factory functions
            status_factories = {
                "POISON": create_poison,
                "BLEEDING": create_bleeding,
                "BURNING": create_burning,
                "STUNNED": create_stun,
                "WEAKENED": create_weakened,
                "VULNERABLE": create_vulnerable,
                "REGENERATING": create_regeneration,
                "PROTECTED": create_protected,
                "SILENCED": create_silenced,
                "SHIELDED": create_shielded,
                "MARKED": create_marked,
                "STRENGTHENED": create_strengthened,
                "RESISTANT": create_resistant
            }
            
            if status_type_str in status_factories:
                # Create and apply the status condition
                factory_func = status_factories[status_type_str]
                status_condition = factory_func(duration=3, intensity=1, source="item")
                
                print(f"💀 Creating {status_type_str} status condition...")
                print(f"   Duration: {status_condition.duration} turns")
                print(f"   Intensity: {status_condition.intensity}")
                print(f"   Source: {status_condition.source}")
                
                # Apply to enemy
                success = enemy.apply_status_condition(status_condition, combat_round=1)
                
                if success:
                    print(f"✅ Successfully applied {status_type_str} to {enemy.name}!")
                    
                    # Check if status was applied
                    active_statuses = enemy.get_active_status_conditions()
                    if active_statuses:
                        print(f"📊 Enemy active statuses:")
                        for status_type, status_condition in active_statuses.items():
                            print(f"   💀 {status_type.value}: {status_condition.duration} turns remaining")
                    else:
                        print(f"❌ No active statuses found on enemy")
                else:
                    print(f"❌ Failed to apply {status_type_str} to {enemy.name}")
            else:
                print(f"❌ Unknown status type: {status_type_str}")
                
        except Exception as e:
            print(f"❌ Error applying status: {str(e)}")
    else:
        print(f"❌ Item {status_item_id} is not a status item")
    
    print()
    print("🎯 Targeting System Test Complete!")

if __name__ == "__main__":
    test_targeting_system() 