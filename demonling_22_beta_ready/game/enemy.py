# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Enemy Module
=================================

This module defines the Enemy class for combat encounters.
Enemies have stats, AI behavior, and can be defeated by the player.

Author: Beginner Developer
Date: 2025
"""

import random
import time

# Import status condition system
from .status_conditions import StatusManager, StatusType, create_poison, create_bleeding, create_burning, create_stun, create_weakened, create_vulnerable


class Enemy:
    """
    Enemy Class
    ===========
    
    This class represents enemies that the player can fight in combat.
    Each enemy has stats, abilities, and AI behavior patterns.
    """
    
    def __init__(self, enemy_type="goblin"):
        """
        Enemy Constructor
        =================
        
        This method initializes an enemy with stats based on their type.
        
        Parameters:
        - enemy_type: The type of enemy to create (goblin, wolf, bandit, etc.)
        """
        
        # Store the enemy type for reference
        self.enemy_type = enemy_type
        
        # Set base stats based on enemy type
        self.set_stats_by_type(enemy_type)
        
        # Combat state
        self.is_alive = True
        self.current_health = self.max_health
        
        # AI behavior
        self.aggressive = True  # Whether the enemy attacks aggressively
        self.defensive_chance = 0.2  # 20% chance to defend instead of attack
        
        # Initialize status condition system
        self.status_manager = StatusManager()
        
        print(f"Enemy '{self.name}' created! Health: {self.current_health}/{self.max_health}")
    
    def set_stats_by_type(self, enemy_type):
        """
        Set Stats By Type Method
        ========================
        
        This method sets the enemy's stats based on their type.
        
        Parameters:
        - enemy_type: The type of enemy to configure
        """
        
        # Default stats (goblin)
        self.name = "Goblin"
        self.max_health = 30
        self.attack = 8
        self.defense = 3
        # self.agility = 6  # Agility removed
        self.experience_reward = 15
        self.gold_reward = 5
        self.minion_targeting_chance = 0.3  # 30% chance to target minions (default)
        
        # Override stats based on enemy type
        if enemy_type == "baby_rat":
            self.name = "Baby Rat"
            self.max_health = 1
            self.attack = 0
            self.defense = 0
            # self.agility = 3  # Agility removed
            self.experience_reward = 10
            self.gold_reward = 2
            self.minion_targeting_chance = 0.1  # 10% chance - very weak, focuses on player
            
        elif enemy_type == "training_dummy":
            self.name = "Training Dummy"
            self.max_health = 5
            self.attack = 0
            self.defense = 0
            # self.agility = 1  # Agility removed
            self.experience_reward = 20
            self.gold_reward = 2
            self.minion_targeting_chance = 0.0  # 0% chance - training dummy doesn't target minions
            
        elif enemy_type == "baby_squirrel":
            self.name = "Baby Squirrel"
            self.max_health = 5
            self.attack = 1
            self.defense = 1
            # self.agility = 5  # Agility removed
            self.experience_reward = 20
            self.gold_reward = 3
            self.minion_targeting_chance = 0.15  # 15% chance - weak, mostly targets player
            
        elif enemy_type == "tiny_mushroom":
            self.name = "Tiny Mushroom"
            self.max_health = 5
            self.attack = 1
            self.defense = 1
            # self.agility = 3  # Agility removed
            self.experience_reward = 20
            self.gold_reward = 4
            self.minion_targeting_chance = 0.15  # 15% chance - weak, mostly targets player
            
        elif enemy_type == "goblin":
            self.name = "Goblin"
            self.max_health = 12
            self.attack = 5
            self.defense = 1
            # self.agility = 6  # Agility removed
            self.experience_reward = 30
            self.gold_reward = 12
            self.minion_targeting_chance = 0.3  # 30% chance - standard targeting
            
        elif enemy_type == "goblin_king":
            self.name = "Goblin King"
            self.max_health = 35
            self.attack = 9
            self.defense = 3
            # self.agility = 6  # Agility removed
            self.experience_reward = 80
            self.gold_reward = 35
            self.minion_targeting_chance = 0.4  # 40% chance - boss, more tactical
            
        elif enemy_type == "wolf":
            self.name = "Wolf"
            self.max_health = 45
            self.attack = 12
            self.defense = 2
            # self.agility = 10  # Agility removed
            self.experience_reward = 25
            self.gold_reward = 8
            self.minion_targeting_chance = 0.35  # 35% chance - aggressive predator
            
        elif enemy_type == "bandit":
            self.name = "Bandit"
            self.max_health = 60
            self.attack = 15
            self.defense = 8
            # self.agility = 7  # Agility removed
            self.experience_reward = 35
            self.gold_reward = 15
            self.minion_targeting_chance = 0.25  # 25% chance - intelligent, focuses on player
            
        elif enemy_type == "rat":
            self.name = "Giant Rat"
            self.max_health = 20
            self.attack = 6
            self.defense = 1
            # self.agility = 8  # Agility removed
            self.experience_reward = 10
            self.gold_reward = 2
            self.minion_targeting_chance = 0.2  # 20% chance - animalistic, some targeting
            
        elif enemy_type == "none":
            # For tutorial quests that don't require combat
            self.name = "Training Dummy"
            self.max_health = 1
            self.attack = 0
            self.defense = 0
            # self.agility = 1  # Agility removed
            self.experience_reward = 0
            self.gold_reward = 0
            self.is_alive = False  # Already defeated
            
        elif enemy_type == "bat":
            self.name = "Giant Bat"
            self.max_health = 40
            self.attack = 10
            self.defense = 4
            # self.agility = 12  # Agility removed
            self.experience_reward = 20
            self.gold_reward = 10
            
        elif enemy_type == "dark_elf":
            self.name = "Dark Elf"
            self.max_health = 70
            self.attack = 16
            self.defense = 7
            # self.agility = 10  # Agility removed
            self.experience_reward = 45
            self.gold_reward = 20
            
        elif enemy_type == "skeleton":
            self.name = "Skeleton"
            self.max_health = 40
            self.attack = 12
            self.defense = 5
            self.experience_reward = 30
            self.gold_reward = 8
            self.minion_targeting_chance = 0.3  # 30% chance - standard targeting
            
        elif enemy_type == "frost_giant":
            self.name = "Frost Giant"
            self.max_health = 120
            self.attack = 25
            self.defense = 12
            # self.agility = 4  # Agility removed
            self.experience_reward = 60
            self.gold_reward = 35
            
        elif enemy_type == "young_dragon":
            self.name = "Young Dragon"
            self.max_health = 150
            self.attack = 30
            self.defense = 15
            # self.agility = 8  # Agility removed
            self.experience_reward = 100
            self.gold_reward = 60
            
        else:
            # Unknown enemy type, use default stats
            print(f"⚠️ Unknown enemy type: {enemy_type}, using default stats")
    
    def take_damage(self, damage):
        """
        Take Damage Method
        ==================
        
        This method handles the enemy taking damage from the player.
        
        Parameters:
        - damage: The amount of damage to take
        
        Returns:
        - dict: Damage result information with message and alive status
        """
        
        # print(f"DEBUG: Enemy {self.name} taking {damage} damage. Health before: {self.current_health}/{self.max_health}")  # Debug removed
        
        # Apply damage
        self.current_health -= damage
        
        # Ensure health doesn't go below 0
        if self.current_health < 0:
            self.current_health = 0
        
        # print(f"DEBUG: Enemy {self.name} health after damage: {self.current_health}/{self.max_health}")  # Debug removed
        
        # Check if enemy is defeated
        if self.current_health <= 0:
            self.is_alive = False
            return {
                "alive": False,
                "message": f"💀 {self.name} has been defeated!"
            }
        
        return {
            "alive": True,
            "message": f"💥 {self.name} takes {damage} damage! Health: {self.current_health}/{self.max_health}"
        }
    
    def attack_player(self, player):
        """
        Attack Player Method
        ====================
        
        This method handles the enemy attacking the player.
        
        Parameters:
        - player: The player object to attack
        
        Returns:
        - dict: Attack result information
        """
        
        if not self.is_alive:
            return {"success": False, "message": f"{self.name} is defeated and cannot attack"}
        
        # Special behavior for Training Dummy - never deals damage
        if self.enemy_type == "training_dummy":
            return {
                "success": True,
                "damage": 0,
                "message": f"{self.name} swings harmlessly at you!"
            }
        
        # Calculate base damage
        base_damage = self.attack
        
        # Add some randomness to damage
        damage_variation = random.randint(-2, 2)
        final_damage = max(1, base_damage + damage_variation)  # Minimum 1 damage
        
        # Damage cap for early game enemies to prevent devastating spikes
        if self.enemy_type == "baby_squirrel":
            final_damage = min(final_damage, 1)  # Cap at 1 damage for Baby Squirrel
        elif self.enemy_type == "tiny_mushroom":
            final_damage = min(final_damage, 1)  # Cap at 1 damage for Tiny Mushroom
        
        # Apply damage to player (pass self as attacker for counter shield effects)
        player.take_damage(final_damage, self)
        
        return {
            "success": True,
            "damage": final_damage,
            "message": f"{self.name} attacks for {final_damage} damage!"
        }
    
    def defend(self):
        """
        Defend Method
        =============
        
        This method handles the enemy defending (reduces incoming damage).
        
        Returns:
        - dict: Defense result information
        """
        
        if not self.is_alive:
            return {"success": False, "message": f"{self.name} is defeated and cannot defend"}
        
        # Special behavior for Training Dummy - never defends
        if self.enemy_type == "training_dummy":
            return {
                "success": True,
                "defense_bonus": 0.0,
                "message": f"{self.name} stands motionless, offering no defense!"
            }
        
        # Defending reduces incoming damage by 50%
        self.defense_bonus = 0.5
        
        return {
            "success": True,
            "defense_bonus": self.defense_bonus,
            "message": f"{self.name} takes a defensive stance!"
        }
    
    def choose_action(self, player):
        """
        Choose Action Method
        ====================
        
        This method determines what action the enemy will take.
        Basic AI: mostly attack, sometimes defend.
        
        Parameters:
        - player: The player object (for future AI decisions)
        
        Returns:
        - str: The chosen action ('attack' or 'defend')
        """
        
        # Simple AI: mostly attack, sometimes defend
        if random.random() < self.defensive_chance:
            return "defend"
        else:
            return "attack"
    
    def get_status(self):
        """
        Get Status Method
        =================
        
        This method returns a formatted status string for the enemy.
        
        Returns:
        - str: Formatted enemy status
        """
        
        status = f"""
