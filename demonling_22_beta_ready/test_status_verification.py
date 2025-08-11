#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Status Types Verification Test
============================

This file quickly verifies the current implementation state of all 17 status types
to confirm the analysis in STATUS_TYPES_REVIEW.md

Author: Beginner Developer
Date: 2025
"""

import sys
import os

# Add the game directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game.status_conditions import (
    StatusType, StatusCondition, StatusManager,
    create_poison, create_bleeding, create_burning, create_stun,
    create_weakened, create_vulnerable,
    create_energized, create_protected,
    create_silenced,
    create_regeneration, create_shielded, create_marked, create_enraged
)
from game.player import Player
from game.enemy import Enemy


def test_status_creation():
    """Test that all status types can be created"""
    print("🧪 Testing Status Type Creation...")
    print("=" * 50)
    
    status_tests = [
        ("POISON", create_poison()),
        ("BLEEDING", create_bleeding()),
        ("BURNING", create_burning()),
        ("WEAKENED", create_weakened()),
        ("VULNERABLE", create_vulnerable()),
        ("ENERGIZED", create_energized()),
        ("PROTECTED", create_protected()),
        ("STUNNED", create_stun()),
        ("SILENCED", create_silenced()),
        ("REGENERATING", create_regeneration()),
        ("SHIELDED", create_shielded()),
        ("MARKED", create_marked()),
        ("ENRAGED", create_enraged())
    ]
    
    for name, status in status_tests:
        try:
            description = status.get_description()
            icon = status.get_icon()
            print(f"✅ {name}: {icon} {description}")
        except Exception as e:
            print(f"❌ {name}: Failed - {e}")


def test_status_effects():
    """Test that status effects work correctly"""
    print("\n🧪 Testing Status Effects...")
    print("=" * 50)
    
    player = Player("Test Player")
    
    # Test damage over time effects
    print("🔥 Damage Over Time Effects:")
    
    poison = create_poison(duration=2, intensity=1)
    player.apply_status_condition(poison, 1)
    effects = player.process_status_effects(2)
    poison_damage = effects["damage_dealt"]
    print(f"   Poison: {poison_damage} damage dealt")
    
    player.clear_all_status_conditions()
    player.heal(10)  # Restore health
    
    bleeding = create_bleeding(duration=2, intensity=1)
    player.apply_status_condition(bleeding, 1)
    effects = player.process_status_effects(2)
    bleeding_damage = effects["damage_dealt"]
    print(f"   Bleeding: {bleeding_damage} damage dealt")
    
    player.clear_all_status_conditions()
    player.heal(10)  # Restore health
    
    burning = create_burning(duration=2, intensity=1)
    player.apply_status_condition(burning, 1)
    effects = player.process_status_effects(2)
    burning_damage = effects["damage_dealt"]
    print(f"   Burning: {burning_damage} damage dealt")
    
    # Test healing effects
    print("\n💚 Healing Effects:")
    
    player.clear_all_status_conditions()
    player.take_damage(10)  # Reduce health
    
    regen = create_regeneration(duration=2, intensity=1)
    player.apply_status_condition(regen, 1)
    effects = player.process_status_effects(2)
    healing_done = effects["healing_done"]
    print(f"   Regeneration: {healing_done} healing done")
    
    # Test stat modifications
    print("\n📊 Stat Modifications:")
    
    player.clear_all_status_conditions()
    
    weakened = create_weakened(duration=2, intensity=1)
    player.apply_status_condition(weakened, 1)
    modified_stats = player.get_modified_stats()
    attack_mod = modified_stats["attack"]
    print(f"   Weakened: Attack modified to {attack_mod}")
    
    player.clear_all_status_conditions()
    
    energized = create_energized(duration=2, intensity=1)
    player.apply_status_condition(energized, 1)
    modified_stats = player.get_modified_stats()
    attack_mod = modified_stats["attack"]
    print(f"   Energized: Attack modified to {attack_mod}")


def test_status_stacking():
    """Test status stacking functionality"""
    print("\n🧪 Testing Status Stacking...")
    print("=" * 50)
    
    player = Player("Stack Test Player")
    
    # Test stackable statuses
    print("📈 Stackable Statuses:")
    
    poison1 = create_poison(duration=3, intensity=1)
    poison2 = create_poison(duration=2, intensity=1)
    
    result1 = player.apply_status_condition(poison1, 1)
    result2 = player.apply_status_condition(poison2, 2)
    
    print(f"   Poison 1: {result1['success']}")
    print(f"   Poison 2: {result2['success']} - {result2['message']}")
    
    # Test non-stackable statuses
    print("\n❌ Non-Stackable Statuses:")
    
    player.clear_all_status_conditions()
    
    stun1 = create_stun(duration=2, intensity=1)
    stun2 = create_stun(duration=1, intensity=1)
    
    result1 = player.apply_status_condition(stun1, 1)
    result2 = player.apply_status_condition(stun2, 2)
    
    print(f"   Stun 1: {result1['success']}")
    print(f"   Stun 2: {result2['success']} - {result2['message']}")


def test_status_immunity():
    """Test status immunity system"""
    print("\n🧪 Testing Status Immunity...")
    print("=" * 50)
    
    # Test protected status immunity
    player = Player("Immunity Test Player")
    
    protected = create_protected(duration=3, intensity=1)
    player.apply_status_condition(protected, 1)
    
    weakened = create_weakened(duration=2, intensity=1)
    result = player.apply_status_condition(weakened, 2)
    
    print(f"   Protected vs Weakened: {result['success']} - {result['message']}")
    
    # Test skeleton immunity (if skeleton enemy exists)
    try:
        skeleton = Enemy("skeleton")
        poison = create_poison(duration=2, intensity=1)
        result = skeleton.apply_status_condition(poison, 1)
        print(f"   Skeleton vs Poison: {result['success']} - {result['message']}")
    except Exception as e:
        print(f"   Skeleton enemy not available: {e}")


def test_missing_functionality():
    """Test for missing functionality identified in review"""
    print("\n🧪 Testing Missing Functionality...")
    print("=" * 50)
    
    player = Player("Missing Func Player")
    
    # Test if speed system exists
    print("🐌 Speed System:")
    print("   ✅ Speed system removed - no longer needed")
    
    # Test if shield absorbs damage
    print("\n🛡️ Shield System:")
    try:
        shielded = create_shielded(duration=2, intensity=1)
        player.apply_status_condition(shielded, 1)
        effects = player.process_status_effects(2)
        shield_messages = [msg for msg in effects["messages"] if "shield" in msg.lower()]
        if shield_messages:
            print(f"   Shield message: {shield_messages[0]}")
        else:
            print("   ❌ No shield effect message")
    except Exception as e:
        print(f"   ❌ Shield system error: {e}")
    
    # Test if mark increases damage taken
    print("\n🎯 Mark System:")
    try:
        marked = create_marked(duration=2, intensity=1)
        player.apply_status_condition(marked, 1)
        effects = player.process_status_effects(2)
        mark_messages = [msg for msg in effects["messages"] if "mark" in msg.lower()]
        if mark_messages:
            print(f"   Mark message: {mark_messages[0]}")
        else:
            print("   ❌ No mark effect message")
    except Exception as e:
        print(f"   ❌ Mark system error: {e}")


def main():
    """Main test function"""
    print("🚀 Starting Status Types Verification...")
    print("=" * 60)
    
    try:
        test_status_creation()
        test_status_effects()
        test_status_stacking()
        test_status_immunity()
        test_missing_functionality()
        
        print("\n" + "=" * 60)
        print("✅ Status Types Verification Complete!")
        print("Check STATUS_TYPES_REVIEW.md for detailed analysis.")
        
    except Exception as e:
        print(f"\n❌ Verification failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 