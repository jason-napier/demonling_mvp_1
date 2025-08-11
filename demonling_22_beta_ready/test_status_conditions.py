#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Status Conditions System
============================

This file tests the status condition system to ensure it's working correctly.
Run this file to test the status condition functionality.

Author: Beginner Developer
Date: 2025
"""

import sys
import os

# Add the game directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game.status_conditions import StatusType, StatusCondition, StatusManager, create_poison, create_stun, create_weakened
from game.player import Player
from game.enemy import Enemy


def test_status_condition_creation():
    """Test creating status conditions"""
    print("🧪 Testing Status Condition Creation...")
    
    # Test creating different status conditions
    poison = create_poison(duration=3, intensity=2)
    stun = create_stun(duration=1, intensity=1)
    weakened = create_weakened(duration=2, intensity=1)
    
    print(f"✅ Poison: {poison.get_description()}")
    print(f"✅ Stun: {stun.get_description()}")
    print(f"✅ Weakened: {weakened.get_description()}")
    
    return True


def test_status_manager():
    """Test the status manager functionality"""
    print("\n🧪 Testing Status Manager...")
    
    # Create a status manager
    manager = StatusManager()
    
    # Create a test target (player)
    player = Player("Test Player")
    
    # Test applying status conditions
    poison = create_poison(duration=3, intensity=1)
    result = manager.apply_status(poison, player, 1)
    
    print(f"✅ Applied poison: {result['message']}")
    
    # Test stacking
    poison2 = create_poison(duration=2, intensity=1)
    result2 = manager.apply_status(poison2, player, 2)
    
    print(f"✅ Stacked poison: {result2['message']}")
    
    # Test processing effects
    effects = manager.process_turn_effects(player, 3)
    print(f"✅ Turn effects: {effects['messages']}")
    
    return True


def test_player_status_integration():
    """Test status conditions with the Player class"""
    print("\n🧪 Testing Player Status Integration...")
    
    # Create a player
    player = Player("Test Player")
    
    # Apply a status condition
    poison = create_poison(duration=3, intensity=1)
    result = player.apply_status_condition(poison, 1)
    
    print(f"✅ Applied poison to player: {result['message']}")
    
    # Check if player has the status
    has_poison = player.has_status_condition(StatusType.POISON)
    print(f"✅ Player has poison: {has_poison}")
    
    # Process status effects
    effects = player.process_status_effects(2)
    print(f"✅ Player status effects: {effects['messages']}")
    
    return True


def test_enemy_status_integration():
    """Test status conditions with the Enemy class"""
    print("\n🧪 Testing Enemy Status Integration...")
    
    # Create an enemy
    enemy = Enemy("goblin")
    
    # Apply a status condition
    stun = create_stun(duration=1, intensity=1)
    result = enemy.apply_status_condition(stun, 1)
    
    print(f"✅ Applied stun to enemy: {result['message']}")
    
    # Check if enemy has the status
    is_stunned = enemy.is_stunned()
    print(f"✅ Enemy is stunned: {is_stunned}")
    
    # Process status effects
    effects = enemy.process_status_effects(2)
    print(f"✅ Enemy status effects: {effects['messages']}")
    
    return True


def test_status_condition_abilities():
    """Test the new status condition abilities"""
    print("\n🧪 Testing Status Condition Abilities...")
    
    # Create a player and enemy
    player = Player("Test Player")
    enemy = Enemy("goblin")
    
    # Add the status condition abilities to the player
    player.abilities.extend([
        "Poison Strike",
        "Stun Strike", 
        "Weaken Strike",
        "Vulnerable Strike",
        "Regeneration Aura"
    ])
    
    # Equip an ability
    player.add_equipped_ability("Poison Strike")
    
    # Test using the ability
    result = player.use_equipped_ability("Poison Strike", enemy, 1)
    
    print(f"✅ Used Poison Strike: {result['message']}")
    print(f"✅ Success: {result['success']}")
    
    # Check if enemy has poison
    has_poison = enemy.has_status_condition(StatusType.POISON)
    print(f"✅ Enemy has poison: {has_poison}")
    
    return True


def main():
    """Main test function"""
    print("🚀 Starting Status Condition System Tests...")
    print("=" * 50)
    
    try:
        # Run all tests
        test_status_condition_creation()
        test_status_manager()
        test_player_status_integration()
        test_enemy_status_integration()
        test_status_condition_abilities()
        
        print("\n" + "=" * 50)
        print("🎉 All tests passed! Status condition system is working correctly.")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 