[ENEMY] {self.name}
Health: {self.current_health}/{self.max_health}
Attack: {self.attack}
Defense: {self.defense}
"""
        return status
    
    def get_rewards(self):
        """
        Get Rewards Method
        ==================
        
        This method returns the rewards for defeating this enemy.
        
        Returns:
        - dict: Reward information
        """
        
        return {
            "experience": self.experience_reward,
            "gold": self.gold_reward,
            "message": f"Defeated {self.name}!"
        }
    
    # ============================================================================
    # STATUS CONDITION METHODS
    # ============================================================================
    
    def apply_status_condition(self, status_condition, combat_round):
        """
        Apply Status Condition Method
        =============================
        
        This method applies a status condition to the enemy.
        
        Parameters:
        - status_condition: The StatusCondition to apply
        - combat_round: Current combat round number
        
        Returns:
        - dict: Result with success status and messages
        """
        return self.status_manager.apply_status(status_condition, self, combat_round)
    
    def remove_status_condition(self, status_type):
        """
        Remove Status Condition Method
        ==============================
        
        This method removes a specific status condition from the enemy.
        
        Parameters:
        - status_type: The type of status condition to remove
        
        Returns:
        - bool: True if status was removed, False if it wasn't active
        """
        return self.status_manager.remove_status(status_type, self)
    
    def clear_all_status_conditions(self):
        """
        Clear All Status Conditions Method
        ===================================
        
        This method removes all active status conditions from the enemy.
        
        Returns:
        - int: Number of statuses removed
        """
        return self.status_manager.clear_all_statuses(self)
    
    def process_status_effects(self, combat_round):
        """
        Process Status Effects Method
        =============================
        
        This method processes all active status conditions for the enemy's turn.
        Called at the beginning of the enemy's turn in combat.
        
        Parameters:
        - combat_round: Current combat round number
        
        Returns:
        - dict: Combined effect results from all status conditions
        """
        return self.status_manager.process_turn_effects(self, combat_round)
    
    def has_status_condition(self, status_type):
        """
        Has Status Condition Method
        ===========================
        
        This method checks if the enemy has a specific status condition.
        
        Parameters:
        - status_type: The type of status condition to check for
        
        Returns:
        - bool: True if the status is active
        """
        return self.status_manager.has_status(status_type)
    
    def get_active_status_conditions(self):
        """
        Get Active Status Conditions Method
        ====================================
        
        This method returns all currently active status conditions.
        
        Returns:
        - dict: Dictionary of status_type -> StatusCondition
        """
        return self.status_manager.get_active_statuses()
    
    def get_status_display_info(self, combat_round=None):
        """
        Get Status Display Info Method
        ==============================
        
        This method returns formatted information about active status conditions
        for display in the UI.
        
        Parameters:
        - combat_round: Current combat round (optional, for calculating remaining duration)
        
        Returns:
        - list: List of dictionaries with status display information
        """
        return self.status_manager.get_status_display_info(combat_round)
    
    def get_modified_stats(self):
        """
        Get Modified Stats Method
        =========================
        
        This method returns the enemy's stats with all status condition modifiers applied.
        
        Returns:
        - dict: Dictionary with modified stats
        """
        base_stats = {
            "attack": self.attack,
            "defense": self.defense
        }
        
        # Apply status condition modifiers
        for status_type, status_condition in self.status_manager.active_statuses.items():
            stat_modifiers = status_condition.get_stat_modifiers()
            for stat, modifier in stat_modifiers.items():
                if stat in base_stats:
                    base_stats[stat] += modifier
        
        return base_stats
    
    def is_stunned(self):
        """
        Is Stunned Method
        =================
        
        This method checks if the enemy is currently stunned and cannot act.
        
        Returns:
        - bool: True if the enemy is stunned
        """
        return self.has_status_condition(StatusType.STUNNED)
    
    def is_silenced(self):
        """
        Is Silenced Method
        ==================
        
        This method checks if the enemy is currently silenced and cannot use abilities.
        
        Returns:
        - bool: True if the enemy is silenced
        """
        return self.has_status_condition(StatusType.SILENCED)
    



# Example usage and testing
if __name__ == "__main__":
    """
    Test Code Block
    ===============
    
    This block contains test code that runs when this file is executed directly.
    It tests the enemy functionality.
    """
    
    print("Testing Enemy System...")  # Test message
    
    # Test different enemy types
    enemy_types = ["goblin", "wolf", "bandit", "bat", "rat"]
    
    for enemy_type in enemy_types:
        enemy = Enemy(enemy_type)
        print(f"Created {enemy.name}: {enemy.get_status()}")
        
        # Test taking damage
        damage_taken = enemy.take_damage(10)
        print(f"Enemy alive after damage: {enemy.is_alive}")
        
        # Test rewards
        rewards = enemy.get_rewards()
        print(f"Rewards: {rewards['experience']} XP, {rewards['gold']} Gold")
        print("-" * 40)
    
    print("Enemy system test completed!")  # Test completion message 