# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Player Character Module
===========================================

This module contains the Player class which represents the main character
that the player controls in the game. It handles all player-related data
including stats, inventory, position, and actions.

Author: Beginner Developer
Date: 2025
"""

# Import the base class for all Kivy widgets
from kivy.uix.widget import Widget

# Import the Image widget for displaying character sprites
from kivy.uix.image import Image

# Import json for saving and loading player data
import json

# Import os for file path operations
import os

# Import random for random number generation (used in combat, etc.)
import random

# Import time for tracking play time and cooldowns
import time

# Import evolution grid system
from .evolution_grid import EvolutionGrid

# Import inventory system
from .inventory import Inventory

# Import status condition system
from .status_conditions import StatusManager, StatusType, create_poison, create_bleeding, create_burning, create_stun, create_weakened, create_vulnerable, create_regeneration, create_energized, create_protected


class Player:
    """
    Player Class
    ===========
    
    This class represents the main character that the player controls.
    It stores all the character's attributes, stats, inventory, and current state.
    
    Attributes:
    - name: The character's name
    - level: Current character level (starts at 0)
    - experience: Current experience points
    - health: Current health points
    - max_health: Maximum health points
    - mana: Current mana points (for magic)
    - max_mana: Maximum mana points
    - strength: Physical attack power
    - defense: Physical defense power
    - magic: Magical attack power
    - magic_defense: Magical defense power
    - speed: Determines turn order in combat
    - gold: Money for buying items
    - inventory: List of items the player owns
    - equipment: Currently equipped items
    - position: Current location in the game world
    """
    
    def __init__(self, name="Demonling"):
        """
        Player Constructor
        ==================
        
        This method initializes a new demonling character with starting values.
        The demonling starts at level 0 with minimal stats - they must rise from nothing.
        
        Parameters:
        - name: The character's name (default: "Demonling")
        """
        
        # Basic character information
        self.name = name  # The character's name
        self.level = 0    # Starting level (demonlings start at level 0 - nothing!)
        
        # Experience system
        self.experience = 0        # Current experience points (starts at 0)
        
        # Load experience settings from config
        try:
            config_path = os.path.join(os.path.dirname(__file__), "..", "data", "game_config.json")
            with open(config_path, 'r', encoding='utf-8') as file:
                config = json.load(file)
            player_settings = config.get("player_settings", {})
            self.experience_base = player_settings.get("experience_base", 50)
            self.experience_multiplier = player_settings.get("experience_multiplier", 1.1)
        except Exception as e:
            print(f"⚠️ Could not load experience config, using defaults: {e}")
            self.experience_base = 50
            self.experience_multiplier = 1.1
        
        self.experience_to_next = self.experience_base  # Experience needed for first level up
        
        # Health system (no mana in MVP - just health)
        self.current_health = 5        # Current health points (start as weak as possible!)
        self.max_health = 5   # Maximum health points (true level 0 nobody)
        
        # Mana system for combat abilities
        self.current_mana = 0        # Current mana points (starts at 0)
        self.max_mana = 0            # Maximum mana points (based on magic stat)
        self.mana_regen_per_turn = 2  # Mana regenerated per combat turn
        
        # Combat stats (start with minimal stats - must earn everything!)
        # Load starting stats from config
        try:
            config_path = os.path.join(os.path.dirname(__file__), "..", "data", "game_config.json")
            with open(config_path, 'r', encoding='utf-8') as file:
                config = json.load(file)
            player_settings = config.get("player_settings", {})
            self.attack = player_settings.get("starting_attack", 0)  # Load from config, default to 0
        except Exception as e:
            print(f"⚠️ Could not load player config, using defaults: {e}")
            self.attack = 0  # Default to 0 if config loading fails
        
        self.defense = 0       # Physical defense power (start with nothing!)
        # Agility removed - turn order is now fixed: Player => Enemy 1 => Minion 1 => Enemy 2 => Minion 2 => Enemy 3
        self.magic = 0         # Magical attack power (start with nothing!)
        
        # Calculate initial mana based on magic stat
        self._calculate_mana_pool()
        
        # Resources (core game economy)
        self.energy = 10       # Current energy (required for quests)
        self.max_energy = 10   # Maximum energy capacity
        self.energy_regen_rate = 1  # Energy points per hour
        self.last_energy_update = time.time()  # Track when energy was last updated
        
        self.gold = 0          # Starting money (demonlings have nothing!)
        self.soul_shards = 0   # Premium currency (earned from first-time quest completion)
        
        # Initialize inventory system
        self.inventory = Inventory(max_slots=20)  # Start with 20 inventory slots
        
        # Combat items system - items selected for use in combat
        self.combat_items = []  # List of up to 3 items selected for combat
        self.max_combat_items = 3  # Maximum number of items that can be taken into combat
        
        # Combat abilities system - abilities selected for use in combat
        self.equipped_abilities = []  # List of ability names currently equipped for combat
        self.max_ability_slots = 3  # Maximum number of abilities that can be equipped (starts at 3)
        
        # Minion system
        self.minions = []  # All unlocked minions
        self.equipped_minions = []  # Minions selected for combat (max 2)
        self.max_minion_slots = 2  # Maximum number of minions that can be equipped for combat
        
        # Combat ability cooldowns and mana costs
        self.ability_cooldowns = {}  # Track cooldowns: {ability_name: rounds_remaining}
        self.ability_mana_costs = {  # Mana costs for abilities
            # Evolution Grid abilities only
            "Arcane Claw": 3,
            "Retribution Sigil": 4,
            "Fury Strike": 10,
            "Heal": 5,
            "Arcane Shot": 4,
            "Blood Strike": 1,  # Low mana cost but costs HP
            "Counter Shield": 10,
            "Power Attack": 3,
            "Demon Wave": 12,
            # Status condition abilities
            "Poison Strike": 6,
            "Stun Strike": 8,
            "Weaken Strike": 5,
            "Vulnerable Strike": 5,
            "Regeneration Aura": 7,
        }
        self.ability_cooldown_rounds = {  # Cooldown rounds for abilities
            # Evolution Grid abilities only
            "Arcane Claw": 2,
            "Retribution Sigil": 3,
            "Fury Strike": 3,
            "Heal": 4,
            "Arcane Shot": 2,
            "Blood Strike": 0,  # No cooldown but costs HP
            "Counter Shield": 3,
            "Power Attack": 3,
            "Demon Wave": 4,
            # Status condition abilities
            "Poison Strike": 3,
            "Stun Strike": 4,
            "Weaken Strike": 2,
            "Vulnerable Strike": 2,
            "Regeneration Aura": 5,
        }
        
        # Add combat abilities to the abilities list so they can be used
        self.combat_abilities = []  # Start with no combat abilities - they must be unlocked
        
        # Initialize abilities list with evolution grid abilities (these are unlocked through evolution)
        self.abilities = []  # Start with no abilities - they must be unlocked through evolution grid

        # Evolution Grid system
        self.evolution_grid = EvolutionGrid()  # The evolution grid for progression
        self.traits = []       # List of passive traits unlocked through evolution
        
        # Status condition system
        self.status_manager = StatusManager()  # Manages all status conditions (poison, stun, etc.)
        
        # Quest progression
        self.completed_quests = []  # List of completed quest IDs
        self.current_quest_chain = "goblin_gambit_chain"  # Current quest chain
        self.quest_progress = {}  # Track progress in quest chains
        
        # Level progression system
        self.title = "Demonling Spawn"  # Current title based on level
        # Note: self.abilities is already initialized above with combat abilities
        self.milestones_achieved = []  # Track level milestones
        self.total_experience_gained = 0  # Track total XP earned
        
        # Initialize level-based progression
        self._initialize_level_progression()
        
        # Initialize evolution grid system (already initialized above, but ensure it's set up correctly)
        # The evolution grid starts with 0 evolution points for level 0 players
        # Evolution points will be added when the player levels up
        
        # Callback for level-up events (used for conversations)
        self.level_up_callback = None
        
        # Conversation tracking flags
        self.combat_abilities_tutorial_shown = False
        self.quest_board_tutorial_shown = False
        self.goblin_king_intro_shown = False
        
        # List of abilities that trigger the combat abilities tutorial
        self.combat_tutorial_abilities = [
            "Power Attack", "Fury Strike", "Blood Strike", "Heal", 
            "Counter Shield", "Retribution Sigil", "Arcane Shot", "Arcane Claw"
        ]
    
    @property
    def xp(self):
        """Property to access experience points (for compatibility with UI)"""
        return self.experience
    
    def xp_to_next_level(self):
        """Method to get XP needed for next level (for compatibility with UI)"""
        return self.experience_to_next
    
    @property
    def current_energy(self):
        """Property to access current energy (for compatibility with UI)"""
        return self.energy
    
    @current_energy.setter
    def current_energy(self, value):
        """Setter for current energy (for compatibility with UI)"""
        self.energy = max(0, min(value, self.max_energy))
    
    def _initialize_level_progression(self):
        """
        Initialize Level Progression Method
        ===================================
        
        This method sets up the initial level-based progression system,
        including titles, abilities, and milestone tracking.
        """
        
        # Define level-based titles (demonling progression to Demon Lord/Lady)
        self.level_titles = {
            0: "Demonling Spawn",
            1: "Demonling Initiate", 
            2: "Demonling Apprentice",
            3: "Demonling Warrior",
            5: "Demonling Champion",
            7: "Demonling Warlord",
            10: "Demonling Overlord",
            15: "Demonling Archfiend",
            20: "Demonling Prince/Princess",
            25: "Demonling Duke/Duchess",
            30: "Demonling Marquis/Marchioness",
            40: "Demonling Count/Countess",
            50: "Demonling Viscount/Viscountess",
            60: "Demonling Baron/Baroness",
            75: "Demonling Knight",
            90: "Demonling Lord/Lady",
            100: "Demon Lord/Lady"
        }
        
        # Define level-based abilities (special powers unlocked at milestones)
        self.level_abilities = {
            # Placeholder abilities removed - will be replaced with new abilities
            15: "Infernal Regeneration",  # Heal 5 HP per turn in combat
            20: "Dark Mastery",  # +25% experience gain
            25: "Soul Binding",  # Can capture defeated enemies as minions
            30: "Demon Form",    # Transform for massive stat boost
            40: "Infernal Dominion",  # Command lesser demons
            50: "Dark Ascension",     # Permanent stat boost
            75: "Demon Lord's Wrath", # Ultimate ability
            100: "True Demon Lord"    # Master of all demonic powers
        }
        
        # Define level milestones with special rewards
        self.level_milestones = {
            1: {"type": "title", "description": "Earned first title: Demonling Initiate"},
            5: {"type": "energy", "description": "Energy capacity increased!", "bonus": 5},
            10: {"type": "ability", "description": "Unlocked: Demon Rage"},
            15: {"type": "regeneration", "description": "Unlocked: Infernal Regeneration"},
            20: {"type": "experience", "description": "Unlocked: Dark Mastery (+25% XP)"},
            25: {"type": "minions", "description": "Unlocked: Soul Binding (capture enemies)"},
            30: {"type": "transformation", "description": "Unlocked: Demon Form"},
            50: {"type": "ascension", "description": "Unlocked: Dark Ascension"},
            75: {"type": "ultimate", "description": "Unlocked: Demon Lord's Wrath"},
            100: {"type": "mastery", "description": "Achieved: True Demon Lord"}
        }
        
        # Set initial title
        self.title = self.level_titles.get(0, "Demonling Spawn")
        
        # Initialize milestone tracking
        self.milestones_achieved = []
        if self.level >= 0:
            self.milestones_achieved.append(0)  # Starting milestone
    
    def gain_experience(self, amount):
        """
        Gain Experience Method
        ======================
        
        This method adds experience points to the player and checks if they should level up.
        When enough experience is gained, the player levels up and their stats increase.
        
        Parameters:
        - amount: The number of experience points to gain
        
        Returns:
        - bool: True if the player leveled up, False otherwise
        """
        
        # Add the experience points to the player's current experience
        self.experience += amount
        self.total_experience_gained += amount  # Track total XP earned
        
        print(f"Gained {amount} experience points!")  # Debug message
        print(f"Current experience: {self.experience}/{self.experience_to_next}")  # Debug message
        
        # Check if the player has enough experience to level up
        # Keep checking until no more level ups are possible
        leveled_up = False
        while self.experience >= self.experience_to_next:
            # Level up the player
            self.level_up()
            leveled_up = True
        
        return leveled_up  # Return True if any level up occurred
    
    def level_up(self):
        """
        Level Up Method
        ===============
        
        This method handles the level up process, increasing stats and checking for new abilities.
        The demonling grows stronger with each level, gaining new capabilities.
        """
        
        # Subtract the experience used for this level up
        print(f"🔢 XP before level up: {self.experience}/{self.experience_to_next}")
        self.experience -= self.experience_to_next
        print(f"🔢 XP after level up: {self.experience} remaining")
        
        # Increase level
        self.level += 1
        
        # Increase experience needed for next level
        self.experience_to_next = int(self.experience_to_next * self.experience_multiplier)
        
        # Increase stats (demonlings must earn their power!)
        self.max_health += 5  # Small health increase per level
        self.current_health = self.max_health  # Restore health on level up
        
        # Combat stat increases
        self.attack += 1      # Attack increases by 1 per level
        self.defense += 1     # Defense increases by 1 per level
        self.magic += 1       # Magic increases by 1 per level
        
        # Update mana pool based on magic stat
        self._calculate_mana_pool()
        
        # Energy increases every 5 levels
        if self.level % 5 == 0:
            self.max_energy += 5
            self.energy = self.max_energy  # Restore energy on level up
        
        # Update title based on new level
        self._update_title()
        
        # Check for new abilities unlocked at this level
        self._check_new_abilities()
        
        # Check for new milestones achieved at this level
        self._check_milestones()
        
        # Add 1 evolution point per level (flat rate, doesn't scale)
        self.evolution_grid.add_evolution_point(1)
        
        print(f"🔥 LEVEL UP! {self.name} is now level {self.level}!")  # Demon-themed celebration
        print(f"Title: {self.title}")  # Show new title
        print(f"Health: {self.max_health}, Attack: {self.attack}, Defense: {self.defense}, Magic: {self.magic}")  # Show new stats
        print(f"Energy: {self.energy}/{self.max_energy}")  # Show energy status
        print(f"🎯 Evolution Points gained! Total: {self.evolution_grid.evolution_points} (+1 per level)")  # Show evolution points
        
        # Call level-up callback if set (for conversations)
        if self.level_up_callback:
            self.level_up_callback(self.level)
    
    def set_level_up_callback(self, callback):
        """
        Set Level Up Callback Method
        ============================
        
        This method sets a callback function that will be called when the player levels up.
        Used for triggering conversations and other level-up events.
        
        Parameters:
        - callback: Function to call when player levels up (receives level as parameter)
        """
        self.level_up_callback = callback
    
    def _update_title(self):
        """
        Update Title Method
        ===================
        
        This method updates the player's title based on their current level.
        Titles represent the demonling's progression toward becoming a Demon Lord/Lady.
        """
        
        # Find the highest title the player qualifies for
        new_title = self.title  # Default to current title
        
        for level, title in sorted(self.level_titles.items()):
            if self.level >= level:
                new_title = title
        
        # Update title if it changed
        if new_title != self.title:
            self.title = new_title
            print(f"👑 New Title Unlocked: {self.title}")  # Title change notification
    
    def _check_new_abilities(self):
        """
        Check New Abilities Method
        ==========================
        
        This method checks if the player has unlocked any new abilities at their current level.
        """
        
        # Check if current level unlocks any abilities
        if self.level in self.level_abilities:
            ability_name = self.level_abilities[self.level]
            
            # Add ability if not already unlocked
            if ability_name not in self.abilities:
                self.abilities.append(ability_name)
                print(f"⚡ New Ability Unlocked: {ability_name}")  # Ability unlock notification
        
        # Also check for any level-based abilities that should be unlocked based on current level
        for level, ability_name in self.level_abilities.items():
            if level <= self.level and ability_name not in self.abilities:
                self.abilities.append(ability_name)
                print(f"⚡ Level-based Ability Unlocked: {ability_name}")  # Ability unlock notification
    
    def _check_milestones(self):
        """
        Check Milestones Method
        =======================
        
        This method checks if the player has achieved any new level milestones.
        """
        
        # Check if current level is a milestone
        if self.level in self.level_milestones:
            milestone = self.level_milestones[self.level]
            
            # Add milestone if not already achieved
            if self.level not in self.milestones_achieved:
                self.milestones_achieved.append(self.level)
                
                # Apply milestone rewards
                self._apply_milestone_reward(milestone)
                
                print(f"🏆 Milestone Achieved: {milestone['description']}")  # Milestone notification
    
    def _apply_milestone_reward(self, milestone):
        """
        Apply Milestone Reward Method
        =============================
        
        This method applies the rewards for achieving a level milestone.
        
        Parameters:
        - milestone: Dictionary containing milestone information
        """
        
        milestone_type = milestone.get("type", "")
        
        if milestone_type == "energy":
            # Energy capacity bonus
            bonus = milestone.get("bonus", 5)
            self.max_energy += bonus
            self.energy = self.max_energy  # Restore full energy
            print(f"⚡ Energy capacity increased by {bonus}!")
            
        elif milestone_type == "experience":
            # Experience gain bonus (implemented as a flag for now)
            print("📚 Experience gain rate increased!")
            
        elif milestone_type == "regeneration":
            # Combat regeneration ability
            print("💚 Combat regeneration unlocked!")
            
        elif milestone_type == "minions":
            # Minion system unlocked
            print("👥 Minion system unlocked!")
            
        elif milestone_type == "transformation":
            # Demon form transformation
            print("😈 Demon form transformation unlocked!")
            
        elif milestone_type == "ascension":
            # Permanent stat boost
            self.attack += 5
            self.defense += 3
            print("🔥 Dark Ascension: Permanent stat boost applied!")
            
        elif milestone_type == "ultimate":
            # Ultimate ability unlocked
            print("💥 Ultimate ability unlocked!")
            
        elif milestone_type == "mastery":
            # True Demon Lord achieved
            print("👑 TRUE DEMON LORD ACHIEVED! You have mastered all demonic powers!")
    
    def get_title_progression(self):
        """
        Get Title Progression Method
        ============================
        
        This method returns information about the player's title progression.
        
        Returns:
        - dict: Dictionary containing current title and next title information
        """
        
        # Find current title level
        current_title_level = 0
        for level, title in sorted(self.level_titles.items()):
            if self.level >= level:
                current_title_level = level
        
        # Find next title
        next_title_level = None
        next_title = None
        for level, title in sorted(self.level_titles.items()):
            if level > current_title_level:
                next_title_level = level
                next_title = title
                break
        
        return {
            "current_title": self.title,
            "current_title_level": current_title_level,
            "next_title": next_title,
            "next_title_level": next_title_level,
            "levels_to_next_title": next_title_level - self.level if next_title_level else None
        }
    
    def get_ability_progression(self):
        """
        Get Ability Progression Method
        ==============================
        
        This method returns information about the player's ability progression.
        
        Returns:
        - dict: Dictionary containing unlocked and upcoming abilities
        """
        
        unlocked_abilities = []
        upcoming_abilities = []
        
        for level, ability in sorted(self.level_abilities.items()):
            if level <= self.level:
                unlocked_abilities.append({
                    "level": level,
                    "name": ability,
                    "unlocked": True
                })
            else:
                upcoming_abilities.append({
                    "level": level,
                    "name": ability,
                    "unlocked": False
                })
        
        return {
            "unlocked_abilities": unlocked_abilities,
            "upcoming_abilities": upcoming_abilities[:3]  # Show next 3 abilities
        }
    
    def take_damage(self, damage, attacker=None):
        """
        Take Damage Method
        ==================
        
        This method handles the player taking damage from enemies or other sources.
        It reduces the player's health and checks if they have been defeated.
        Also handles counter shield effects that reflect damage back to attackers.
        
        Parameters:
        - damage: The amount of damage to take
        - attacker: The enemy that is attacking (for counter shield effects)
        
        Returns:
        - bool: True if the player is still alive, False if defeated
        """
        
        # Check for Counter Shield effect
        reflected_damage = 0
        if hasattr(self, 'active_effects') and 'counter_shield' in self.active_effects:
            counter_effect = self.active_effects['counter_shield']
            reflected_damage = counter_effect['reflect_damage']
            
            # Remove the counter shield effect after use
            del self.active_effects['counter_shield']
            
            # Apply reflected damage to attacker if provided
            if attacker and hasattr(attacker, 'take_damage'):
                attacker.take_damage(reflected_damage)
                print(f"🛡️ Counter Shield reflects {reflected_damage} damage back to {attacker.name}!")  # Debug message
        
        # Check for Retribution Sigil effect
        retribution_damage = 0
        if hasattr(self, 'active_effects') and 'retribution_sigil' in self.active_effects:
            retribution_effect = self.active_effects['retribution_sigil']
            retribution_damage = retribution_effect['retribution_damage']
            
            # Remove the retribution sigil effect after use
            del self.active_effects['retribution_sigil']
            
            # Apply retribution damage to attacker if provided
            if attacker and hasattr(attacker, 'take_damage'):
                attacker.take_damage(retribution_damage)
                print(f"🔮 Retribution Sigil deals {retribution_damage} magic damage to {attacker.name}!")  # Debug message
        
        # Check for defend bonus effects (Counter Shield, Retribution Sigil)
        defend_bonus = 0
        if hasattr(self, 'active_effects'):
            # Check Counter Shield for defend bonus
            if 'counter_shield' in self.active_effects and self.active_effects['counter_shield'].get('defend_bonus', False):
                defend_bonus += self.defense  # Defend action reduces damage by defense stat
            
            # Check Retribution Sigil for defend bonus
            if 'retribution_sigil' in self.active_effects and self.active_effects['retribution_sigil'].get('defend_bonus', False):
                defend_bonus += self.defense  # Defend action reduces damage by defense stat
        
        # Calculate actual damage taken (considering defense and defend bonus)
        # Formula: damage - (defense / 2) - defend_bonus with a minimum of 1 damage
        actual_damage = max(1, damage - (self.defense // 2) - defend_bonus)
        
        # Reduce the player's health by the calculated damage
        self.current_health -= actual_damage
        
        # Ensure health doesn't go below 0
        if self.current_health < 0:
            self.current_health = 0
        
        print(f"💔 {self.name} took {actual_damage} damage!")  # Debug message
        print(f"Health: {self.current_health}/{self.max_health}")  # Show current health
        
        # Check if the player has been defeated (health reaches 0)
        if self.current_health <= 0:
            print(f"💀 {self.name} has been defeated!")  # Defeat message
            return False  # Return False to indicate defeat
        
        return True  # Return True to indicate the player is still alive
    
    def heal(self, amount):
        """
        Heal Method
        ===========
        
        This method restores the player's health by the specified amount.
        Health cannot exceed the maximum health.
        
        Parameters:
        - amount: The amount of health to restore
        """
        
        # Calculate how much health can actually be restored
        health_needed = self.max_health - self.current_health
        actual_heal = min(amount, health_needed)
        
        # Restore the health
        self.current_health += actual_heal
        
        print(f"💚 {self.name} healed {actual_heal} health points!")  # Debug message
        print(f"Health: {self.current_health}/{self.max_health}")  # Show current health
    
    def attack_enemy(self, enemy):
        """
        Attack Enemy Method
        ===================
        
        This method handles the player attacking an enemy in combat.
        It calculates damage based on the player's attack stat and applies it to the enemy.
        
        Parameters:
        - enemy: The enemy object to attack
        
        Returns:
        - dict: Attack result with damage amount and message
        """
        
        # Calculate base damage (attack stat with some variance)
        base_damage = self.attack
        variance = random.uniform(0.8, 1.2)  # 20% variance
        damage = int(base_damage * variance)
        
        # Ensure player always deals at least 1 damage (minimum damage condition)
        damage = max(1, damage)
        
        # Apply damage to the enemy
        damage_result = enemy.take_damage(damage)
        
        # Create attack result with damage amount and message
        attack_result = {
            "damage": damage,
            "message": damage_result["message"],
            "enemy_alive": damage_result["alive"]
        }
        
        return attack_result  # Return the attack result
    
    def update_energy(self):
        """
        Update Energy Method
        ====================
        
        This method updates the player's energy based on the time that has passed
        since the last energy update. Energy regenerates over time.
        """
        
        # Get current time
        current_time = time.time()
        
        # Calculate time difference in hours
        time_diff = current_time - self.last_energy_update
        hours_passed = time_diff / 3600  # Convert seconds to hours
        
        # Calculate energy to restore
        energy_to_restore = int(hours_passed * self.energy_regen_rate)
        
        # Restore energy if any time has passed
        if energy_to_restore > 0:
            old_energy = self.energy
            self.energy = min(self.max_energy, self.energy + energy_to_restore)
            energy_gained = self.energy - old_energy
            
            # Update the last energy update time
            self.last_energy_update = current_time
            
            # Print debug message if energy was restored
            if energy_gained > 0:
                print(f"⚡ Regenerated {energy_gained} energy over {hours_passed:.1f} hours")
    
    def get_energy_recovery_time(self):
        """
        Get Energy Recovery Time Method
        ===============================
        
        This method calculates how much time is left until the next energy point is recovered.
        
        Returns:
        - float: Time in seconds until next energy recovery
        """
        
        # Get current time
        current_time = time.time()
        
        # Calculate time since last energy update
        time_since_update = current_time - self.last_energy_update
        
        # Calculate time needed for one energy point
        time_per_energy = 3600 / self.energy_regen_rate  # Convert hours to seconds
        
        # Calculate time until next energy point
        time_to_next = time_per_energy - (time_since_update % time_per_energy)
        
        return time_to_next
    
    def get_energy_status_text(self):
        """
        Get Energy Status Text Method
        =============================
        
        This method returns a formatted string showing the current energy status.
        
        Returns:
        - str: Formatted energy status text
        """
        
        # Check if energy is full
        if self.energy >= self.max_energy:
            return f"⚡ Energy: {self.energy}/{self.max_energy} (Full!)"
        
        # Calculate time until next energy point
        time_to_next = self.get_energy_recovery_time()
        
        # Convert to hours, minutes, seconds
        hours = int(time_to_next // 3600)
        minutes = int((time_to_next % 3600) // 60)
        seconds = int(time_to_next % 60)
        
        # Format the time string
        if hours > 0:
            time_str = f"{hours}h {minutes}m"
        elif minutes > 0:
            time_str = f"{minutes}m {seconds}s"
        else:
            time_str = f"{seconds}s"
        
        return f"⚡ Energy: {self.energy}/{self.max_energy} (Next: {time_str})"
    
    def is_energy_full(self):
        """
        Is Energy Full Method
        =====================
        
        This method checks if the player's energy is at maximum capacity.
        
        Returns:
        - bool: True if energy is full, False otherwise
        """
        
        return self.energy >= self.max_energy
    
    def get_energy_percentage(self):
        """
        Get Energy Percentage Method
        ============================
        
        This method calculates the current energy as a percentage of maximum energy.
        
        Returns:
        - float: Energy percentage (0.0 to 100.0)
        """
        
        if self.max_energy == 0:
            return 0.0
        
        return (self.energy / self.max_energy) * 100.0
    
    def spend_energy(self, amount):
        """
        Spend Energy Method
        ===================
        
        This method spends energy for actions like quests. It checks if the player
        has enough energy and reduces it by the specified amount.
        
        Parameters:
        - amount: The amount of energy to spend
        
        Returns:
        - bool: True if energy was spent successfully, False if not enough energy
        """
        
        # Check if player has enough energy
        if self.energy < amount:
            print(f"❌ Not enough energy! Need {amount}, have {self.energy}")  # Error message
            return False  # Return False if not enough energy
        
        # Spend the energy
        self.energy -= amount
        
        print(f"⚡ Spent {amount} energy!")  # Debug message
        print(f"Energy: {self.energy}/{self.max_energy}")  # Show current energy
        
        return True  # Return True if energy was spent successfully
    
    def restore_energy(self, amount):
        """
        Restore Energy Method
        =====================
        
        This method restores energy by the specified amount, up to the maximum capacity.
        
        Parameters:
        - amount: The amount of energy to restore
        """
        
        # Calculate how much energy can actually be restored
        energy_needed = self.max_energy - self.energy
        actual_restore = min(amount, energy_needed)
        
        # Restore the energy
        self.energy += actual_restore
        
        print(f"⚡ Restored {actual_restore} energy!")  # Debug message
        print(f"Energy: {self.energy}/{self.max_energy}")  # Show current energy
        
        return actual_restore  # Return the actual amount restored
    
    def get_energy_info(self):
        """
        Get Energy Info Method
        =====================
        
        This method returns comprehensive information about the player's energy status.
        Useful for displaying energy information in the UI.
        
        Returns:
        - dict: Dictionary containing energy information
        """
        
        # Update energy before returning info
        self.update_energy()
        
        # Calculate recovery time
        recovery_time = self.get_energy_recovery_time()
        
        # Format recovery time for display
        if recovery_time <= 0:
            recovery_text = "Energy is full!"
        else:
            hours = int(recovery_time // 3600)
            minutes = int((recovery_time % 3600) // 60)
            if hours > 0:
                recovery_text = f"{hours}h {minutes}m until full"
            else:
                recovery_text = f"{minutes}m until full"
        
        return {
            "current": self.energy,
            "max": self.max_energy,
            "percentage": self.get_energy_percentage(),
            "recovery_time": recovery_time,
            "recovery_text": recovery_text,
            "is_full": self.is_energy_full()
        }

    # ========================================
    # MANA SYSTEM METHODS
    # ========================================
    
    def get_mana_info(self):
        """
        Get Mana Info Method
        ====================
        
        This method returns information about the player's mana status.
        
        Returns:
        - dict: Dictionary containing mana information
        """
        
        return {
            "current": self.current_mana,
            "max": self.max_mana,
            "percentage": (self.current_mana / self.max_mana * 100) if self.max_mana > 0 else 0,
            "regen_per_turn": self.mana_regen_per_turn
        }
    
    def spend_mana(self, amount):
        """
        Spend Mana Method
        =================
        
        This method spends mana points for abilities.
        
        Parameters:
        - amount: Amount of mana to spend
        
        Returns:
        - bool: True if successful, False if not enough mana
        """
        
        if self.current_mana >= amount:
            self.current_mana -= amount
            return True
        return False
    
    def restore_mana(self, amount):
        """
        Restore Mana Method
        ===================
        
        This method restores mana points.
        
        Parameters:
        - amount: Amount of mana to restore
        """
        
        self.current_mana = min(self.current_mana + amount, self.max_mana)
    
    def regenerate_mana_per_turn(self):
        """
        Regenerate Mana Per Turn Method
        ===============================
        
        This method regenerates mana at the start of each combat turn.
        """
        
        self.restore_mana(self.mana_regen_per_turn)
    
    def add_item(self, item_id, quantity=1):
        """
        Add Item Method
        ===============
        
        This method adds an item to the player's inventory by item ID.
        
        Parameters:
        - item_id: ID of the item to add
        - quantity: Number of items to add (default: 1)
        
        Returns:
        - bool: True if item was added successfully, False otherwise
        """
        
        return self.inventory.add_item(item_id, quantity)
    
    def remove_item(self, item_id, quantity=1):
        """
        Remove Item Method
        ==================
        
        This method removes an item from the player's inventory by item ID.
        
        Parameters:
        - item_id: ID of the item to remove
        - quantity: Number of items to remove (default: 1)
        
        Returns:
        - bool: True if item was removed successfully, False otherwise
        """
        
        return self.inventory.remove_item(item_id, quantity)
    
    def use_item(self, item_id):
        """
        Use Item Method
        ===============
        
        This method uses an item from the player's inventory.
        
        Parameters:
        - item_id: ID of the item to use
        
        Returns:
        - dict: Result of using the item with success status and message
        """
        
        return self.inventory.use_item(item_id, self)
    
    def has_item(self, item_id, quantity=1):
        """
        Has Item Method
        ===============
        
        This method checks if the player has a specific item.
        
        Parameters:
        - item_id: ID of the item to check
        - quantity: Minimum quantity required (default: 1)
        
        Returns:
        - bool: True if player has the item, False otherwise
        """
        
        return self.inventory.has_item(item_id, quantity)
    
    def get_item_count(self, item_id):
        """
        Get Item Count Method
        =====================
        
        This method returns the total count of a specific item in inventory.
        
        Parameters:
        - item_id: ID of the item to count
        
        Returns:
        - int: Total count of the item
        """
        
        return self.inventory.get_item_count(item_id)
    
    def add_combat_item(self, item_id):
        """
        Add Combat Item Method
        ======================
        
        This method adds an item to the player's combat items list.
        Only up to 3 items can be selected for combat.
        
        Parameters:
        - item_id: ID of the item to add to combat items
        
        Returns:
        - bool: True if item was added successfully, False otherwise
        """
        
        # Check if player has the item in their inventory
        if not self.has_item(item_id, 1):
            print(f"❌ Cannot add {item_id} to combat items - not in inventory!")
            return False
        
        # Check if combat items list is full
        if len(self.combat_items) >= self.max_combat_items:
            print(f"❌ Combat items list is full! Cannot add {item_id}")
            return False
        
        # Check if item is already in combat items
        if item_id in self.combat_items:
            print(f"❌ {item_id} is already in combat items!")
            return False
        
        # Add item to combat items
        self.combat_items.append(item_id)
        print(f"⚔️ Added {item_id} to combat items")
        return True
    
    def remove_combat_item(self, item_id):
        """
        Remove Combat Item Method
        =========================
        
        This method removes an item from the player's combat items list.
        
        Parameters:
        - item_id: ID of the item to remove from combat items
        
        Returns:
        - bool: True if item was removed successfully, False otherwise
        """
        
        if item_id in self.combat_items:
            self.combat_items.remove(item_id)
            print(f"⚔️ Removed {item_id} from combat items")
            return True
        else:
            print(f"❌ {item_id} not found in combat items")
            return False
    
    def get_combat_items(self):
        """
        Get Combat Items Method
        =======================
        
        This method returns the list of items selected for combat.
        
        Returns:
        - list: List of item IDs selected for combat
        """
        
        return self.combat_items.copy()
    
    def clear_combat_items(self):
        """
        Clear Combat Items Method
        =========================
        
        This method clears all items from the combat items list.
        """
        
        self.combat_items.clear()
        print("⚔️ Cleared all combat items")
    
    def use_combat_item(self, item_id):
        """
        Use Combat Item Method
        ======================
        
        This method uses an item from the combat items list.
        For stackable items, the item remains in combat items until the entire stack is consumed.
        For non-stackable items, the item is removed from combat items after use.
        
        Parameters:
        - item_id: ID of the item to use
        
        Returns:
        - dict: Result of using the item
        """
        
        # Check if item is in combat items
        if item_id not in self.combat_items:
            return {
                "success": False,
                "message": f"❌ {item_id} not found in combat items"
            }
        
        # Use the item from inventory
        result = self.use_item(item_id)
        
        # If successful, check if we should remove from combat items
        if result["success"]:
            # Check if item still exists in inventory (for stackable items)
            if not self.has_item(item_id, 1):
                # Item is completely consumed, remove from combat items
                self.remove_combat_item(item_id)
                print(f"📦 {item_id} completely consumed, removed from combat items")
            else:
                # Item still has quantity remaining (stackable item)
                remaining_count = self.get_item_count(item_id)
                print(f"📦 {item_id} has {remaining_count} remaining, keeping in combat items")
        
        return result
    
    def add_equipped_ability(self, ability_name):
        """
        Add Equipped Ability Method
        ===========================
        
        This method adds an ability to the player's equipped abilities for combat.
        The ability must be unlocked and there must be available slots.
        
        Parameters:
        - ability_name: Name of the ability to equip
        
        Returns:
        - dict: Result with success status and message
        """
        
        # Check if ability is unlocked (either in abilities list or combat abilities)
        if ability_name not in self.abilities and ability_name not in self.combat_abilities:
            return {
                "success": False,
                "message": f"❌ {ability_name} is not unlocked yet"
            }
        
        # Check if ability is already equipped
        if ability_name in self.equipped_abilities:
            return {
                "success": False,
                "message": f"❌ {ability_name} is already equipped"
            }
        
        # Check if there are available slots
        if len(self.equipped_abilities) >= self.max_ability_slots:
            return {
                "success": False,
                "message": f"❌ No available ability slots (max: {self.max_ability_slots})"
            }
        
        # Add ability to equipped list
        self.equipped_abilities.append(ability_name)
        
        return {
            "success": True,
            "message": f"✅ {ability_name} equipped for combat"
        }
    
    def remove_equipped_ability(self, ability_name):
        """
        Remove Equipped Ability Method
        ==============================
        
        This method removes an ability from the player's equipped abilities.
        
        Parameters:
        - ability_name: Name of the ability to unequip
        
        Returns:
        - dict: Result with success status and message
        """
        
        # Check if ability is equipped
        if ability_name not in self.equipped_abilities:
            return {
                "success": False,
                "message": f"❌ {ability_name} is not equipped"
            }
        
        # Remove ability from equipped list
        self.equipped_abilities.remove(ability_name)
        
        return {
            "success": True,
            "message": f"✅ {ability_name} unequipped from combat"
        }
    
    def get_equipped_abilities(self):
        """
        Get Equipped Abilities Method
        =============================
        
        This method returns the list of currently equipped abilities.
        
        Returns:
        - list: List of equipped ability names
        """
        
        return self.equipped_abilities.copy()
    
    def clear_equipped_abilities(self):
        """
        Clear Equipped Abilities Method
        ===============================
        
        This method removes all equipped abilities.
        """
        
        self.equipped_abilities.clear()
    
    def use_equipped_ability(self, ability_name, target=None, combat_round=0):
        """
        Use Equipped Ability Method
        ===========================
        
        This method uses an equipped ability in combat.
        The ability must be equipped to be used.
        
        Parameters:
        - ability_name: Name of the ability to use
        - target: Target for the ability (enemy, self, etc.)
        
        Returns:
        - dict: Result with success status, message, and effect data
        """
        
        # Check if ability is equipped
        if ability_name not in self.equipped_abilities:
            return {
                "success": False,
                "message": f"❌ {ability_name} is not equipped for combat"
            }
        
        # Check if ability is unlocked (either level-based or combat ability)
        if ability_name not in self.abilities and ability_name not in self.combat_abilities:
            return {
                "success": False,
                "message": f"❌ {ability_name} is not unlocked"
            }
        
        # Check if ability is on cooldown
        if self.is_ability_on_cooldown(ability_name):
            cooldown_remaining = self.ability_cooldowns.get(ability_name, 0)
            return {
                "success": False,
                "message": f"⏰ {ability_name} is on cooldown ({cooldown_remaining} rounds remaining)"
            }
        
        # Check if player has enough mana
        mana_cost = self.ability_mana_costs.get(ability_name, 0)
        if not self.spend_mana(mana_cost):
            return {
                "success": False,
                "message": f"🔮 Not enough mana! Need {mana_cost} mana to use {ability_name}"
            }
        
        # Set ability on cooldown
        cooldown_rounds = self.ability_cooldown_rounds.get(ability_name, 0)
        self.set_ability_cooldown(ability_name, cooldown_rounds)
        
        # Implement actual ability effects based on ability_name
        if ability_name == "Power Attack":
            # Power Attack: Deal damage equal to 1.5xAttack
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Power Attack requires a target"
                }
            
            # Calculate damage: 1.5x player's attack stat
            damage = int(self.attack * 1.5)
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                return {
                    "success": True,
                    "message": f"⚔️ Power Attack deals {damage} damage to {target.name}! (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage",
                        "target": target.name,
                        "damage": damage,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Power Attack"
                }
        
        elif ability_name == "Fury Strike":
            # Fury Strike: Deal damage equal to attack + 20% of missing health
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Fury Strike requires a target"
                }
            
            # Calculate base damage from attack stat
            base_damage = self.attack
            
            # Calculate missing health bonus (20% of missing health)
            missing_health = self.max_health - self.current_health
            missing_health_bonus = int(missing_health * 0.20)
            
            # Total damage is base attack + missing health bonus
            total_damage = base_damage + missing_health_bonus
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(total_damage)
                return {
                    "success": True,
                    "message": f"🔥 Fury Strike deals {total_damage} damage to {target.name}! (Base: {base_damage} + Fury: {missing_health_bonus}) (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage",
                        "target": target.name,
                        "damage": total_damage,
                        "base_damage": base_damage,
                        "fury_bonus": missing_health_bonus,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Fury Strike"
                }
        
        elif ability_name == "Blood Strike":
            # Blood Strike: Lose 10% of your health, make an attack with bonus = 2*health lost
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Blood Strike requires a target"
                }
            
            # Calculate health to sacrifice (10% of max health)
            health_to_sacrifice = int(self.max_health * 0.10)
            
            # Check if player has enough health to sacrifice
            if self.current_health <= health_to_sacrifice:
                return {
                    "success": False,
                    "message": "❌ Blood Strike requires at least 10% of your max health!"
                }
            
            # Calculate base damage from attack stat
            base_damage = self.attack
            
            # Calculate blood bonus (2x the health sacrificed)
            blood_bonus = health_to_sacrifice * 2
            
            # Total damage is base attack + blood bonus
            total_damage = base_damage + blood_bonus
            
            # Sacrifice health first
            self.current_health -= health_to_sacrifice
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(total_damage)
                return {
                    "success": True,
                    "message": f"🩸 Blood Strike deals {total_damage} damage to {target.name}! (Base: {base_damage} + Blood: {blood_bonus}) (-{health_to_sacrifice} HP, -{mana_cost} mana)",
                    "effect": {
                        "type": "damage",
                        "target": target.name,
                        "damage": total_damage,
                        "base_damage": base_damage,
                        "blood_bonus": blood_bonus,
                        "health_sacrificed": health_to_sacrifice,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Blood Strike"
                }
        
        elif ability_name == "Heal":
            # Heal: Regain Health equal to your Magic*2
            # Calculate healing amount based on magic stat
            healing_amount = self.magic * 2
            
            # Check if player is already at full health
            if self.current_health >= self.max_health:
                return {
                    "success": False,
                    "message": "❌ You are already at full health!"
                }
            
            # Calculate how much health can actually be healed
            max_possible_healing = self.max_health - self.current_health
            actual_healing = min(healing_amount, max_possible_healing)
            
            # Apply healing
            self.current_health += actual_healing
            
            # Ensure health doesn't exceed maximum
            self.current_health = min(self.current_health, self.max_health)
            
            return {
                "success": True,
                "message": f"💚 Heal restores {actual_healing} health! (Magic: {self.magic} × 2 = {healing_amount}) (-{mana_cost} mana)",
                "effect": {
                    "type": "heal",
                    "healing_amount": actual_healing,
                    "magic_bonus": healing_amount,
                    "mana_cost": mana_cost
                }
            }
        
        elif ability_name == "Counter Shield":
            # Counter Shield: Take Defend action, reflect damage = defense until next turn
            # Initialize active effects if not already present
            if not hasattr(self, 'active_effects'):
                self.active_effects = {}
            
            # Apply Counter Shield effect (includes defend action)
            self.active_effects['counter_shield'] = {
                'type': 'counter_shield',
                'duration': 1,  # Lasts until next turn
                'reflect_damage': self.defense,
                'defend_bonus': True,  # Provides defend action effect
                'description': f"Defends and reflects {self.defense} damage when attacked"
            }
            
            return {
                "success": True,
                "message": f"🛡️ Counter Shield activated! Defending and will reflect {self.defense} damage when attacked. (-{mana_cost} mana)",
                "effect": {
                    "type": "buff",
                    "buff_name": "Counter Shield",
                    "duration": 1,
                    "reflect_damage": self.defense,
                    "defend_bonus": True,
                    "mana_cost": mana_cost
                }
            }
            
        elif ability_name == "Retribution Sigil":
            # Retribution Sigil: Take Defend action, deal magic damage to attacker when attacked this round
            # Initialize active effects if not already present
            if not hasattr(self, 'active_effects'):
                self.active_effects = {}
            
            # Apply Retribution Sigil effect (includes defend action)
            self.active_effects['retribution_sigil'] = {
                'type': 'retribution_sigil',
                'duration': 1,  # Lasts until next attack
                'retribution_damage': self.magic,
                'defend_bonus': True,  # Provides defend action effect
                'description': f"Defends and deals {self.magic} magic damage to attacker when attacked"
            }
            
            return {
                "success": True,
                "message": f"🔮 Retribution Sigil activated! Defending and will deal {self.magic} magic damage to attacker when attacked. (-{mana_cost} mana)",
                "effect": {
                    "type": "buff",
                    "buff_name": "Retribution Sigil",
                    "duration": 1,
                    "retribution_damage": self.magic,
                    "defend_bonus": True,
                    "mana_cost": mana_cost
                }
            }
            
        elif ability_name == "Arcane Shot":
            # Arcane Shot: Deal damage = Magic*2
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Arcane Shot requires a target"
                }
            
            # Calculate damage based on magic stat (Magic × 2)
            damage = self.magic * 2
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                
                return {
                    "success": True,
                    "message": f"🔮 Arcane Shot deals {damage} magic damage! (Magic: {self.magic} × 2 = {damage}) (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage",
                        "damage": damage,
                        "target": target.name if hasattr(target, 'name') else "target",
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Arcane Shot"
                }
                
        elif ability_name == "Arcane Claw":
            # Arcane Claw: Make an attack with bonus = Magic (Attack + Magic)
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Arcane Claw requires a target"
                }
            
            # Calculate damage: Attack + Magic
            damage = self.attack + self.magic
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                
                return {
                    "success": True,
                    "message": f"⚔️ Arcane Claw deals {damage} damage! (Attack: {self.attack} + Magic: {self.magic} = {damage}) (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage",
                        "damage": damage,
                        "target": target.name if hasattr(target, 'name') else "target",
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Arcane Claw"
                }
        
        elif ability_name == "Demon Wave":
            # Demon Wave: Multi-target ability that damages all enemies
            # This is a special case - it doesn't need a specific target
            # The combat system will handle targeting all enemies
            
            return {
                "success": True,
                "message": f"🌊 Demon Wave prepared! Will damage all enemies! (-{mana_cost} mana)",
                "effect": {
                    "type": "multi_target",
                    "ability": "Demon Wave",
                    "description": "Damages all enemies for 1.5x Magic damage",
                    "mana_cost": mana_cost,
                    "damage_multiplier": 1.5,
                    "damage_type": "magic"
                }
            }
        
        # ============================================================================
        # STATUS CONDITION ABILITIES
        # ============================================================================
        
        elif ability_name == "Poison Strike":
            # Poison Strike: Deal damage and apply poison status
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Poison Strike requires a target"
                }
            
            # Calculate damage: normal attack damage
            damage = self.attack
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                
                # Apply poison status condition (3 turns, intensity 1)
                poison_status = create_poison(duration=3, intensity=1, source="Poison Strike")
                status_result = target.apply_status_condition(poison_status, combat_round)
                
                return {
                    "success": True,
                    "message": f"☠️ Poison Strike deals {damage} damage and poisons {target.name}! (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage_and_status",
                        "target": target.name,
                        "damage": damage,
                        "status_applied": "poison",
                        "status_result": status_result,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Poison Strike"
                }
        
        elif ability_name == "Stun Strike":
            # Stun Strike: Deal damage and apply stun status
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Stun Strike requires a target"
                }
            
            # Calculate damage: 0.8x attack damage (stun is powerful, so reduced damage)
            damage = int(self.attack * 0.8)
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                
                # Apply stun status condition (1 turn, intensity 1)
                stun_status = create_stun(duration=1, intensity=1, source="Stun Strike")
                status_result = target.apply_status_condition(stun_status, combat_round)
                
                return {
                    "success": True,
                    "message": f"💫 Stun Strike deals {damage} damage and stuns {target.name}! (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage_and_status",
                        "target": target.name,
                        "damage": damage,
                        "status_applied": "stunned",
                        "status_result": status_result,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Stun Strike"
                }
        
        elif ability_name == "Weaken Strike":
            # Weaken Strike: Deal damage and apply weakened status
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Weaken Strike requires a target"
                }
            
            # Calculate damage: normal attack damage
            damage = self.attack
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                
                # Apply weakened status condition (3 turns, intensity 1)
                weaken_status = create_weakened(duration=3, intensity=1, source="Weaken Strike")
                status_result = target.apply_status_condition(weaken_status, combat_round)
                
                return {
                    "success": True,
                    "message": f"💪 Weaken Strike deals {damage} damage and weakens {target.name}! (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage_and_status",
                        "target": target.name,
                        "damage": damage,
                        "status_applied": "weakened",
                        "status_result": status_result,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Weaken Strike"
                }
        
        elif ability_name == "Vulnerable Strike":
            # Vulnerable Strike: Deal damage and apply vulnerable status
            if target is None:
                return {
                    "success": False,
                    "message": "❌ Vulnerable Strike requires a target"
                }
            
            # Calculate damage: normal attack damage
            damage = self.attack
            
            # Apply damage to target
            if hasattr(target, 'take_damage'):
                # Target is an enemy
                damage_result = target.take_damage(damage)
                
                # Apply vulnerable status condition (3 turns, intensity 1)
                vulnerable_status = create_vulnerable(duration=3, intensity=1, source="Vulnerable Strike")
                status_result = target.apply_status_condition(vulnerable_status, combat_round)
                
                return {
                    "success": True,
                    "message": f"🛡️ Vulnerable Strike deals {damage} damage and makes {target.name} vulnerable! (-{mana_cost} mana)",
                    "effect": {
                        "type": "damage_and_status",
                        "target": target.name,
                        "damage": damage,
                        "status_applied": "vulnerable",
                        "status_result": status_result,
                        "mana_cost": mana_cost
                    }
                }
            else:
                return {
                    "success": False,
                    "message": "❌ Invalid target for Vulnerable Strike"
                }
        
        elif ability_name == "Regeneration Aura":
            # Regeneration Aura: Apply regeneration status to self
            # This is a self-targeting ability
            
            # Apply regeneration status condition (3 turns, intensity 1)
            regen_status = create_regeneration(duration=3, intensity=1, source="Regeneration Aura")
            status_result = self.apply_status_condition(regen_status, combat_round)
            
            return {
                "success": True,
                "message": f"💚 Regeneration Aura applied! You will heal each turn! (-{mana_cost} mana)",
                "effect": {
                    "type": "status_only",
                    "target": "self",
                    "status_applied": "regenerating",
                    "status_result": status_result,
                    "mana_cost": mana_cost
                }
            }
        
        # Placeholder for other abilities - will be replaced as we implement them
        return {
            "success": True,
            "message": f"🔥 Used {ability_name}! (-{mana_cost} mana)",
            "effect": {
                "type": "placeholder",
                "description": f"Used {ability_name} ability",
                "mana_cost": mana_cost
            }
        }
    
    def is_ability_on_cooldown(self, ability_name):
        """
        Check if Ability is on Cooldown Method
        =====================================
        
        This method checks if an ability is currently on cooldown.
        
        Parameters:
        - ability_name: Name of the ability to check
        
        Returns:
        - bool: True if on cooldown, False otherwise
        """
        
        return self.ability_cooldowns.get(ability_name, 0) > 0
    
    def set_ability_cooldown(self, ability_name, rounds):
        """
        Set Ability Cooldown Method
        ===========================
        
        This method sets an ability on cooldown for a specified number of rounds.
        
        Parameters:
        - ability_name: Name of the ability
        - rounds: Number of rounds to put on cooldown
        """
        
        self.ability_cooldowns[ability_name] = rounds
    
    def reduce_ability_cooldowns(self):
        """
        Reduce Ability Cooldowns Method
        ===============================
        
        This method reduces all ability cooldowns by 1 round.
        Called at the end of each combat turn.
        """
        
        for ability_name in list(self.ability_cooldowns.keys()):
            if self.ability_cooldowns[ability_name] > 0:
                self.ability_cooldowns[ability_name] -= 1
                if self.ability_cooldowns[ability_name] <= 0:
                    del self.ability_cooldowns[ability_name]
    
    def reduce_effect_durations(self):
        """
        Reduce Effect Durations Method
        ==============================
        
        This method reduces all active effect durations by 1 round.
        Called at the start of each combat round.
        """
        
        if not hasattr(self, 'active_effects'):
            return
        
        # Reduce all effect durations by 1 round
        effects_to_remove = []
        for effect_name, effect_data in self.active_effects.items():
            if 'duration' in effect_data:
                effect_data['duration'] -= 1
                print(f"⏰ {effect_name} duration reduced to {effect_data['duration']} rounds")
                
                # Mark for removal if duration reaches 0
                if effect_data['duration'] <= 0:
                    effects_to_remove.append(effect_name)
        
        # Remove expired effects
        for effect_name in effects_to_remove:
            del self.active_effects[effect_name]
            print(f"🔄 {effect_name} effect expired and removed")
    
    def get_ability_status(self, ability_name):
        """
        Get Ability Status Method
        =========================
        
        This method returns the current status of an ability.
        
        Parameters:
        - ability_name: Name of the ability to check
        
        Returns:
        - dict: Dictionary with ability status information
        """
        
        mana_cost = self.ability_mana_costs.get(ability_name, 0)
        cooldown_remaining = self.ability_cooldowns.get(ability_name, 0)
        is_on_cooldown = self.is_ability_on_cooldown(ability_name)
        has_enough_mana = self.current_mana >= mana_cost
        
        return {
            "mana_cost": mana_cost,
            "cooldown_remaining": cooldown_remaining,
            "is_on_cooldown": is_on_cooldown,
            "has_enough_mana": has_enough_mana,
            "can_use": not is_on_cooldown and has_enough_mana
        }
    
    # ============================================================================
    # STATUS CONDITION METHODS
    # ============================================================================
    
    def apply_status_condition(self, status_condition, combat_round):
        """
        Apply Status Condition Method
        =============================
        
        This method applies a status condition to the player.
        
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
        
        This method removes a specific status condition from the player.
        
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
        
        This method removes all active status conditions from the player.
        
        Returns:
        - int: Number of statuses removed
        """
        return self.status_manager.clear_all_statuses(self)
    
    def process_status_effects(self, combat_round):
        """
        Process Status Effects Method
        =============================
        
        This method processes all active status conditions for the player's turn.
        Called at the beginning of the player's turn in combat.
        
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
        
        This method checks if the player has a specific status condition.
        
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
        
        This method returns the player's stats with all status condition modifiers applied.
        
        Returns:
        - dict: Dictionary with modified stats
        """
        base_stats = {
            "attack": self.attack,
            "defense": self.defense,
            "magic": self.magic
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
        
        This method checks if the player is currently stunned and cannot act.
        
        Returns:
        - bool: True if the player is stunned
        """
        return self.has_status_condition(StatusType.STUNNED)
    
    def is_silenced(self):
        """
        Is Silenced Method
        ==================
        
        This method checks if the player is currently silenced and cannot use abilities.
        
        Returns:
        - bool: True if the player is silenced
        """
        return self.has_status_condition(StatusType.SILENCED)
    

    
    def _serialize_status_conditions(self):
        """
        Serialize Status Conditions Method
        ==================================
        
        This method converts status conditions to a JSON-serializable format.
        StatusType enums are converted to strings for proper JSON serialization.
        
        Returns:
        - dict: Serialized status conditions data
        """
        serialized_statuses = {}
        
        for status_type, status_condition in self.status_manager.active_statuses.items():
            # Convert StatusType enum to string for JSON serialization
            status_key = status_type.value
            
            serialized_statuses[status_key] = {
                "duration": status_condition.duration,
                "intensity": status_condition.intensity,
                "source": status_condition.source,
                "turn_applied": status_condition.turn_applied
            }
        
        return serialized_statuses
    
    def _deserialize_status_conditions(self, serialized_statuses):
        """
        Deserialize Status Conditions Method
        ====================================
        
        This method converts serialized status conditions back to StatusCondition objects.
        
        Parameters:
        - serialized_statuses: Dictionary of serialized status conditions
        
        Returns:
        - dict: Dictionary of StatusType -> StatusCondition objects
        """
        deserialized_statuses = {}
        
        if not serialized_statuses:
            return deserialized_statuses
        
        for status_key, status_data in serialized_statuses.items():
            try:
                # Convert string back to StatusType enum
                status_type = StatusType(status_key)
                
                # Recreate StatusCondition object
                status_condition = StatusCondition(
                    status_type=status_type,
                    duration=status_data.get("duration", 3),
                    intensity=status_data.get("intensity", 1),
                    source=status_data.get("source", None)
                )
                
                # Restore turn_applied if it exists
                if "turn_applied" in status_data:
                    status_condition.turn_applied = status_data["turn_applied"]
                
                deserialized_statuses[status_type] = status_condition
                
            except ValueError as e:
                print(f"⚠️ Warning: Could not deserialize status condition '{status_key}': {e}")
                continue
        
        return deserialized_statuses
    
    def save_game(self):
        """
        Save Game Method
        ================
        
        This method prepares the player's current state for saving.
        It includes all important player data for later loading.
        
        Returns:
        - dict: Player data to be saved
        """
        
        try:
            # Update energy before saving to ensure accurate state
            self.update_energy()
            
            # Prepare player data for saving
            save_data = {
                "name": self.name,
                "level": self.level,
                "experience": self.experience,
                "experience_to_next": self.experience_to_next,
                "health": self.current_health,
                "max_health": self.max_health,
                "attack": self.attack,
                "defense": self.defense,
                # "agility": self.agility,  # Agility removed - no longer used
                "magic": self.magic,
                "energy": self.energy,
                "max_energy": self.max_energy,
                "energy_regen_rate": self.energy_regen_rate,
                "last_energy_update": self.last_energy_update,
                "gold": self.gold,
                "soul_shards": self.soul_shards,
                "title": self.title,
                "abilities": self.abilities,
                "milestones_achieved": self.milestones_achieved,
                "total_experience_gained": self.total_experience_gained,
                "evolution_data": self.evolution_grid.save_evolution_data(),
                "inventory_data": self.inventory.to_dict(),
                "combat_items": self.combat_items,
                "equipped_abilities": self.equipped_abilities,
                "max_ability_slots": self.max_ability_slots,
                "current_mana": self.current_mana,
                "max_mana": self.max_mana,
                "mana_regen_per_turn": self.mana_regen_per_turn,
                "ability_cooldowns": self.ability_cooldowns,
                "ability_mana_costs": self.ability_mana_costs,
                "ability_cooldown_rounds": self.ability_cooldown_rounds,
                "combat_abilities": self.combat_abilities,
                "minions": self.minions,
                "equipped_minions": self.equipped_minions,
                "max_minion_slots": self.max_minion_slots,
                "status_conditions": self._serialize_status_conditions(),  # Save status conditions
                "combat_abilities_tutorial_shown": self.combat_abilities_tutorial_shown,  # Save conversation flags
                "quest_board_tutorial_shown": self.quest_board_tutorial_shown,  # Save conversation flags
                "goblin_king_intro_shown": self.goblin_king_intro_shown  # Save conversation flags
            }
            
            print("Player data prepared for saving!")  # Success message
            return save_data  # Return the data to be saved
            
        except Exception as e:
            print(f"❌ Error preparing player data: {e}")  # Error message
            return {}  # Return empty dict to indicate failure
    
    def load_game(self, save_data):
        """
        Load Game Method
        ================
        
        This method loads the player's state from saved data.
        It restores all important player data from a previous save.
        
        Parameters:
        - save_data: Dictionary containing saved player data
        
        Returns:
        - bool: True if load was successful, False otherwise
        """
        
        try:
            # Check if save data is provided
            if not save_data:
                print("❌ No save data provided!")  # Error message
                return False  # Return False if no data
            
            # Restore player data
            self.name = save_data.get('name', self.name)
            self.level = save_data.get('level', self.level)
            self.experience = save_data.get('experience', self.experience)
            self.experience_to_next = save_data.get('experience_to_next', self.experience_to_next)
            self.current_health = save_data.get('health', self.current_health)
            self.max_health = save_data.get('max_health', self.max_health)
            self.attack = save_data.get('attack', self.attack)
            self.defense = save_data.get('defense', self.defense)
            # self.agility = save_data.get('agility', self.agility)  # Agility removed - no longer used
            self.magic = save_data.get('magic', self.magic)
            self.energy = save_data.get('energy', self.energy)
            self.max_energy = save_data.get('max_energy', self.max_energy)
            self.energy_regen_rate = save_data.get('energy_regen_rate', self.energy_regen_rate)
            self.last_energy_update = save_data.get('last_energy_update', self.last_energy_update)
            self.gold = save_data.get('gold', self.gold)
            self.soul_shards = save_data.get('soul_shards', self.soul_shards)
            self.title = save_data.get('title', self.title)
            self.abilities = save_data.get('abilities', self.abilities)
            self.milestones_achieved = save_data.get('milestones_achieved', self.milestones_achieved)
            self.total_experience_gained = save_data.get('total_experience_gained', self.total_experience_gained)
            
            # Load evolution data
            evolution_data = save_data.get('evolution_data', {})
            self.evolution_grid.load_evolution_data(evolution_data)
            
            # Load inventory data
            inventory_data = save_data.get('inventory_data', {})
            self.inventory.load_from_dict(inventory_data)
            
            # Load combat items data
            self.combat_items = save_data.get('combat_items', [])
            
            # Load equipped abilities data
            self.equipped_abilities = save_data.get('equipped_abilities', [])
            self.max_ability_slots = save_data.get('max_ability_slots', 3)
            
            # Load mana and cooldown data
            self.current_mana = save_data.get('current_mana', self.current_mana)
            self.max_mana = save_data.get('max_mana', self.max_mana)
            self.mana_regen_per_turn = save_data.get('mana_regen_per_turn', self.mana_regen_per_turn)
            self.ability_cooldowns = save_data.get('ability_cooldowns', self.ability_cooldowns)
            
            # Load ability mana costs and cooldowns, with fallback to defaults
            saved_mana_costs = save_data.get('ability_mana_costs', {})
            saved_cooldown_rounds = save_data.get('ability_cooldown_rounds', {})
            
            # Merge saved data with defaults to ensure all abilities have costs
            self.ability_mana_costs.update(saved_mana_costs)
            self.ability_cooldown_rounds.update(saved_cooldown_rounds)
            
            self.combat_abilities = save_data.get('combat_abilities', self.combat_abilities)
            
            # Load minion data
            self.minions = save_data.get('minions', [])
            self.equipped_minions = save_data.get('equipped_minions', [])
            self.max_minion_slots = save_data.get('max_minion_slots', 2)
            
            # Load status conditions (if available)
            status_conditions_data = save_data.get('status_conditions', {})
            if status_conditions_data:
                # Clear existing status conditions and load saved ones
                self.status_manager.active_statuses = self._deserialize_status_conditions(status_conditions_data)
                print(f"📊 Loaded {len(self.status_manager.active_statuses)} status conditions")
            
            # Update energy immediately after loading to restore any regenerated energy
            self.update_energy()
            
            # Calculate mana pool based on current magic stat
            self._calculate_mana_pool()
            
            # Fix level progression if needed (in case player has XP but didn't level up)
            self.fix_level_progression()
            
            # Sync evolution points with level (ensure player has evolution points equal to their level)
            self.sync_evolution_points_with_level()
            
            # Fix ability mana costs if they're missing (for backward compatibility)
            self._fix_ability_mana_costs()
            
            # Fix minion data for backward compatibility (add new fields to existing minions)
            self._fix_minion_data_compatibility()
            
            # Load conversation flags
            self.combat_abilities_tutorial_shown = save_data.get('combat_abilities_tutorial_shown', False)
            self.quest_board_tutorial_shown = save_data.get('quest_board_tutorial_shown', False)
            self.goblin_king_intro_shown = save_data.get('goblin_king_intro_shown', False)
            
            print("📂 Player data loaded successfully!")  # Success message
            print(f"Welcome back, {self.name}!")  # Welcome message
            return True  # Return True to indicate success
            
        except Exception as e:
            print(f"❌ Error loading game: {e}")  # Error message
            return False  # Return False to indicate failure
    
    def check_combat_abilities_tutorial_trigger(self):
        """
        Check Combat Abilities Tutorial Trigger Method
        =============================================
        
        This method checks if the player has learned any of the specified combat abilities
        and should trigger the combat abilities tutorial conversation.
        
        Returns:
        - bool: True if the tutorial should be triggered, False otherwise
        """
        # If the tutorial has already been shown, don't show it again
        if self.combat_abilities_tutorial_shown:
            return False
        
        # Check if the player has learned any of the specified abilities
        for ability in self.combat_tutorial_abilities:
            if ability in self.abilities or ability in self.combat_abilities:
                # Mark the tutorial as shown and return True to trigger it
                self.combat_abilities_tutorial_shown = True
                return True
        
        return False
    
    def get_status(self):
        """
        Get Status Method
        ================
        
        This method returns a formatted string showing the demonling's current status.
        It's useful for displaying character information in the UI.
        
        Returns:
        - str: A formatted string with the demonling's current stats
        """
        
        # Update energy before displaying status
        self.update_energy()
        
        # Get energy status text
        energy_status = self.get_energy_status_text()
        
        # Get title progression info
        title_info = self.get_title_progression()
        
        # Get ability progression info
        ability_info = self.get_ability_progression()
        
        # Create a formatted status string
        status = f"""
👹 {self.name}'s Status 👹
Title: {self.title}
Level: {self.level} (Demonling)
Experience: {self.experience}/{self.experience_to_next}
Total XP Earned: {self.total_experience_gained}

Combat Stats:
Attack: {self.attack}
Defense: {self.defense}
# Agility: {self.agility}  # Agility removed - no longer used

Resources:
{energy_status}
Gold: {self.gold}
Soul Shards: {self.soul_shards}

Progress:
Evolution Points: {self.evolution_grid.evolution_points}
Unlocked Tiles: {len(self.evolution_grid.unlocked_tiles)}

Abilities ({len(self.abilities)}/{len(self.level_abilities)}):
{', '.join(self.abilities) if self.abilities else 'None unlocked yet'}

Milestones: {len(self.milestones_achieved)} achieved
"""
        
        return status  # Return the formatted status string
    
    def is_alive(self):
        """
        Is Alive Method
        ===============
        
        This method checks if the player is still alive (health > 0).
        
        Returns:
        - bool: True if player is alive, False if defeated
        """
        
        return self.current_health > 0  # Return True if health is greater than 0
    
    def fix_level_progression(self):
        """
        Fix Level Progression Method
        ============================
        
        This method fixes the player's level if they have enough XP but haven't leveled up.
        This can happen if the level-up logic wasn't called properly.
        """
        # Check if player should have leveled up but didn't
        while self.experience >= self.experience_to_next:
            print(f"🔧 Fixing level progression: {self.experience} XP >= {self.experience_to_next} XP needed")
            self.level_up()
        
        # Ensure all abilities for current level are unlocked
        self._check_new_abilities()
        
        print(f"✅ Level progression fixed: Level {self.level}, {self.experience}/{self.experience_to_next} XP")
    
    def _calculate_mana_pool(self):
        """
        Calculate Mana Pool Method
        ==========================
        
        This method calculates the player's mana pool based on their magic stat.
        Mana pool = magic stat * 10, with a minimum of 5 mana for level 0 players.
        """
        
        # Calculate mana pool based on magic stat
        if self.magic == 0:
            # Level 0 players get a small mana pool to use basic abilities
            self.max_mana = 5
        else:
            # Higher magic stat = larger mana pool
            self.max_mana = self.magic * 10
        
        # Ensure current mana doesn't exceed max mana
        if self.current_mana > self.max_mana:
            self.current_mana = self.max_mana
    
    def sync_evolution_points_with_level(self):
        """
        Sync Evolution Points With Level Method
        =======================================
        
        This method ensures the player has evolution points equal to their level.
        This is useful for existing saves that may have incorrect evolution point counts.
        """
        
        # Calculate how many evolution points the player should have based on their level
        # Level 0 = 0 points, Level 1 = 1 point, Level 2 = 2 points, etc.
        expected_points = self.level
        
        # Get current evolution points
        current_points = self.evolution_grid.evolution_points
        
        # Calculate the difference
        points_difference = expected_points - current_points
        
        if points_difference > 0:
            # Add missing evolution points
            self.evolution_grid.add_evolution_point(points_difference)
            print(f"🎯 Synced evolution points! Added {points_difference} points. Total: {self.evolution_grid.evolution_points} (equal to level {self.level})")
        elif points_difference < 0:
            # This shouldn't happen normally, but handle it gracefully
            print(f"⚠️ Warning: Player has more evolution points ({current_points}) than their level ({self.level}) allows")
        
        return points_difference
    
    def _fix_ability_mana_costs(self):
        """
        Fix Ability Mana Costs Method
        =============================
        
        This method ensures that all abilities have proper mana costs.
        This is used for backward compatibility with save files that may have missing mana costs.
        """
        
        # Default mana costs for abilities
        default_mana_costs = {
            # Evolution Grid abilities
            "Arcane Claw": 3,
            "Retribution Sigil": 4,
            "Fury Strike": 10,
            "Heal": 5,
            "Arcane Shot": 4,
            "Blood Strike": 1,  # Low mana cost but costs HP
            "Counter Shield": 10,
            "Power Attack": 3,
            # Level-based abilities
            "Infernal Regeneration": 0,  # Passive ability
            "Dark Mastery": 0,  # Passive ability
            "Soul Binding": 8,
            "Demon Form": 10,
            "Infernal Dominion": 12,
            "Dark Ascension": 0,  # Passive ability
            "Demon Lord's Wrath": 15,
            "True Demon Lord": 0,  # Passive ability
            # Basic abilities
            "Basic Attack": 0,  # No mana cost
            "Defend": 0,  # No mana cost
        }
        
        # Default cooldown rounds for abilities
        default_cooldown_rounds = {
            # Evolution Grid abilities
            "Arcane Claw": 2,
            "Retribution Sigil": 3,
            "Fury Strike": 3,
            "Heal": 4,
            "Arcane Shot": 2,
            "Blood Strike": 0,  # No cooldown but costs HP
            "Counter Shield": 3,
            "Power Attack": 3,
            # Level-based abilities
            "Infernal Regeneration": 0,  # Passive ability
            "Dark Mastery": 0,  # Passive ability
            "Soul Binding": 6,
            "Demon Form": 8,
            "Infernal Dominion": 10,
            "Dark Ascension": 0,  # Passive ability
            "Demon Lord's Wrath": 12,
            "True Demon Lord": 0,  # Passive ability
            # Basic abilities
            "Basic Attack": 0,  # No cooldown
            "Defend": 0,  # No cooldown
        }
        
        # Update ability_mana_costs with defaults if missing
        for ability_name, default_cost in default_mana_costs.items():
            if ability_name not in self.ability_mana_costs:
                self.ability_mana_costs[ability_name] = default_cost
        
        # Update ability_cooldown_rounds with defaults if missing
        for ability_name, default_cooldown in default_cooldown_rounds.items():
            if ability_name not in self.ability_cooldown_rounds:
                self.ability_cooldown_rounds[ability_name] = default_cooldown
        
        print(f"🔧 Fixed ability mana costs and cooldowns for backward compatibility")

    # ========================================
    # MINION SYSTEM METHODS
    # ========================================
    
    def add_minion(self, minion_type):
        """
        Add Minion Method
        =================
        
        This method adds a new minion to the player's collection.
        
        Parameters:
        - minion_type: The type of minion to add (e.g., "goblin", "orc", etc.)
        """
        # Create unique minion ID
        minion_id = f"{minion_type}_{len(self.minions) + 1}"
        
        # Get base stats for minion type
        base_stats = self._get_minion_base_stats(minion_type)
        
        # Create minion data structure
        minion = {
            "id": minion_id,
            "type": minion_type,
            "name": self._generate_minion_name(minion_type),
            "level": 1,
            "current_hp": base_stats["max_hp"],
            "max_hp": base_stats["max_hp"],
            "attack": base_stats["attack"],
            "defense": base_stats["defense"],
            "magic": base_stats["magic"],
            "is_alive": True,
            "is_equipped": False,
            "abilities": base_stats["abilities"].copy(),
            "experience": 0,
            "experience_to_next": base_stats["xp_to_next"],
            "total_experience_gained": 0,
            "combats_participated": 0,
            "enemies_defeated": 0
        }
        
        self.minions.append(minion)
        print(f"👥 New minion recruited: {minion['name']} ({minion_type})")
        return minion
    
    def _get_minion_base_stats(self, minion_type):
        """
        Get Minion Base Stats Method
        ============================
        
        This method returns the base stats for a minion type.
        
        Parameters:
        - minion_type: The type of minion
        
        Returns:
        - dict: Base stats for the minion type
        """
        # Base stats for different minion types
        minion_stats = {
            "goblin": {
                "max_hp": 12,
                "attack": 4,
                "defense": 1,
                "magic": 0,
                "abilities": ["Goblin Rush", "Goblin Swarm"],
                "ability_cooldowns": {
                    "Goblin Rush": 2,  # 2 round cooldown - moderate damage, self-harm
                    "Goblin Swarm": 4   # 4 round cooldown - multi-target, powerful
                },
                "xp_to_next": 25,
                "stat_growth": {
                    "hp_per_level": 2,
                    "attack_per_level": 1,
                    "defense_per_level": 0.5,
                    "magic_per_level": 0
                }
            },
            "orc": {
                "max_hp": 18,
                "attack": 6,
                "defense": 2,
                "magic": 0,
                "abilities": ["Orc Smash"],
                "xp_to_next": 35,
                "stat_growth": {
                    "hp_per_level": 3,
                    "attack_per_level": 1.5,
                    "defense_per_level": 1,
                    "magic_per_level": 0
                }
            },
            "troll": {
                "max_hp": 25,
                "attack": 8,
                "defense": 3,
                "magic": 0,
                "abilities": ["Troll Regeneration"],
                "xp_to_next": 50,
                "stat_growth": {
                    "hp_per_level": 4,
                    "attack_per_level": 2,
                    "defense_per_level": 1.5,
                    "magic_per_level": 0
                }
            }
        }
        
        # Return default stats if minion type not found
        return minion_stats.get(minion_type, {
            "max_hp": 10,
            "attack": 3,
            "defense": 1,
            "magic": 0,
            "abilities": [],
            "xp_to_next": 20,
            "stat_growth": {
                "hp_per_level": 1,
                "attack_per_level": 1,
                "defense_per_level": 0.5,
                "magic_per_level": 0
            }
        })
    
    def _generate_minion_name(self, minion_type):
        """
        Generate Minion Name Method
        ===========================
        
        This method generates a unique name for a minion based on its type.
        
        Parameters:
        - minion_type: The type of minion
        
        Returns:
        - str: A unique name for the minion
        """
        import random
        
        # Name prefixes and suffixes for different minion types
        name_parts = {
            "goblin": {
                "prefixes": ["Grik", "Snag", "Krik", "Zog", "Rag", "Nog", "Bog", "Fog"],
                "suffixes": ["tooth", "claw", "fang", "eye", "ear", "nose", "gut", "bone"]
            },
            "orc": {
                "prefixes": ["Grom", "Thok", "Krag", "Mog", "Rog", "Zog", "Bog", "Fog"],
                "suffixes": ["fist", "axe", "hammer", "skull", "bone", "blood", "rage", "fury"]
            },
            "troll": {
                "prefixes": ["Gruk", "Thrak", "Krak", "Mok", "Rok", "Zok", "Bok", "Fok"],
                "suffixes": ["hide", "stone", "mountain", "cave", "rock", "boulder", "cliff", "peak"]
            }
        }
        
        # Default name parts if minion type not found
        default_parts = {
            "prefixes": ["Minion", "Servant", "Follower", "Companion"],
            "suffixes": ["I", "II", "III", "IV", "V"]
        }
        
        parts = name_parts.get(minion_type, default_parts)
        prefix = random.choice(parts["prefixes"])
        suffix = random.choice(parts["suffixes"])
        
        return f"{prefix}{suffix.capitalize()}"
    
    def minion_gain_experience(self, minion_id, amount):
        """
        Minion Gain Experience Method
        =============================
        
        This method gives experience to a minion and handles leveling up.
        
        Parameters:
        - minion_id: The ID of the minion
        - amount: Amount of experience to gain
        
        Returns:
        - bool: True if minion leveled up, False otherwise
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            print(f"❌ Minion {minion_id} not found!")
            return False
        
        # Add experience
        if "experience" not in minion:
            minion["experience"] = 0
        if "total_experience_gained" not in minion:
            minion["total_experience_gained"] = 0
            
        minion["experience"] += amount
        minion["total_experience_gained"] += amount
        
        # Check if minion should level up
        if "experience_to_next" not in minion:
            # Get base stats for this minion type to set proper XP requirement
            base_stats = self._get_minion_base_stats(minion.get("type", "goblin"))
            minion["experience_to_next"] = base_stats["xp_to_next"]
            
        leveled_up = False
        while minion["experience"] >= minion["experience_to_next"]:
            leveled_up = self._minion_level_up(minion)
            if not leveled_up:
                break
        
        return leveled_up
    
    def _minion_level_up(self, minion):
        """
        Minion Level Up Method
        ======================
        
        This method handles a minion's level up process.
        
        Parameters:
        - minion: The minion dictionary
        
        Returns:
        - bool: True if level up was successful
        """
        # Subtract experience cost
        minion["experience"] -= minion["experience_to_next"]
        
        # Increase level
        old_level = minion["level"]
        minion["level"] += 1
        
        # Get base stats for stat growth calculation
        base_stats = self._get_minion_base_stats(minion["type"])
        stat_growth = base_stats["stat_growth"]
        
        # Calculate stat increases
        hp_increase = int(stat_growth["hp_per_level"])
        attack_increase = int(stat_growth["attack_per_level"])
        defense_increase = int(stat_growth["defense_per_level"])
        magic_increase = int(stat_growth["magic_per_level"])
        
        # Apply stat increases
        old_max_hp = minion["max_hp"]
        minion["max_hp"] += hp_increase
        minion["attack"] += attack_increase
        minion["defense"] += defense_increase
        minion["magic"] += magic_increase
        
        # Heal minion to full health on level up
        minion["current_hp"] = minion["max_hp"]
        
        # Calculate new experience requirement (increases with level)
        minion["experience_to_next"] = int(base_stats["xp_to_next"] * (1.2 ** (minion["level"] - 1)))
        
        # Check for new abilities
        new_abilities = self._check_minion_new_abilities(minion)
        
        # Print level up message
        print(f"🎉 {minion['name']} reached level {minion['level']}!")
        print(f"   HP: {old_max_hp} → {minion['max_hp']} (+{hp_increase})")
        print(f"   ATK: {minion['attack'] - attack_increase} → {minion['attack']} (+{attack_increase})")
        print(f"   DEF: {minion['defense'] - defense_increase} → {minion['defense']} (+{defense_increase})")
        if magic_increase > 0:
            print(f"   MAG: {minion['magic'] - magic_increase} → {minion['magic']} (+{magic_increase})")
        
        if new_abilities:
            print(f"   🆕 New abilities: {', '.join(new_abilities)}")
        
        return True
    
    def _check_minion_new_abilities(self, minion):
        """
        Check Minion New Abilities Method
        =================================
        
        This method checks if a minion should gain new abilities at their level.
        
        Parameters:
        - minion: The minion dictionary
        
        Returns:
        - list: List of new abilities gained
        """
        new_abilities = []
        minion_type = minion["type"]
        level = minion["level"]
        
        # Ability unlocks by level for different minion types
        ability_unlocks = {
            "goblin": {
                3: ["Dirty Trick"],
                5: ["Goblin Ambush"],
                7: ["Pack Tactics"]
            },
            "orc": {
                3: ["Orc Rage"],
                5: ["Brutal Strike"],
                7: ["Warlord's Command"]
            },
            "troll": {
                3: ["Stone Skin"],
                5: ["Mountain Throw"],
                7: ["Ancient Rage"]
            }
        }
        
        # Check if minion should gain new abilities
        if minion_type in ability_unlocks and level in ability_unlocks[minion_type]:
            for ability in ability_unlocks[minion_type][level]:
                if ability not in minion["abilities"]:
                    minion["abilities"].append(ability)
                    new_abilities.append(ability)
        
        return new_abilities
    
    def minion_participate_in_combat(self, minion_id):
        """
        Minion Participate in Combat Method
        ===================================
        
        This method records that a minion participated in combat.
        
        Parameters:
        - minion_id: The ID of the minion
        """
        minion = self.get_minion_by_id(minion_id)
        if minion:
            # Ensure the field exists (backward compatibility)
            if "combats_participated" not in minion:
                minion["combats_participated"] = 0
            minion["combats_participated"] += 1
    
    def minion_defeat_enemy(self, minion_id, enemy_level=1):
        """
        Minion Defeat Enemy Method
        ==========================
        
        This method records that a minion defeated an enemy and gives experience.
        
        Parameters:
        - minion_id: The ID of the minion
        - enemy_level: The level of the defeated enemy
        
        Returns:
        - bool: True if minion leveled up
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return False
        
        # Record the defeat
        if "enemies_defeated" not in minion:
            minion["enemies_defeated"] = 0
        minion["enemies_defeated"] += 1
        
        # Calculate experience reward (based on enemy level and minion level)
        base_xp = 5 + (enemy_level * 2)
        level_difference = enemy_level - minion["level"]
        
        if level_difference > 0:
            # Bonus XP for defeating higher level enemies
            xp_gain = int(base_xp * (1 + (level_difference * 0.2)))
        else:
            # Reduced XP for defeating lower level enemies
            xp_gain = max(1, int(base_xp * (1 + (level_difference * 0.1))))
        
        # Give experience to minion
        return self.minion_gain_experience(minion_id, xp_gain)
    
    def get_minion_level_info(self, minion_id):
        """
        Get Minion Level Info Method
        ============================
        
        This method returns detailed level information for a minion.
        
        Parameters:
        - minion_id: The ID of the minion
        
        Returns:
        - dict: Level information for the minion
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return None
        
        return {
            "name": minion["name"],
            "level": minion["level"],
            "experience": minion["experience"],
            "experience_to_next": minion["experience_to_next"],
            "total_experience": minion["total_experience_gained"],
            "combats_participated": minion["combats_participated"],
            "enemies_defeated": minion["enemies_defeated"],
            "abilities": minion["abilities"],
            "stats": {
                "hp": f"{minion['current_hp']}/{minion['max_hp']}",
                "attack": minion["attack"],
                "defense": minion["defense"],
                "magic": minion["magic"]
            }
        }
    
    def equip_minion(self, minion_id):
        """
        Equip Minion Method
        ===================
        
        This method equips a minion for combat.
        
        Parameters:
        - minion_id: The ID of the minion to equip
        
        Returns:
        - bool: True if successful, False otherwise
        """
        # Find the minion
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            print(f"❌ Minion {minion_id} not found!")
            return False
        
        # Check if minion is already equipped
        if minion["is_equipped"]:
            print(f"❌ Minion {minion['name']} is already equipped!")
            return False
        
        # Check if we have room for another minion
        if len(self.equipped_minions) >= self.max_minion_slots:
            print(f"❌ Maximum number of minions ({self.max_minion_slots}) already equipped!")
            return False
        
        # Equip the minion
        minion["is_equipped"] = True
        self.equipped_minions.append(minion_id)
        print(f"⚔️ Minion {minion['name']} equipped for combat!")
        return True
    
    def unequip_minion(self, minion_id):
        """
        Unequip Minion Method
        =====================
        
        This method unequips a minion from combat.
        
        Parameters:
        - minion_id: The ID of the minion to unequip
        
        Returns:
        - bool: True if successful, False otherwise
        """
        # Find the minion
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            print(f"❌ Minion {minion_id} not found!")
            return False
        
        # Check if minion is equipped
        if not minion["is_equipped"]:
            print(f"❌ Minion {minion['name']} is not equipped!")
            return False
        
        # Unequip the minion
        minion["is_equipped"] = False
        if minion_id in self.equipped_minions:
            self.equipped_minions.remove(minion_id)
        print(f"🛡️ Minion {minion['name']} unequipped from combat!")
        return True
    
    def set_minion_combat_ability(self, minion_id, ability_name):
        """
        Set Minion Combat Ability Method
        ================================
        
        This method sets which ability a minion will use in combat.
        
        Parameters:
        - minion_id: The ID of the minion
        - ability_name: The name of the ability to use in combat
        
        Returns:
        - bool: True if successful, False otherwise
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            print(f"❌ Minion {minion_id} not found!")
            return False
        
        # Check if minion has this ability
        if ability_name not in minion.get("abilities", []):
            print(f"❌ Minion {minion['name']} doesn't have ability '{ability_name}'!")
            return False
        
        # Set the combat ability
        minion["combat_ability"] = ability_name
        print(f"🎯 Minion {minion['name']} will use '{ability_name}' in combat!")
        return True
    
    def get_minion_combat_ability(self, minion_id):
        """
        Get Minion Combat Ability Method
        ================================
        
        This method gets the ability a minion is set to use in combat.
        
        Parameters:
        - minion_id: The ID of the minion
        
        Returns:
        - str: The name of the combat ability, or None if not set
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return None
        
        return minion.get("combat_ability")
    
    def is_minion_ability_on_cooldown(self, minion_id, ability_name):
        """
        Check Minion Ability Cooldown Method
        ====================================
        
        This method checks if a minion's ability is on cooldown.
        
        Parameters:
        - minion_id: The ID of the minion
        - ability_name: The name of the ability
        
        Returns:
        - bool: True if on cooldown, False otherwise
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return True  # Consider as on cooldown if minion not found
        
        # Initialize cooldown tracking if not exists
        if "ability_cooldowns" not in minion:
            minion["ability_cooldowns"] = {}
        
        return minion["ability_cooldowns"].get(ability_name, 0) > 0
    
    def set_minion_ability_cooldown(self, minion_id, ability_name, rounds):
        """
        Set Minion Ability Cooldown Method
        ==================================
        
        This method sets a cooldown for a minion's ability.
        
        Parameters:
        - minion_id: The ID of the minion
        - ability_name: The name of the ability
        - rounds: Number of rounds for cooldown
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return
        
        # Initialize cooldown tracking if not exists
        if "ability_cooldowns" not in minion:
            minion["ability_cooldowns"] = {}
        
        minion["ability_cooldowns"][ability_name] = rounds
    
    def reduce_minion_ability_cooldowns(self):
        """
        Reduce Minion Ability Cooldowns Method
        =====================================
        
        This method reduces all minion ability cooldowns by 1 round.
        """
        for minion in self.minions:
            if "ability_cooldowns" in minion:
                for ability_name in list(minion["ability_cooldowns"].keys()):
                    if minion["ability_cooldowns"][ability_name] > 0:
                        minion["ability_cooldowns"][ability_name] -= 1
    
    def get_minion_by_id(self, minion_id):
        """
        Get Minion By ID Method
        =======================
        
        This method retrieves a minion by its ID.
        
        Parameters:
        - minion_id: The ID of the minion to find
        
        Returns:
        - dict: The minion data or None if not found
        """
        for minion in self.minions:
            if minion["id"] == minion_id:
                return minion
        return None
    
    def get_equipped_minions(self):
        """
        Get Equipped Minions Method
        ===========================
        
        This method returns all currently equipped minions.
        
        Returns:
        - list: List of equipped minion data
        """
        equipped = []
        for minion_id in self.equipped_minions:
            minion = self.get_minion_by_id(minion_id)
            if minion:
                equipped.append(minion)
        return equipped
    
    def get_all_minions(self):
        """
        Get All Minions Method
        ======================
        
        This method returns all minions in the player's collection.
        
        Returns:
        - list: List of all minion data
        """
        return self.minions
    
    def minion_take_damage(self, minion_id, damage):
        """
        Minion Take Damage Method
        =========================
        
        This method applies damage to a minion.
        
        Parameters:
        - minion_id: The ID of the minion
        - damage: The amount of damage to apply
        
        Returns:
        - bool: True if minion is still alive, False if dead
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return False
        
        # Apply damage
        minion["current_hp"] = max(0, minion["current_hp"] - damage)
        
        # Check if minion died
        if minion["current_hp"] <= 0:
            minion["is_alive"] = False
            minion["current_hp"] = 0
            print(f"💀 Minion {minion['name']} has fallen!")
            return False
        
        return True
    
    def heal_minion(self, minion_id, amount):
        """
        Heal Minion Method
        ==================
        
        This method heals a minion.
        
        Parameters:
        - minion_id: The ID of the minion
        - amount: The amount of health to restore
        
        Returns:
        - bool: True if successful, False otherwise
        """
        minion = self.get_minion_by_id(minion_id)
        if not minion:
            return False
        
        # Heal the minion
        old_hp = minion["current_hp"]
        minion["current_hp"] = min(minion["max_hp"], minion["current_hp"] + amount)
        
        if minion["current_hp"] > old_hp:
            print(f"💚 Minion {minion['name']} healed for {minion['current_hp'] - old_hp} HP!")
            return True
        
        return False
    
    def revive_minions(self):
        """
        Revive Minions Method
        =====================
        
        This method revives all dead minions after combat.
        """
        for minion in self.minions:
            if not minion["is_alive"]:
                minion["is_alive"] = True
                minion["current_hp"] = minion["max_hp"]
                print(f"💚 Minion {minion['name']} revived!")
    
    def get_minion_status(self):
        """
        Get Minion Status Method
        ========================
        
        This method returns a summary of all minions' status.
        
        Returns:
        - str: Status text for all minions
        """
        if not self.minions:
            return "No minions recruited yet."
        
        status_lines = []
        for minion in self.minions:
            status = "🟢" if minion["is_alive"] else "🔴"
            equipped = "⚔️" if minion["is_equipped"] else "🛡️"
            status_lines.append(f"{status} {equipped} {minion['name']} (HP: {minion['current_hp']}/{minion['max_hp']})")
        
        return "\n".join(status_lines)
    
    def _fix_minion_data_compatibility(self):
        """
        Fix Minion Data Compatibility Method
        ====================================
        
        This method ensures that existing minions have all the new fields
        required by the leveling system. It adds missing fields to minions
        that were created before the leveling system was implemented.
        """
        for minion in self.minions:
            # Add missing fields with default values
            if "combats_participated" not in minion:
                minion["combats_participated"] = 0
            
            if "enemies_defeated" not in minion:
                minion["enemies_defeated"] = 0
            
            if "total_experience_gained" not in minion:
                minion["total_experience_gained"] = 0
            
            if "experience" not in minion:
                minion["experience"] = 0
            
            if "experience_to_next" not in minion:
                # Get base stats for this minion type to set proper XP requirement
                base_stats = self._get_minion_base_stats(minion.get("type", "goblin"))
                minion["experience_to_next"] = base_stats["xp_to_next"]
            
            if "abilities" not in minion:
                # Get base abilities for this minion type
                base_stats = self._get_minion_base_stats(minion.get("type", "goblin"))
                minion["abilities"] = base_stats["abilities"].copy()
            
            # Ensure ability_cooldowns field exists
            if "ability_cooldowns" not in minion:
                # Get base ability cooldowns for this minion type
                base_stats = self._get_minion_base_stats(minion.get("type", "goblin"))
                minion["ability_cooldowns"] = base_stats.get("ability_cooldowns", {}).copy()
            
            # Ensure level field exists
            if "level" not in minion:
                minion["level"] = 1
            
            # Add combat ability and cooldown fields
            if "combat_ability" not in minion:
                minion["combat_ability"] = None
            if "ability_cooldowns" not in minion:
                minion["ability_cooldowns"] = {}
        
        if self.minions:
            print("🔧 Fixed minion data compatibility for leveling system")


# Example usage and testing
if __name__ == "__main__":
    """
    Test Code Block
    ===============
    
    This block contains test code that runs when this file is executed directly.
    It creates a test player and demonstrates the basic functionality.
    """
    
    print("Testing Player class...")  # Test message
    
    # Create a test player
    test_player = Player("TestCharacter")
    
    # Display initial status
    print(test_player.get_status())
    
    # Test gaining experience and leveling up
    test_player.gain_experience(150)  # Should trigger a level up
    
    # Test taking damage
    test_player.take_damage(20)
    
    # Test healing
    test_player.heal(10)
    
    # Display final status
    print(test_player.get_status())
    
    print("Player class test completed!")  # Test completion message 