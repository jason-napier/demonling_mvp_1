# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Quest System Module
=======================================

This module manages the quest system for the Demonling RPG.
It handles quest chains, progression, rewards, and tutorial content.

Author: Beginner Developer
Date: 2025
"""

# Import json for loading quest data
import json

# Import os for file path operations
import os

# Import random for quest rewards and enemy encounters
import random

# Import time for quest timing
import time


class QuestSystem:
    """
    Quest System Class
    ==================
    
    This class manages all quest-related functionality including:
    - Quest chains and progression
    - Tutorial system for new players
    - Quest rewards and completion tracking
    - Quest unlocking based on player progress
    """
    
    def __init__(self):
        """
        Quest System Constructor
        ========================
        
        This method initializes the quest system and loads quest data.
        """
        
        # Load quest configuration from the game config file
        self.quest_data = self.load_quest_data()
        
        # Initialize quest tracking
        self.completed_quests = []  # List of completed quest IDs
        self.current_quest_chain = "tutorial_chain"  # Start with tutorial
        self.quest_progress = {}  # Progress within quest chains
        
        # Tutorial state tracking
        self.tutorial_completed = False
        self.tutorial_step = 0
        
        # Active quest tracking for combat integration
        self.active_quest = None  # Currently active quest (if any)
        
        print("Quest system initialized!")  # Debug message
    
    def load_quest_data(self):
        """
        Load Quest Data Method
        ======================
        
        This method loads quest configuration from the game config file.
        
        Returns:
        - dict: Quest configuration data
        """
        
        try:
            # Load the game configuration file
            config_path = "data/game_config.json"
            
            if os.path.exists(config_path):
                with open(config_path, 'r') as file:
                    config_data = json.load(file)
                
                # Return the quest chains section
                return config_data.get('quest_chains', {})
            else:
                print(f"❌ Config file not found: {config_path}")  # Error message
                return {}
                
        except Exception as e:
            print(f"❌ Error loading quest data: {e}")  # Error message
            return {}
    
    def get_available_quests(self, player):
        """
        Get Available Quests Method
        ===========================
        
        This method returns a list of quests that the player can currently access.
        For new players, only tutorial quests are available.
        Non-tutorial quests are repeatable for farming and training.
        
        Parameters:
        - player: The player object to check quest availability for
        
        Returns:
        - list: List of available quest dictionaries
        """
        
        available_quests = []
        
        # Check if tutorial is completed
        if player.level == 0 and not self.tutorial_completed:
            # Show tutorial quests for new players
            tutorial_chain = self.quest_data.get('tutorial_chain', {})
            tutorial_quests = tutorial_chain.get('quests', [])
            
            for quest in tutorial_quests:
                if quest.get('tutorial_step', 0) == self.tutorial_step:
                    quest_copy = quest.copy()
                    quest_copy['chain_id'] = 'tutorial_chain'
                    quest_copy['is_repeatable'] = False  # Tutorial quests are not repeatable
                    available_quests.append(quest_copy)
        else:
            # Show regular quests for players who completed tutorial
            for chain_id, chain_data in self.quest_data.items():
                # Skip tutorial chain for experienced players
                if chain_id == 'tutorial_chain':
                    continue
                
                # Check if chain is unlocked
                if self.is_chain_unlocked(chain_id, player):
                    quests = chain_data.get('quests', [])
                    
                    for quest in quests:
                        # Check if individual quest is unlocked
                        if self.is_quest_unlocked(quest, player):
                            quest_copy = quest.copy()
                            quest_copy['chain_id'] = chain_id
                            quest_copy['is_repeatable'] = True  # Regular quests are repeatable
                            available_quests.append(quest_copy)
        
        return available_quests

    def is_chain_unlocked(self, chain_id, player):
        """
        Check if a quest chain is unlocked for the player
        
        Parameters:
        - chain_id: The ID of the quest chain to check
        - player: The player object
        
        Returns:
        - bool: True if the chain is unlocked, False otherwise
        """
        
        chain_data = self.quest_data.get(chain_id, {})
        unlock_requirement = chain_data.get('unlock_requirement')
        
        if not unlock_requirement:
            return True  # No requirement means always unlocked
        
        # Check if tutorial is completed (basic requirement)
        if unlock_requirement == "Complete tutorial":
            return self.tutorial_completed
        
        # Check if another chain needs to be completed
        if unlock_requirement.startswith("Complete "):
            required_chain = unlock_requirement.replace("Complete ", "")
            return self.is_chain_completed(required_chain)
        
        return True  # Default to unlocked if requirement is unclear
    
    def is_quest_unlocked(self, quest, player):
        """
        Check if an individual quest is unlocked for the player
        
        Parameters:
        - quest: The quest dictionary to check
        - player: The player object
        
        Returns:
        - bool: True if the quest is unlocked, False otherwise
        """
        
        # Check if quest has an unlock requirement
        unlock_requirement = quest.get('unlock_requirement')
        
        if not unlock_requirement:
            return True  # No requirement means always unlocked
        
        # Check if another chain needs to be completed
        if unlock_requirement.startswith("Complete "):
            required_chain = unlock_requirement.replace("Complete ", "")
            return self.is_chain_completed(required_chain)
        
        return True  # Default to unlocked if requirement is unclear
    
    def is_chain_completed(self, chain_id):
        """
        Check if a quest chain is completed
        
        Parameters:
        - chain_id: The ID of the quest chain to check
        
        Returns:
        - bool: True if the chain is completed, False otherwise
        """
        
        chain_data = self.quest_data.get(chain_id, {})
        quests = chain_data.get('quests', [])
        
        # Check if all quests in the chain are completed
        for quest in quests:
            if quest['id'] not in self.completed_quests:
                return False
        
        return True

    def get_chain_info(self, chain_id):
        """
        Get information about a quest chain
        
        Parameters:
        - chain_id: The ID of the quest chain
        
        Returns:
        - dict: Chain information including name and description
        """
        
        chain_data = self.quest_data.get(chain_id, {})
        return {
            'name': chain_data.get('name', chain_id.replace('_', ' ').title()),
            'description': chain_data.get('description', ''),
            'unlock_requirement': chain_data.get('unlock_requirement', '')
        }
    
    def can_start_quest(self, quest_id, player):
        """
        Can Start Quest Method
        ======================
        
        This method checks if the player can start a specific quest.
        It verifies energy requirements and quest prerequisites.
        
        Parameters:
        - quest_id: The ID of the quest to check
        - player: The player object to check against
        
        Returns:
        - bool: True if the player can start the quest, False otherwise
        """
        
        # Find the quest in the quest data
        quest = self.find_quest_by_id(quest_id)
        
        if not quest:
            return False
        
        # Check if player has enough energy
        energy_cost = quest.get('energy_cost', 0)
        if player.energy < energy_cost:
            return False
        
        # Check if quest is already completed (only block tutorial quests from being repeated)
        if quest_id in self.completed_quests:
            # Check if this is a tutorial quest (non-repeatable)
            quest = self.find_quest_by_id(quest_id)
            if quest and quest.get('tutorial_step') is not None:
                return False  # Tutorial quests cannot be repeated
            # Regular quests can be repeated for farming
        
        # For tutorial quests, check tutorial step
        if quest.get('tutorial_step') is not None:
            if quest['tutorial_step'] != self.tutorial_step:
                return False
        
        return True
    
    def find_quest_by_id(self, quest_id):
        """
        Find Quest By ID Method
        =======================
        
        This method finds a quest by its ID in the quest data.
        
        Parameters:
        - quest_id: The ID of the quest to find
        
        Returns:
        - dict: Quest data if found, None otherwise
        """
        
        # Search through all quest chains
        for chain_name, chain_data in self.quest_data.items():
            quests = chain_data.get('quests', [])
            
            for quest in quests:
                if quest.get('id') == quest_id:
                    return quest
        
        return None
    
    def start_quest(self, quest_id, player):
        """
        Start Quest Method
        ==================
        
        This method starts a quest for the player.
        It spends energy and returns the quest data.
        
        Parameters:
        - quest_id: The ID of the quest to start
        - player: The player object starting the quest
        
        Returns:
        - dict: Quest data if started successfully, None otherwise
        """
        
        # Check if player can start the quest
        if not self.can_start_quest(quest_id, player):
            return None
        
        # Find the quest data
        quest = self.find_quest_by_id(quest_id)
        
        if not quest:
            return None
        
        # Spend energy for the quest
        energy_cost = quest.get('energy_cost', 0)
        if not player.spend_energy(energy_cost):
            return None
        
        # Set as active quest if it requires combat
        if self.quest_requires_combat(quest_id):
            self.set_active_quest(quest_id)
            print(f"⚔️ Started combat quest: {quest.get('name', 'Unknown Quest')}")  # Debug message
        else:
            print(f"🎯 Started quest: {quest.get('name', 'Unknown Quest')}")  # Debug message
        
        return quest
    
    def complete_quest(self, quest_id, player):
        """
        Complete Quest Method
        =====================
        
        This method completes a quest and gives rewards to the player.
        
        Parameters:
        - quest_id: The ID of the quest to complete
        - player: The player object completing the quest
        
        Returns:
        - dict: Reward data if completed successfully, None otherwise
        """
        
        # Find the quest data
        quest = self.find_quest_by_id(quest_id)
        
        if not quest:
            return None
        
        # Check if quest is already completed (only for non-repeatable quests)
        # Tutorial quests are not repeatable, but regular quests are
        if quest_id in self.completed_quests:
            # Check if this is a tutorial quest (non-repeatable)
            if quest.get('tutorial_step') is not None:
                return None  # Tutorial quests cannot be repeated
            # For regular quests, we allow completion for farming
            # and give rewards every time for training and farming purposes
            print(f"🔄 Repeating quest {quest_id} for farming - giving rewards")
            # Continue with normal reward distribution below
        
        # Get quest rewards
        rewards = quest.get('rewards', {})
        
        # Give rewards to player
        xp_reward = rewards.get('xp', 0)
        gold_reward = rewards.get('gold', 0)
        soul_shards_reward = rewards.get('soul_shards', 0)
        item_rewards = rewards.get('items', {})
        
        # Apply rewards
        if xp_reward > 0:
            player.gain_experience(xp_reward)
        
        if gold_reward > 0:
            player.gold += gold_reward
        
        if soul_shards_reward > 0:
            player.soul_shards += soul_shards_reward
        
        # Apply item rewards
        for item_id, quantity in item_rewards.items():
            success = player.add_item(item_id, quantity)
            if success:
                print(f"📦 Received {quantity}x {item_id} from quest!")  # Debug message
            else:
                print(f"❌ Failed to add {quantity}x {item_id} to inventory!")  # Error message
        
        # Handle special rewards
        special_reward = rewards.get('special_reward')
        if special_reward:
            if special_reward == "goblin_minion":
                # Add goblin minion to player's minion collection
                if hasattr(player, 'add_minion'):
                    player.add_minion("goblin")
                    print(f"🎭 Special Reward: Goblin Minion unlocked!")  # Special reward message
                else:
                    print(f"🎭 Special Reward: Goblin Minion (minion system not implemented yet)")  # Fallback message
            else:
                print(f"🎭 Special Reward: {special_reward}")  # Generic special reward message
        
        # Mark quest as completed (only for tutorial quests or first-time completion)
        if quest.get('tutorial_step') is not None or quest_id not in self.completed_quests:
            self.completed_quests.append(quest_id)
        
        # Clear active quest if this was the active quest
        if self.active_quest == quest_id:
            self.clear_active_quest()
        
        # Handle tutorial progression
        if quest.get('tutorial_step') is not None:
            self.tutorial_step += 1
            
            # Check if tutorial is complete
            tutorial_chain = self.quest_data.get('tutorial_chain', {})
            tutorial_quests = tutorial_chain.get('quests', [])
            
            if self.tutorial_step >= len(tutorial_quests):
                self.tutorial_completed = True
                self.current_quest_chain = "goblin_gambit_chain"
                # Clear tutorial quests from completed list to avoid confusion
                self.completed_quests = [q for q in self.completed_quests if not q.startswith('tutorial_')]
                print("🎉 Tutorial completed! Regular quests unlocked!")  # Celebration message
        
        print(f"✅ Completed quest: {quest.get('name', 'Unknown Quest')}")  # Debug message
        print(f"💰 Rewards: {xp_reward} XP, {gold_reward} Gold, {soul_shards_reward} Soul Shards")  # Debug message
        if item_rewards:
            print(f"📦 Items: {item_rewards}")  # Debug message
        
        return rewards
    
    def quest_requires_combat(self, quest_id):
        """
        Quest Requires Combat Method
        ============================
        
        This method checks if a quest requires combat to complete.
        
        Parameters:
        - quest_id: The ID of the quest to check
        
        Returns:
        - bool: True if quest requires combat, False otherwise
        """
        quest = self.find_quest_by_id(quest_id)
        if not quest:
            return False
        
        enemy_type = quest.get('enemy', 'none')
        return enemy_type != 'none'
    
    def get_quest_enemy(self, quest_id):
        """
        Get Quest Enemy Method
        ======================
        
        This method gets the enemy type for a quest.
        
        Parameters:
        - quest_id: The ID of the quest to check
        
        Returns:
        - str: Enemy type for the quest, or 'none' if no enemy
        """
        quest = self.find_quest_by_id(quest_id)
        if not quest:
            return 'none'
        
        return quest.get('enemy', 'none')
    
    def get_quest_enemy_count(self, quest_id):
        """
        Get Quest Enemy Count Method
        ============================
        
        This method gets the number of enemies for a quest.
        
        Parameters:
        - quest_id: The ID of the quest to check
        
        Returns:
        - int: Number of enemies for the quest, defaults to 1
        """
        quest = self.find_quest_by_id(quest_id)
        if not quest:
            return 1
        
        return quest.get('enemy_count', 1)
    
    def get_quest_special_reward(self, quest_id):
        """
        Get Quest Special Reward Method
        ===============================
        
        This method gets the special reward for a quest.
        
        Parameters:
        - quest_id: The ID of the quest to check
        
        Returns:
        - str: Special reward type, or None if no special reward
        """
        quest = self.find_quest_by_id(quest_id)
        if not quest:
            return None
        
        rewards = quest.get('rewards', {})
        return rewards.get('special_reward')
    
    def set_active_quest(self, quest_id):
        """
        Set Active Quest Method
        =======================
        
        This method sets the currently active quest for combat integration.
        
        Parameters:
        - quest_id: The ID of the quest to set as active
        """
        self.active_quest = quest_id
    
    def clear_active_quest(self):
        """
        Clear Active Quest Method
        =========================
        
        This method clears the currently active quest.
        """
        self.active_quest = None
    
    def get_active_quest(self):
        """
        Get Active Quest Method
        =======================
        
        This method gets the currently active quest.
        
        Returns:
        - str: Active quest ID, or None if no active quest
        """
        return self.active_quest
    
    def get_quest_description(self, quest_id):
        """
        Get Quest Description Method
        ============================
        
        This method returns a formatted description of a quest.
        
        Parameters:
        - quest_id: The ID of the quest to describe
        
        Returns:
        - str: Formatted quest description
        """
        
        quest = self.find_quest_by_id(quest_id)
        
        if not quest:
            return "Quest not found"
        
        description = f"""
