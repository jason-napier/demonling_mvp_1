#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Status Conditions Combat Scenarios Test
======================================

This file tests status conditions in various combat scenarios and edge cases
to ensure the system works correctly in real gameplay situations.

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


class CombatScenarioTest:
    """
    Combat Scenario Test Class
    =========================
    
    This class tests status conditions in various combat scenarios.
    """
    
    def __init__(self):
        """Initialize the test environment"""
        self.test_results = []
        self.current_test = 0
        
    def log_test(self, test_name, success, details=""):
        """Log a test result"""
        self.current_test += 1
        result = {
            "test_number": self.current_test,
            "test_name": test_name,
            "success": success,
            "details": details
        }
        self.test_results.append(result)
        
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} Test {self.current_test}: {test_name}")
        if details:
            print(f"   Details: {details}")
        print()
    
    def print_summary(self):
        """Print a summary of all test results"""
        print("=" * 60)
        print("📊 COMBAT SCENARIO TEST SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for result in self.test_results if result["success"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        print()
        
        if total - passed > 0:
            print("❌ FAILED TESTS:")
            for result in self.test_results:
                if not result["success"]:
                    print(f"   Test {result['test_number']}: {result['test_name']}")
                    print(f"      Details: {result['details']}")
            print()
    
    def test_multi_status_combat(self):
        """Test multiple status conditions in combat"""
        print("🧪 Testing Multiple Status Conditions in Combat...")
        print("-" * 50)
        
        # Create player and enemy
        player = Player("Combat Player")
        enemy = Enemy("goblin")
        
        # Apply multiple status conditions to player
        poison = create_poison(duration=3, intensity=1)
        weakened = create_weakened(duration=2, intensity=1)
        regeneration = create_regeneration(duration=2, intensity=1)
        
        # Apply statuses
        result1 = player.apply_status_condition(poison, 1)
        result2 = player.apply_status_condition(weakened, 1)
        result3 = player.apply_status_condition(regeneration, 1)
        
        self.log_test("Apply Multiple Statuses", 
                     result1["success"] and result2["success"] and result3["success"],
                     f"Poison: {result1['success']}, Weakened: {result2['success']}, Regen: {result3['success']}")
        
        # Check status count
        active_statuses = player.get_active_status_conditions()
        status_count = len(active_statuses)
        self.log_test("Status Count", status_count == 3, f"Has {status_count} active statuses")
        
        # Process effects
        effects = player.process_status_effects(2)
        damage_dealt = effects["damage_dealt"]
        healing_done = effects["healing_done"]
        
        self.log_test("Multi-Effect Processing", 
                     damage_dealt > 0 and healing_done > 0,
                     f"Damage: {damage_dealt}, Healing: {healing_done}")
        
        # Check if player has all statuses
        has_poison = player.has_status_condition(StatusType.POISON)
        has_weakened = player.has_status_condition(StatusType.WEAKENED)
        has_regen = player.has_status_condition(StatusType.REGENERATING)
        
        self.log_test("Status Persistence", 
                     has_poison and has_weakened and has_regen,
                     f"Poison: {has_poison}, Weakened: {has_weakened}, Regen: {has_regen}")
    
    def test_status_immunity_edge_cases(self):
        """Test status immunity edge cases"""
        print("\n🧪 Testing Status Immunity Edge Cases...")
        print("-" * 50)
        
        # Test protected status immunity
        player = Player("Protected Player")
        protected = create_protected(duration=3, intensity=1)
        result = player.apply_status_condition(protected, 1)
        self.log_test("Apply Protected", result["success"], result["message"])
        
        # Try to apply multiple negative statuses while protected
        weakened = create_weakened(duration=2, intensity=1)
        vulnerable = create_vulnerable(duration=2, intensity=1)
        
        result1 = player.apply_status_condition(weakened, 2)
        result2 = player.apply_status_condition(vulnerable, 2)
        
        # All should fail due to protection
        all_blocked = not result1["success"] and not result2["success"]
        self.log_test("Protected Immunity", all_blocked, "All negative statuses should be blocked")
        
        # But positive statuses should still work
        energized = create_energized(duration=2, intensity=1)
        result5 = player.apply_status_condition(energized, 3)
        self.log_test("Positive Status While Protected", result5["success"], "Positive statuses should work")
    
    def test_status_duration_mechanics(self):
        """Test status duration mechanics"""
        print("\n🧪 Testing Status Duration Mechanics...")
        print("-" * 50)
        
        player = Player("Duration Player")
        
        # Apply statuses with different durations
        short_poison = create_poison(duration=1, intensity=1)
        long_poison = create_poison(duration=5, intensity=1)
        medium_stun = create_stun(duration=3, intensity=1)
        
        # Apply all statuses
        result1 = player.apply_status_condition(short_poison, 1)
        result2 = player.apply_status_condition(long_poison, 1)
        result3 = player.apply_status_condition(medium_stun, 1)
        
        self.log_test("Apply Different Durations", 
                     result1["success"] and result2["success"] and result3["success"],
                     "All statuses applied successfully")
        
        # Process turn 2 - short poison should expire
        effects = player.process_status_effects(2)
        expired_statuses = effects["statuses_removed"]
        
        self.log_test("Short Duration Expiration", 
                     StatusType.POISON in expired_statuses,
                     f"Expired statuses: {expired_statuses}")
        
        # Check remaining statuses
        has_poison = player.has_status_condition(StatusType.POISON)
        has_stun = player.has_status_condition(StatusType.STUNNED)
        
        self.log_test("Remaining Statuses", 
                     has_poison and has_stun,
                     f"Poison: {has_poison}, Stun: {has_stun}")
        
        # Process turn 4 - stun should expire
        effects = player.process_status_effects(4)
        expired_statuses = effects["statuses_removed"]
        
        self.log_test("Medium Duration Expiration", 
                     StatusType.STUNNED in expired_statuses,
                     f"Expired statuses: {expired_statuses}")
        
        # Process turn 6 - long poison should expire
        effects = player.process_status_effects(6)
        expired_statuses = effects["statuses_removed"]
        
        self.log_test("Long Duration Expiration", 
                     StatusType.POISON in expired_statuses,
                     f"Expired statuses: {expired_statuses}")
        
        # All statuses should be gone
        active_statuses = player.get_active_status_conditions()
        status_count = len(active_statuses)
        self.log_test("All Statuses Expired", status_count == 0, f"Remaining statuses: {status_count}")
    
    def test_status_intensity_effects(self):
        """Test status intensity effects"""
        print("\n🧪 Testing Status Intensity Effects...")
        print("-" * 50)
        
        player = Player("Intensity Player")
        
        # Apply statuses with different intensities
        weak_poison = create_poison(duration=2, intensity=1)
        strong_poison = create_poison(duration=2, intensity=3)
        weak_regen = create_regeneration(duration=2, intensity=1)
        strong_regen = create_regeneration(duration=2, intensity=2)
        
        # Apply weak statuses first
        result1 = player.apply_status_condition(weak_poison, 1)
        result2 = player.apply_status_condition(weak_regen, 1)
        
        self.log_test("Apply Weak Statuses", 
                     result1["success"] and result2["success"],
                     "Weak statuses applied")
        
        # Process effects
        effects = player.process_status_effects(2)
        weak_damage = effects["damage_dealt"]
        weak_healing = effects["healing_done"]
        
        self.log_test("Weak Status Effects", 
                     weak_damage == 2 and weak_healing == 5,
                     f"Damage: {weak_damage}, Healing: {weak_healing}")
        
        # Clear statuses and apply strong ones
        player.clear_all_status_conditions()
        player.heal(10)  # Restore health
        
        result3 = player.apply_status_condition(strong_poison, 3)
        result4 = player.apply_status_condition(strong_regen, 3)
        
        self.log_test("Apply Strong Statuses", 
                     result3["success"] and result4["success"],
                     "Strong statuses applied")
        
        # Process effects
        effects = player.process_status_effects(4)
        strong_damage = effects["damage_dealt"]
        strong_healing = effects["healing_done"]
        
        self.log_test("Strong Status Effects", 
                     strong_damage == 6 and strong_healing == 10,
                     f"Damage: {strong_damage}, Healing: {strong_healing}")
    
    def test_status_combat_integration(self):
        """Test status conditions in simulated combat"""
        print("\n🧪 Testing Status Conditions in Combat Integration...")
        print("-" * 50)
        
        # Create combat participants
        player = Player("Combat Player")
        enemy1 = Enemy("goblin")
        enemy2 = Enemy("goblin")
        
        # Give player status abilities
        player.abilities.extend([
            "Poison Strike", "Stun Strike", "Weaken Strike", 
            "Regeneration Aura", "Vulnerable Strike"
        ])
        player.current_mana = 50  # Give enough mana
        
        # Simulate combat round 1
        print("🔴 Combat Round 1:")
        
        # Player uses poison strike on enemy1
        player.add_equipped_ability("Poison Strike")
        result1 = player.use_equipped_ability("Poison Strike", enemy1, 1)
        self.log_test("Round 1 - Poison Strike", result1["success"], result1["message"])
        
        # Player uses stun strike on enemy2
        player.add_equipped_ability("Stun Strike")
        result2 = player.use_equipped_ability("Stun Strike", enemy2, 1)
        self.log_test("Round 1 - Stun Strike", result2["success"], result2["message"])
        
        # Check enemy statuses
        enemy1_poisoned = enemy1.has_status_condition(StatusType.POISON)
        enemy2_stunned = enemy2.is_stunned()
        
        self.log_test("Round 1 - Enemy Statuses", 
                     enemy1_poisoned and enemy2_stunned,
                     f"Enemy1 poisoned: {enemy1_poisoned}, Enemy2 stunned: {enemy2_stunned}")
        
        # Simulate combat round 2
        print("🔴 Combat Round 2:")
        
        # Process status effects
        effects1 = enemy1.process_status_effects(2)
        effects2 = enemy2.process_status_effects(2)
        
        poison_damage = effects1["damage_dealt"]
        stun_message = any("stunned" in msg.lower() for msg in effects2["messages"])
        
        self.log_test("Round 2 - Status Effects", 
                     poison_damage > 0 and stun_message,
                     f"Poison damage: {poison_damage}, Stun message: {stun_message}")
        
        # Player uses regeneration aura
        player.add_equipped_ability("Regeneration Aura")
        result3 = player.use_equipped_ability("Regeneration Aura", None, 2)
        self.log_test("Round 2 - Regeneration Aura", result3["success"], result3["message"])
        
        # Check player regeneration
        player_has_regen = player.has_status_condition(StatusType.REGENERATING)
        self.log_test("Round 2 - Player Regeneration", player_has_regen, "Player should have regeneration")
        
        # Simulate combat round 3
        print("🔴 Combat Round 3:")
        
        # Process all status effects
        player_effects = player.process_status_effects(3)
        enemy1_effects = enemy1.process_status_effects(3)
        enemy2_effects = enemy2.process_status_effects(3)
        
        # Check if stun expired
        enemy2_still_stunned = enemy2.is_stunned()
        self.log_test("Round 3 - Stun Expiration", not enemy2_still_stunned, "Stun should have expired")
        
        # Check regeneration healing
        player_healing = player_effects["healing_done"]
        self.log_test("Round 3 - Regeneration Healing", player_healing > 0, f"Healing: {player_healing}")
    
    def test_status_edge_cases(self):
        """Test status condition edge cases"""
        print("\n🧪 Testing Status Condition Edge Cases...")
        print("-" * 50)
        
        player = Player("Edge Case Player")
        
        # Test applying status to defeated player
        player.take_damage(100)  # Defeat player
        self.log_test("Player Defeated", not player.is_alive(), "Player should be defeated")
        
        poison = create_poison(duration=2, intensity=1)
        result = player.apply_status_condition(poison, 1)
        
        # Status should still be applied even to defeated player
        self.log_test("Status on Defeated Player", result["success"], "Status should apply to defeated player")
        
        # Test processing effects on defeated player
        effects = player.process_status_effects(2)
        self.log_test("Effects on Defeated Player", len(effects["messages"]) > 0, "Effects should still process")
        
        # Test clearing all statuses
        player.clear_all_status_conditions()
        active_statuses = player.get_active_status_conditions()
        status_count = len(active_statuses)
        self.log_test("Clear All Statuses", status_count == 0, f"Status count: {status_count}")
        
        # Test applying status with 0 duration
        instant_poison = create_poison(duration=0, intensity=1)
        result = player.apply_status_condition(instant_poison, 3)
        
        # Status should be applied but expire immediately
        self.log_test("Zero Duration Status", result["success"], "Zero duration status should be applied")
        
        effects = player.process_status_effects(4)
        expired_statuses = effects["statuses_removed"]
        self.log_test("Zero Duration Expiration", StatusType.POISON in expired_statuses, "Should expire immediately")
        
        # Test applying status with 0 intensity
        no_effect_poison = create_poison(duration=2, intensity=0)
        result = player.apply_status_condition(no_effect_poison, 5)
        
        self.log_test("Zero Intensity Status", result["success"], "Zero intensity status should be applied")
        
        effects = player.process_status_effects(6)
        damage_dealt = effects["damage_dealt"]
        self.log_test("Zero Intensity Effect", damage_dealt == 0, f"Damage dealt: {damage_dealt}")
    
    def run_all_tests(self):
        """Run all combat scenario tests"""
        print("🚀 Starting Status Conditions Combat Scenario Tests...")
        print("=" * 60)
        
        try:
            # Run all test categories
            self.test_multi_status_combat()
            self.test_status_immunity_edge_cases()
            self.test_status_duration_mechanics()
            self.test_status_intensity_effects()
            self.test_status_combat_integration()
            self.test_status_edge_cases()
            
            # Print summary
            self.print_summary()
            
            return True
            
        except Exception as e:
            print(f"\n❌ Test suite failed with error: {e}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Main test function"""
    test_env = CombatScenarioTest()
    success = test_env.run_all_tests()
    
    if success:
        print("\n🎉 All combat scenario tests completed!")
    else:
        print("\n❌ Combat scenario test suite failed!")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 