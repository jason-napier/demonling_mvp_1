# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Inventory System Module
============================================

This module contains the Inventory class and related item management systems.
It handles item storage, item effects, and inventory operations for the player.

Author: Beginner Developer
Date: 2025
"""

# Import json for loading item configurations
import json

# Import os for file path operations
import os

# Import random for random item effects
import random

# Import time for item cooldowns and timers
import time


class Item:
    """
    Item Class
    ==========
    
    This class represents an individual item in the game.
    Each item has properties like name, type, effects, and usage.
    
    Attributes:
    - item_id: Unique identifier for the item
    - name: Display name of the item
    - type: Type of item (consumable, equipment, currency, etc.)
    - description: Item description
    - effect: What the item does when used
    - value: Numerical value for the effect
    - price: Cost to buy the item
    - sprite: Image file for the item
    - stackable: Whether multiple items can stack
    - quantity: Number of this item (for stackable items)
    """
    
    def __init__(self, item_id, name, item_type, description, effect, value, price, sprite, stackable=True):
        """
        Item Constructor
        ================
        
        This method initializes a new item with its properties.
        
        Parameters:
        - item_id: Unique identifier for the item
        - name: Display name of the item
        - item_type: Type of item (consumable, equipment, etc.)
        - description: Item description
        - effect: What the item does when used
        - value: Numerical value for the effect
        - price: Cost to buy the item
        - sprite: Image file for the item
        - stackable: Whether multiple items can stack (default: True)
        """
        
        # Basic item properties
        self.item_id = item_id          # Unique identifier
        self.name = name                # Display name
        self.type = item_type           # Item type (consumable, equipment, etc.)
        self.description = description  # Item description
        self.effect = effect            # What the item does
        self.value = value              # Numerical effect value
        self.price = price              # Cost to buy
        self.sprite = sprite            # Image file
        self.stackable = stackable      # Whether items can stack
        self.quantity = 1               # Number of items (for stackable items)
        
        # Usage tracking
        self.last_used = 0              # Timestamp of last use
        self.cooldown = 0               # Cooldown time in seconds (0 = no cooldown)
    
    def can_use(self):
        """
        Can Use Method
        ==============
        
        This method checks if the item can be used (no cooldown active).
        
        Returns:
        - bool: True if item can be used, False otherwise
        """
        
        # Check if item has a cooldown
        if self.cooldown > 0:
            current_time = time.time()
            time_since_last_use = current_time - self.last_used
            
            # Return True if cooldown has expired
            return time_since_last_use >= self.cooldown
        
        # No cooldown, can always use
        return True
    
    def get_cooldown_remaining(self):
        """
        Get Cooldown Remaining Method
        =============================
        
        This method calculates how much cooldown time remains.
        
        Returns:
        - float: Seconds remaining on cooldown (0 if no cooldown)
        """
        
        if self.cooldown <= 0:
            return 0
        
        current_time = time.time()
        time_since_last_use = current_time - self.last_used
        remaining = self.cooldown - time_since_last_use
        
        return max(0, remaining)
    
    def use(self, player):
        """
        Use Item Method
        ===============
        
        This method applies the item's effect to the player.
        
        Parameters:
        - player: The player object to apply effects to
        
        Returns:
        - dict: Result of using the item with success status and message
        """
        
        # Check if item can be used
        if not self.can_use():
            cooldown_remaining = self.get_cooldown_remaining()
            return {
                "success": False,
                "message": f"⏰ {self.name} is on cooldown for {cooldown_remaining:.1f} seconds"
            }
        
        # Apply item effect based on type
        result = self._apply_effect(player)
        
        # Update last used time if successful
        if result["success"]:
            self.last_used = time.time()
        
        return result
    
    def _apply_effect(self, player):
        """
        Apply Effect Method (Private)
        =============================
        
        This method applies the specific effect of the item to the player.
        
        Parameters:
        - player: The player object to apply effects to
        
        Returns:
        - dict: Result of applying the effect
        """
        
        try:
            # Handle different effect types
            if self.effect == "heal":
                # Heal the player
                old_health = player.current_health
                player.heal(self.value)
                health_gained = player.current_health - old_health
                
                return {
                    "success": True,
                    "message": f"💚 Used {self.name} and restored {health_gained} health!"
                }
            
            elif self.effect == "restore_mana":
                # Restore mana (if mana system is implemented)
                # For now, just return a placeholder message
                return {
                    "success": True,
                    "message": f"🔮 Used {self.name} and restored {self.value} mana!"
                }
            
            elif self.effect == "add_gold":
                # Add gold to player
                player.gold += self.value
                return {
                    "success": True,
                    "message": f"💰 Used {self.name} and gained {self.value} gold!"
                }
            
            elif self.effect == "random_reward":
                # Give random reward (for treasure chests, etc.)
                rewards = self._generate_random_reward()
                return {
                    "success": True,
                    "message": f"🎁 Opened {self.name} and found: {rewards}"
                }
            
            elif self.effect == "learn_spell":
                # Learn a new spell (placeholder for future implementation)
                return {
                    "success": True,
                    "message": f"📜 Used {self.name} and learned a new spell!"
                }
            
            elif self.effect == "apply_status":
                # Apply a status condition to the player
                try:
                    # Import status condition functions here to avoid circular imports
                    from .status_conditions import (
                        create_poison, create_bleeding, create_burning, create_stun,
                        create_weakened, create_vulnerable, create_regeneration,
                        create_protected, create_silenced, create_shielded, create_marked,
                        create_strengthened, create_resistant
                    )
                    
                    # Get the status type from the item value
                    status_type_str = self.value
                    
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
                    
                    if status_type_str not in status_factories:
                        return {
                            "success": False,
                            "message": f"❌ Unknown status type: {status_type_str}"
                        }
                    
                    # Create and apply the status condition
                    # Default duration of 3 turns for testing
                    factory_func = status_factories[status_type_str]
                    status_condition = factory_func(duration=3, intensity=1, source="item")
                    success = player.apply_status_condition(status_condition, combat_round=0)
                    
                    if success:
                        return {
                            "success": True,
                            "message": f"💀 Used {self.name} and applied {status_type_str.lower()} status!"
                        }
                    else:
                        return {
                            "success": False,
                            "message": f"❌ Failed to apply {status_type_str.lower()} status!"
                        }
                        
                except Exception as e:
                    return {
                        "success": False,
                        "message": f"❌ Error applying status: {str(e)}"
                    }
            
            else:
                # Unknown effect type
                return {
                    "success": False,
                    "message": f"❌ Unknown effect type: {self.effect}"
                }
        
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ Error using {self.name}: {str(e)}"
            }
    
    def _generate_random_reward(self):
        """
        Generate Random Reward Method (Private)
        =======================================
        
        This method generates a random reward for items like treasure chests.
        
        Returns:
        - str: Description of the random reward
        """
        
        # Simple random reward system
        rewards = [
            f"{random.randint(10, 50)} gold",
            f"{random.randint(5, 20)} XP",
            f"{random.randint(1, 3)} Soul Shards",
            "a mysterious potion",
            "an ancient scroll"
        ]
        
        return random.choice(rewards)
    
    def to_dict(self):
        """
        To Dictionary Method
        ====================
        
        This method converts the item to a dictionary for saving.
        
        Returns:
        - dict: Item data as dictionary
        """
        
        return {
            "item_id": self.item_id,
            "name": self.name,
            "type": self.type,
            "description": self.description,
            "effect": self.effect,
            "value": self.value,
            "price": self.price,
            "sprite": self.sprite,
            "stackable": self.stackable,
            "quantity": self.quantity,
            "last_used": self.last_used,
            "cooldown": self.cooldown
        }
    
    @classmethod
    def from_dict(cls, item_data):
        """
        From Dictionary Method (Class Method)
        =====================================
        
        This method creates an item from a dictionary (for loading).
        
        Parameters:
        - item_data: Dictionary containing item data
        
        Returns:
        - Item: New item instance
        """
        
        # Create item with basic properties
        item = cls(
            item_id=item_data["item_id"],
            name=item_data["name"],
            item_type=item_data["type"],
            description=item_data["description"],
            effect=item_data["effect"],
            value=item_data["value"],
            price=item_data["price"],
            sprite=item_data["sprite"],
            stackable=item_data.get("stackable", True)
        )
        
        # Set additional properties
        item.quantity = item_data.get("quantity", 1)
        item.last_used = item_data.get("last_used", 0)
        item.cooldown = item_data.get("cooldown", 0)
        
        return item
    
    def __str__(self):
        """
        String Representation Method
        ============================
        
        This method provides a string representation of the item.
        
        Returns:
        - str: String representation of the item
        """
        
        if self.stackable and self.quantity > 1:
            return f"{self.name} (x{self.quantity})"
        else:
            return self.name


class Inventory:
    """
    Inventory Class
    ===============
    
    This class manages the player's inventory of items.
    It handles adding, removing, using, and organizing items.
    
    Attributes:
    - items: List of Item objects in the inventory
    - max_slots: Maximum number of inventory slots
    - item_config: Dictionary of item configurations loaded from game config
    """
    
    def __init__(self, max_slots=20):
        """
        Inventory Constructor
        =====================
        
        This method initializes a new inventory with specified capacity.
        
        Parameters:
        - max_slots: Maximum number of inventory slots (default: 20)
        """
        
        self.items = []                    # List of Item objects
        self.max_slots = max_slots         # Maximum inventory capacity
        self.item_config = {}              # Item configurations from game config
        
        # Load item configurations
        self._load_item_config()
    
    def _load_item_config(self):
        """
        Load Item Config Method (Private)
        =================================
        
        This method loads item configurations from the game config file.
        """
        
        try:
            # Get the path to the game config file
            config_path = os.path.join(os.path.dirname(__file__), "..", "data", "game_config.json")
            
            # Load the configuration file
            with open(config_path, 'r', encoding='utf-8') as file:
                config = json.load(file)
            
            # Extract item configurations
            self.item_config = config.get("items", {})
            
            print(f"📦 Loaded {len(self.item_config)} item configurations")  # Debug message
            
        except Exception as e:
            print(f"❌ Error loading item config: {e}")  # Error message
            self.item_config = {}
    
    def add_item(self, item_id, quantity=1):
        """
        Add Item Method
        ===============
        
        This method adds an item to the inventory by item ID.
        
        Parameters:
        - item_id: ID of the item to add
        - quantity: Number of items to add (default: 1)
        
        Returns:
        - bool: True if item was added successfully, False otherwise
        """
        
        # Check if item exists in configuration
        if item_id not in self.item_config:
            print(f"❌ Unknown item ID: {item_id}")  # Error message
            return False
        
        # Get item configuration
        item_data = self.item_config[item_id]
        
        # Check if item is stackable
        if item_data.get("stackable", True):
            # Look for existing stack of this item
            for item in self.items:
                if item.item_id == item_id:
                    # Add to existing stack
                    item.quantity += quantity
                    print(f"📦 Added {quantity}x {item.name} to existing stack")  # Debug message
                    return True
            
            # Create new stack if no existing stack found
            if len(self.items) < self.max_slots:
                # Create new item instance
                item = Item(
                    item_id=item_id,
                    name=item_data["name"],
                    item_type=item_data["type"],
                    description=item_data["description"],
                    effect=item_data["effect"],
                    value=item_data["value"],
                    price=item_data["price"],
                    sprite=item_data["sprite"],
                    stackable=item_data.get("stackable", True)
                )
                item.quantity = quantity
                
                # Add to inventory
                self.items.append(item)
                print(f"📦 Added {quantity}x {item.name} to inventory")  # Debug message
                return True
            else:
                print(f"❌ Inventory is full! Cannot add {item_id}")  # Error message
                return False
        else:
            # Non-stackable item - add individual items
            for _ in range(quantity):
                if len(self.items) < self.max_slots:
                    # Create new item instance
                    item = Item(
                        item_id=item_id,
                        name=item_data["name"],
                        item_type=item_data["type"],
                        description=item_data["description"],
                        effect=item_data["effect"],
                        value=item_data["value"],
                        price=item_data["price"],
                        sprite=item_data["sprite"],
                        stackable=False
                    )
                    
                    # Add to inventory
                    self.items.append(item)
                    print(f"📦 Added {item.name} to inventory")  # Debug message
                else:
                    print(f"❌ Inventory is full! Cannot add more {item_id}")  # Error message
                    return False
            
            return True
    
    def remove_item(self, item_id, quantity=1):
        """
        Remove Item Method
        ==================
        
        This method removes an item from the inventory by item ID.
        
        Parameters:
        - item_id: ID of the item to remove
        - quantity: Number of items to remove (default: 1)
        
        Returns:
        - bool: True if item was removed successfully, False otherwise
        """
        
        # Find the item in inventory
        for i, item in enumerate(self.items):
            if item.item_id == item_id:
                if item.stackable:
                    # Stackable item - reduce quantity
                    if item.quantity >= quantity:
                        item.quantity -= quantity
                        
                        # Remove item if quantity reaches 0
                        if item.quantity <= 0:
                            self.items.pop(i)
                            print(f"📦 Removed all {item.name} from inventory")  # Debug message
                        else:
                            print(f"📦 Removed {quantity}x {item.name} from inventory")  # Debug message
                        
                        return True
                    else:
                        print(f"❌ Not enough {item.name} in inventory")  # Error message
                        return False
                else:
                    # Non-stackable item - remove individual items
                    if quantity == 1:
                        removed_item = self.items.pop(i)
                        print(f"📦 Removed {removed_item.name} from inventory")  # Debug message
                        return True
                    else:
                        print(f"❌ Cannot remove multiple non-stackable items at once")  # Error message
                        return False
        
        print(f"❌ Item {item_id} not found in inventory")  # Error message
        return False
    
    def use_item(self, item_id, player):
        """
        Use Item Method
        ===============
        
        This method uses an item from the inventory.
        
        Parameters:
        - item_id: ID of the item to use
        - player: Player object to apply effects to
        
        Returns:
        - dict: Result of using the item
        """
        
        # Find the item in inventory
        for item in self.items:
            if item.item_id == item_id:
                # Check if item can be used
                if not item.can_use():
                    cooldown_remaining = item.get_cooldown_remaining()
                    return {
                        "success": False,
                        "message": f"⏰ {item.name} is on cooldown for {cooldown_remaining:.1f} seconds"
                    }
                
                # Use the item
                result = item.use(player)
                
                # Remove item if it's a consumable and use was successful
                if result["success"] and item.type == "consumable":
                    self.remove_item(item_id, 1)
                
                return result
        
        return {
            "success": False,
            "message": f"❌ Item {item_id} not found in inventory"
        }
    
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
        
        total_count = 0
        
        for item in self.items:
            if item.item_id == item_id:
                total_count += item.quantity
        
        return total_count
    
    def has_item(self, item_id, quantity=1):
        """
        Has Item Method
        ===============
        
        This method checks if the inventory has a specific item.
        
        Parameters:
        - item_id: ID of the item to check
        - quantity: Minimum quantity required (default: 1)
        
        Returns:
        - bool: True if inventory has the item, False otherwise
        """
        
        return self.get_item_count(item_id) >= quantity
    
    def get_inventory_space(self):
        """
        Get Inventory Space Method
        ==========================
        
        This method returns information about inventory space.
        
        Returns:
        - dict: Dictionary with used and total slots
        """
        
        return {
            "used_slots": len(self.items),
            "total_slots": self.max_slots,
            "available_slots": self.max_slots - len(self.items)
        }
    
    def get_items_by_type(self, item_type):
        """
        Get Items By Type Method
        ========================
        
        This method returns all items of a specific type.
        
        Parameters:
        - item_type: Type of items to return
        
        Returns:
        - list: List of items of the specified type
        """
        
        return [item for item in self.items if item.type == item_type]
    
    def to_dict(self):
        """
        To Dictionary Method
        ====================
        
        This method converts the inventory to a dictionary for saving.
        
        Returns:
        - dict: Inventory data as dictionary
        """
        
        return {
            "items": [item.to_dict() for item in self.items],
            "max_slots": self.max_slots
        }
    
    def load_from_dict(self, inventory_data):
        """
        Load From Dictionary Method
        ===========================
        
        This method loads inventory data from a dictionary.
        
        Parameters:
        - inventory_data: Dictionary containing inventory data
        """
        
        # Clear current inventory
        self.items = []
        
        # Load items
        if "items" in inventory_data:
            for item_data in inventory_data["items"]:
                item = Item.from_dict(item_data)
                self.items.append(item)
        
        # Load max slots
        if "max_slots" in inventory_data:
            self.max_slots = inventory_data["max_slots"]
    
    def __str__(self):
        """
        String Representation Method
        ============================
        
        This method provides a string representation of the inventory.
        
        Returns:
        - str: String representation of the inventory
        """
        
        if not self.items:
            return "📦 Inventory is empty"
        
        space_info = self.get_inventory_space()
        result = f"📦 Inventory ({space_info['used_slots']}/{space_info['total_slots']} slots):\n"
        
        for item in self.items:
            result += f"  - {item}\n"
        
        return result 