🎯 {quest.get('name', 'Unknown Quest')}
{quest.get('description', 'No description available')}

Energy Cost: {quest.get('energy_cost', 0)} ⚡
Enemy: {quest.get('enemy', 'Unknown')}

Rewards:
• {quest.get('rewards', {}).get('xp', 0)} Experience Points
• {quest.get('rewards', {}).get('gold', 0)} Gold
• {quest.get('rewards', {}).get('soul_shards', 0)} Soul Shards
"""
        
        return description
    
    def get_tutorial_status(self):
        """
        Get Tutorial Status Method
        ==========================
        
        This method returns the current tutorial status.
        
        Returns:
        - dict: Tutorial status information
        """
        
        tutorial_chain = self.quest_data.get('tutorial_chain', {})
        tutorial_quests = tutorial_chain.get('quests', [])
        
        return {
            'completed': self.tutorial_completed,
            'current_step': self.tutorial_step,
            'total_steps': len(tutorial_quests),
            'progress': f"{self.tutorial_step}/{len(tutorial_quests)}" if tutorial_quests else "0/0"
        }
    
    def save_game(self):
        """
        Save Game Method
        ================
        
        This method saves quest system data for later loading.
        
        Returns:
        - dict: Quest system data to be saved
        """
        
        try:
            # Prepare quest system data for saving
            quest_data = {
                'completed_quests': self.completed_quests,
                'current_quest_chain': self.current_quest_chain,
                'quest_progress': self.quest_progress,
                'tutorial_completed': self.tutorial_completed,
                'tutorial_step': self.tutorial_step,
                'active_quest': self.active_quest
            }
            
            print("Quest system data prepared for saving!")
            return quest_data
            
        except Exception as e:
            print(f"❌ Error preparing quest system data: {e}")
            return {}
    
    def load_game(self, save_data):
        """
        Load Game Method
        ================
        
        This method loads quest system data from saved game data.
        
        Parameters:
        - save_data: Dictionary containing saved quest system data
        """
        
        try:
            # Load quest tracking data
            self.completed_quests = save_data.get('completed_quests', [])
            self.current_quest_chain = save_data.get('current_quest_chain', 'tutorial_chain')
            self.quest_progress = save_data.get('quest_progress', {})
            
            # Load tutorial state
            self.tutorial_completed = save_data.get('tutorial_completed', False)
            self.tutorial_step = save_data.get('tutorial_step', 0)
            
            # Load active quest
            self.active_quest = save_data.get('active_quest', None)
            
            print("Quest system data loaded successfully!")
            
        except Exception as e:
            print(f"❌ Error loading quest system data: {e}")
            # Reset to default values if loading fails
            self.completed_quests = []
            self.current_quest_chain = "tutorial_chain"
            self.quest_progress = {}
            self.tutorial_completed = False
            self.tutorial_step = 0
            self.active_quest = None


# Example usage and testing
if __name__ == "__main__":
    """
    Test Code Block
    ===============
    
    This block contains test code that runs when this file is executed directly.
    It tests the quest system functionality.
    """
    
    print("Testing Quest System...")  # Test message
    
    # Create a quest system instance
    quest_system = QuestSystem()
    
    # Test quest data loading
    print(f"Loaded {len(quest_system.quest_data)} quest chains")  # Debug message
    
    # Test tutorial status
    tutorial_status = quest_system.get_tutorial_status()
    print(f"Tutorial status: {tutorial_status}")  # Debug message
    
    print("Quest system test completed!")  # Test completion message 