#!/usr/bin/env python3
"""
Status Items Debug Test Script
==============================

This script tests the status items to identify why they're not working in-game.
"""

import sys
import os

# Add the game directory to the path so we can import game modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game.player import Player
from game.enemy import Enemy
from game.status_conditions import StatusType

def test_status_items_debug():
    """
    Test Status Items Debug Function
    ================================
    
    This function tests the status items to identify issues.
    """
    
    print("🔍 Debug Testing Status Items...")
    print("=" * 50)
    
    # Create a test player
    player = Player("TestPlayer")
    print(f"👤 Created test player: {player.name}")
    print(f"💚 Health: {player.current_health}/{player.max_health}")
    
    # Create a test enemy
    enemy = Enemy("goblin")
    print(f"👹 Created test enemy: {enemy.name}")
    print(f"💚 Enemy Health: {enemy.current_health}/{enemy.max_health}")
    print()
    
    # Test 1: Apply regeneration to player
    print("🧪 Test 1: Applying Regeneration to Player")
    print("-" * 40)
    
    from game.status_conditions import create_regeneration
    regen_status = create_regeneration(duration=3, intensity=1, source="test")
    
    print(f"📦 Created regeneration status:")
    print(f"   Type: {regen_status.status_type.value}")
    print(f"   Duration: {regen_status.duration}")
    print(f"   Intensity: {regen_status.intensity}")
    print(f"   Source: {regen_status.source}")
    
    # Apply to player
    success = player.apply_status_condition(regen_status, combat_round=1)
    print(f"✅ Applied to player: {success}")
    
    # Check if status was applied
    active_statuses = player.get_active_status_conditions()
    print(f"📊 Active statuses: {len(active_statuses)}")
    for status_type, status_condition in active_statuses.items():
        print(f"   💀 {status_type.value}: {status_condition.duration} turns")
    
    # Test 2: Process status effects
    print("\n🧪 Test 2: Processing Status Effects")
    print("-" * 40)
    
    print(f"💚 Player health before: {player.current_health}")
    effects = player.process_status_effects(2)
    print(f"💚 Player health after: {player.current_health}")
    
    print(f"📊 Effects result:")
    print(f"   Messages: {effects['messages']}")
    print(f"   Healing done: {effects['healing_done']}")
    print(f"   Damage dealt: {effects['damage_dealt']}")
    
    # Test 3: Apply poison to enemy
    print("\n🧪 Test 3: Applying Poison to Enemy")
    print("-" * 40)
    
    from game.status_conditions import create_poison
    poison_status = create_poison(duration=3, intensity=1, source="test")
    
    print(f"📦 Created poison status:")
    print(f"   Type: {poison_status.status_type.value}")
    print(f"   Duration: {poison_status.duration}")
    print(f"   Intensity: {poison_status.intensity}")
    
    # Apply to enemy
    success = enemy.apply_status_condition(poison_status, combat_round=1)
    print(f"✅ Applied to enemy: {success}")
    
    # Check if status was applied
    active_statuses = enemy.get_active_status_conditions()
    print(f"📊 Enemy active statuses: {len(active_statuses)}")
    for status_type, status_condition in active_statuses.items():
        print(f"   💀 {status_type.value}: {status_condition.duration} turns")
    
    # Test 4: Process enemy status effects
    print("\n🧪 Test 4: Processing Enemy Status Effects")
    print("-" * 40)
    
    print(f"💚 Enemy health before: {enemy.current_health}")
    effects = enemy.process_status_effects(2)
    print(f"💚 Enemy health after: {enemy.current_health}")
    
    print(f"📊 Effects result:")
    print(f"   Messages: {effects['messages']}")
    print(f"   Healing done: {effects['healing_done']}")
    print(f"   Damage dealt: {effects['damage_dealt']}")
    
    # Test 5: Test item data access
    print("\n🧪 Test 5: Testing Item Data Access")
    print("-" * 40)
    
    import json
    try:
        with open('data/game_config.json', 'r') as f:
            game_config = json.load(f)
            items = game_config.get('items', {})
            
        print(f"📦 Found {len(items)} items in game config")
        
        # Check for status items
        status_items = []
        for item_id, item_data in items.items():
            if item_data.get("effect") == "apply_status":
                status_items.append((item_id, item_data))
        
        print(f"🎯 Found {len(status_items)} status items:")
        for item_id, item_data in status_items:
            print(f"   📦 {item_id}: {item_data.get('name')} -> {item_data.get('value')}")
            
    except Exception as e:
        print(f"❌ Error reading game config: {e}")
    
    print("\n🎯 Debug Test Complete!")

if __name__ == "__main__":
    test_status_items_debug() 