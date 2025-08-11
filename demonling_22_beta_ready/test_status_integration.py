#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Status Conditions Integration Test
=================================

This file tests the status condition system in the context of the actual game,
including quest combat, minion interactions, and real gameplay scenarios.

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
from game.quest_system import QuestSystem


class StatusIntegrationTest:
    """
    Status Integration Test Class
    ============================
    
    This class tests status conditions in the context of the actual game.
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
        print("📊 STATUS INTEGRATION TEST SUMMARY")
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
    
    def test_status_in_quest_combat(self):
        """Test status conditions in quest combat scenarios"""
        print("🧪 Testing Status Conditions in Quest Combat...")
        print("-" * 50)
        
        # Create a player and quest system
        player = Player("Integration Player")
        quest_system = QuestSystem()
        
        # Give player status abilities
        player.abilities.extend([
            "Poison Strike", "Stun Strike", "Weaken Strike", 
            "Regeneration Aura", "Vulnerable Strike", "Burning Strike"
        ])
        player.current_mana = 100  # Give plenty of mana
        
        # Simulate a quest combat scenario
        print("🔴 Quest Combat Simulation:")
        
        # Create enemies for a quest
        enemies = [
            Enemy("goblin"),
            Enemy("goblin")
        ]
        
        # Round 1: Player applies status effects
        print("   Round 1: Applying Status Effects")
        
        # Player uses poison strike on first enemy
        player.add_equipped_ability("Poison Strike")
        result1 = player.use_equipped_ability("Poison Strike", enemies[0], 1)
        self.log_test("Quest Round 1 - Poison Strike", result1["success"], result1["message"])
        
        # Player uses stun strike on second enemy
        player.add_equipped_ability("Stun Strike")
        result2 = player.use_equipped_ability("Stun Strike", enemies[1], 1)
        self.log_test("Quest Round 1 - Stun Strike", result2["success"], result2["message"])
        
        # Player uses regeneration aura on self
        player.add_equipped_ability("Regeneration Aura")
        result3 = player.use_equipped_ability("Regeneration Aura", None, 1)
        self.log_test("Quest Round 1 - Regeneration Aura", result3["success"], result3["message"])
        
        # Check status applications
        enemy1_poisoned = enemies[0].has_status_condition(StatusType.POISON)
        enemy2_stunned = enemies[1].is_stunned()
        player_has_regen = player.has_status_condition(StatusType.REGENERATING)
        
        self.log_test("Quest Round 1 - Status Check", 
                     enemy1_poisoned and enemy2_stunned and player_has_regen,
                     f"Enemy1 poisoned: {enemy1_poisoned}, Enemy2 stunned: {enemy2_stunned}, Player regen: {player_has_regen}")
        
        # Round 2: Process status effects
        print("   Round 2: Processing Status Effects")
        
        # Process all status effects
        player_effects = player.process_status_effects(2)
        enemy1_effects = enemies[0].process_status_effects(2)
        enemy2_effects = enemies[1].process_status_effects(2)
        
        # Check poison damage
        poison_damage = enemy1_effects["damage_dealt"]
        self.log_test("Quest Round 2 - Poison Damage", poison_damage > 0, f"Poison damage: {poison_damage}")
        
        # Check regeneration healing
        player_healing = player_effects["healing_done"]
        self.log_test("Quest Round 2 - Regeneration", player_healing > 0, f"Player healing: {player_healing}")
        
        # Check stun effect
        stun_message = any("stunned" in msg.lower() for msg in enemy2_effects["messages"])
        self.log_test("Quest Round 2 - Stun Effect", stun_message, "Stun effect should be active")
        
        # Round 3: Status expiration and new effects
        print("   Round 3: Status Expiration and New Effects")
        
        # Player uses burning strike on first enemy
        player.add_equipped_ability("Burning Strike")
        result4 = player.use_equipped_ability("Burning Strike", enemies[0], 3)
        self.log_test("Quest Round 3 - Burning Strike", result4["success"], result4["message"])
        
        # Check if burning was applied
        enemy1_burning = enemies[0].has_status_condition(StatusType.BURNING)
        self.log_test("Quest Round 3 - Burning Applied", enemy1_burning, "Enemy should have burning status")
        
        # Process effects again
        player_effects = player.process_status_effects(3)
        enemy1_effects = enemies[0].process_status_effects(3)
        enemy2_effects = enemies[1].process_status_effects(3)
        
        # Check if stun expired
        enemy2_still_stunned = enemies[1].is_stunned()
        self.log_test("Quest Round 3 - Stun Expiration", not enemy2_still_stunned, "Stun should have expired")
        
        # Check burning damage
        burning_damage = enemy1_effects["damage_dealt"]
        self.log_test("Quest Round 3 - Burning Damage", burning_damage > 0, f"Burning damage: {burning_damage}")
        
        # Check if enemy has poison (burning may have expired or not applied)
        enemy1_poisoned = enemies[0].has_status_condition(StatusType.POISON)
        self.log_test("Quest Round 3 - Poison Persistence", 
                     enemy1_poisoned,
                     f"Enemy1 poisoned: {enemy1_poisoned}")
    
    def test_status_with_minions(self):
        """Test status conditions with minion interactions"""
        print("\n🧪 Testing Status Conditions with Minions...")
        print("-" * 50)
        
        # Create a player with minions
        player = Player("Minion Player")
        
        # Add minions to player
        player.add_minion("goblin")
        player.add_minion("goblin")
        
        # Get minion IDs
        minions = player.get_all_minions()
        minion1_id = minions[0]["id"]
        minion2_id = minions[1]["id"]
        
        self.log_test("Minion Setup", len(minions) == 2, f"Player has {len(minions)} minions")
        
        # Test minion combat abilities with status effects
        print("🔴 Minion Combat Status Testing:")
        
        # Give minions status abilities
        player.set_minion_combat_ability(minion1_id, "Poison Strike")
        player.set_minion_combat_ability(minion2_id, "Stun Strike")
        
        # Create enemy for minion to attack
        enemy = Enemy("goblin")
        
        # Simulate minion using abilities (this would normally be done in combat)
        # For testing, we'll directly apply status conditions
        poison_strike = create_poison(duration=2, intensity=1)
        result1 = enemy.apply_status_condition(poison_strike, 3)
        self.log_test("Minion Poison Strike Effect", result1["success"], "Enemy should be poisoned")
        
        stun_strike = create_stun(duration=1, intensity=1)
        result2 = enemy.apply_status_condition(stun_strike, 3)
        self.log_test("Minion Stun Strike Effect", result2["success"], "Enemy should be stunned")
        
        # Check enemy statuses
        enemy_poisoned = enemy.has_status_condition(StatusType.POISON)
        enemy_stunned = enemy.is_stunned()
        
        self.log_test("Enemy Status from Minions", 
                     enemy_poisoned and enemy_stunned,
                     f"Enemy poisoned: {enemy_poisoned}, stunned: {enemy_stunned}")
        
        # Test minion damage and healing
        print("   Testing Minion Damage and Healing:")
        
        # Test minion taking damage
        initial_hp = minions[0]["current_hp"]
        player.minion_take_damage(minion1_id, 5)
        new_hp = player.get_minion_by_id(minion1_id)["current_hp"]
        
        self.log_test("Minion Damage", new_hp < initial_hp, f"HP: {initial_hp} → {new_hp}")
        
        # Test minion healing
        player.heal_minion(minion1_id, 3)
        healed_hp = player.get_minion_by_id(minion1_id)["current_hp"]
        
        self.log_test("Minion Healing", healed_hp > new_hp, f"HP: {new_hp} → {healed_hp}")
        
        # Test minion leveling and status persistence
        print("   Testing Minion Leveling:")
        
        # Give minion experience to level up
        player.minion_gain_experience(minion1_id, 50)
        minion1_after_xp = player.get_minion_by_id(minion1_id)
        
        self.log_test("Minion Experience Gain", minion1_after_xp["level"] > 1, f"Level: {minion1_after_xp['level']}")
        
        # Check that minion stats increased
        self.log_test("Minion Stat Growth", 
                     minion1_after_xp["max_hp"] > minions[0]["max_hp"],
                     f"Max HP: {minions[0]['max_hp']} → {minion1_after_xp['max_hp']}")
    
    def test_status_persistence_across_saves(self):
        """Test that status conditions persist correctly across save/load"""
        print("\n🧪 Testing Status Persistence Across Saves...")
        print("-" * 50)
        
        # Create a player and apply status conditions
        player = Player("Save Test Player")
        
        # Apply multiple status conditions
        poison = create_poison(duration=5, intensity=2)
        regen = create_regeneration(duration=3, intensity=1)
        protected = create_protected(duration=4, intensity=1)
        
        result1 = player.apply_status_condition(poison, 1)
        result2 = player.apply_status_condition(regen, 1)
        result3 = player.apply_status_condition(protected, 1)
        
        self.log_test("Apply Statuses for Save", 
                     result1["success"] and result2["success"] and result3["success"],
                     "All statuses applied successfully")
        
        # Check status count before save
        active_statuses = player.get_active_status_conditions()
        status_count_before = len(active_statuses)
        self.log_test("Status Count Before Save", status_count_before == 3, f"Status count: {status_count_before}")
        
        # Save player data
        save_data = player.save_game()
        self.log_test("Save Player Data", "status_manager" in save_data, "Status manager data should be saved")
        
        # Create new player and load data
        new_player = Player("Load Test Player")
        new_player.load_game(save_data)
        
        # Check status count after load
        active_statuses_after = new_player.get_active_status_conditions()
        status_count_after = len(active_statuses_after)
        self.log_test("Status Count After Load", status_count_after == 3, f"Status count: {status_count_after}")
        
        # Check specific statuses
        has_poison = new_player.has_status_condition(StatusType.POISON)
        has_regen = new_player.has_status_condition(StatusType.REGENERATING)
        has_protected = new_player.has_status_condition(StatusType.PROTECTED)
        
        self.log_test("Specific Statuses After Load", 
                     has_poison and has_regen and has_protected,
                     f"Poison: {has_poison}, Regen: {has_regen}, Protected: {has_protected}")
        
        # Process effects to ensure they still work
        effects = new_player.process_status_effects(2)
        damage_dealt = effects["damage_dealt"]
        healing_done = effects["healing_done"]
        
        self.log_test("Status Effects After Load", 
                     damage_dealt > 0 and healing_done > 0,
                     f"Damage: {damage_dealt}, Healing: {healing_done}")
    
    def test_status_ability_integration(self):
        """Test status condition abilities in the context of the game"""
        print("\n🧪 Testing Status Ability Integration...")
        print("-" * 50)
        
        # Create player and enemy
        player = Player("Ability Player")
        enemy = Enemy("goblin")
        
        # Give player various status abilities
        status_abilities = [
            "Poison Strike", "Stun Strike", "Weaken Strike", 
            "Vulnerable Strike", "Regeneration Aura", "Burning Strike",
            "Energize Aura", "Protection Aura"
        ]
        
        player.abilities.extend(status_abilities)
        player.current_mana = 200  # Give plenty of mana
        
        self.log_test("Status Abilities Setup", len(player.abilities) >= len(status_abilities), 
                     f"Player has {len(player.abilities)} abilities")
        
        # Test each status ability
        print("🔴 Testing Status Abilities:")
        
        test_results = []
        
        # Test Poison Strike
        player.add_equipped_ability("Poison Strike")
        result = player.use_equipped_ability("Poison Strike", enemy, 1)
        test_results.append(("Poison Strike", result["success"], enemy.has_status_condition(StatusType.POISON)))
        
        # Test Stun Strike
        player.add_equipped_ability("Stun Strike")
        result = player.use_equipped_ability("Stun Strike", enemy, 1)
        test_results.append(("Stun Strike", result["success"], enemy.is_stunned()))
        
        # Test Weaken Strike
        player.add_equipped_ability("Weaken Strike")
        result = player.use_equipped_ability("Weaken Strike", enemy, 1)
        test_results.append(("Weaken Strike", result["success"], enemy.has_status_condition(StatusType.WEAKENED)))
        
        # Test Vulnerable Strike
        player.add_equipped_ability("Vulnerable Strike")
        result = player.use_equipped_ability("Vulnerable Strike", enemy, 1)
        test_results.append(("Vulnerable Strike", result["success"], enemy.has_status_condition(StatusType.VULNERABLE)))
        
        # Test Regeneration Aura
        player.add_equipped_ability("Regeneration Aura")
        result = player.use_equipped_ability("Regeneration Aura", None, 1)
        test_results.append(("Regeneration Aura", result["success"], player.has_status_condition(StatusType.REGENERATING)))
        
        # Test Burning Strike
        player.add_equipped_ability("Burning Strike")
        result = player.use_equipped_ability("Burning Strike", enemy, 1)
        test_results.append(("Burning Strike", result["success"], enemy.has_status_condition(StatusType.BURNING)))
        
        # Test Energize Aura
        player.add_equipped_ability("Energize Aura")
        result = player.use_equipped_ability("Energize Aura", None, 1)
        test_results.append(("Energize Aura", result["success"], player.has_status_condition(StatusType.ENERGIZED)))
        
        # Test Protection Aura
        player.add_equipped_ability("Protection Aura")
        result = player.use_equipped_ability("Protection Aura", None, 1)
        test_results.append(("Protection Aura", result["success"], player.has_status_condition(StatusType.PROTECTED)))
        
        # Log all test results
        for ability_name, success, status_applied in test_results:
            self.log_test(f"Ability: {ability_name}", success and status_applied, 
                         f"Success: {success}, Status Applied: {status_applied}")
        
        # Test ability cooldowns
        print("   Testing Ability Cooldowns:")
        
        # Try to use an ability again (should be on cooldown)
        result = player.use_equipped_ability("Poison Strike", enemy, 2)
        self.log_test("Ability Cooldown", not result["success"], "Ability should be on cooldown")
        
        # Check cooldown status
        is_on_cooldown = player.is_ability_on_cooldown("Poison Strike")
        self.log_test("Cooldown Status", is_on_cooldown, "Ability should be on cooldown")
        
        # Reduce cooldowns and try again
        player.reduce_ability_cooldowns()
        result = player.use_equipped_ability("Poison Strike", enemy, 3)
        self.log_test("After Cooldown Reduction", result["success"], "Ability should work after cooldown reduction")
    
    def run_all_tests(self):
        """Run all integration tests"""
        print("🚀 Starting Status Conditions Integration Tests...")
        print("=" * 60)
        
        try:
            # Run all test categories
            self.test_status_in_quest_combat()
            self.test_status_with_minions()
            self.test_status_persistence_across_saves()
            self.test_status_ability_integration()
            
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
    test_env = StatusIntegrationTest()
    success = test_env.run_all_tests()
    
    if success:
        print("\n🎉 All integration tests completed!")
    else:
        print("\n❌ Integration test suite failed!")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 