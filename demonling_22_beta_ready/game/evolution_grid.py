# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Evolution Grid System Module
================================================

This module defines the Evolution Grid system for the demonling game.
Players progress through a 5x5 grid, unlocking adjacent tiles as they level up,
creating branching evolution paths and strategic choices.

Author: Beginner Developer
Date: 2025
"""

import json
import random
from typing import Dict, List, Optional, Tuple, Set


class TileEffect:
    """
    Tile Effect Class
    ================
    
    This class represents the effect of a single tile in the evolution grid.
    Each tile provides stat boosts, abilities, traits, or special effects.
    """
    
    def __init__(self, label: str, flavor_text: str, effect_type: str, effect_value):
        """
        Tile Effect Constructor
        ======================
        
        This method initializes a tile effect with its properties.
        
        Parameters:
        - label: Short display name for the tile (e.g., "ATK+1", "Heal")
        - flavor_text: Description of the effect
        - effect_type: Type of effect ('stat_boost', 'ability', 'trait', 'special')
        - effect_value: The effect magnitude or parameter
        """
        
        self.label = label
        self.flavor_text = flavor_text
        self.effect_type = effect_type
        self.effect_value = effect_value
    
    def apply_to(self, player):
        """
        Apply To Method
        ===============
        
        This method applies the tile effect to the player.
        
        Parameters:
        - player: The player object to apply effects to
        """
        
        if self.effect_type == "stat_boost":
            # Apply stat boosts (hp, atk, def, agi, mag, energy, energy_regen)
            for stat, value in self.effect_value.items():
                if stat == "hp":
                    player.max_health += value
                    player.current_health = min(player.current_health + value, player.max_health)
                elif stat == "atk":
                    player.attack += value
                elif stat == "def":
                    player.defense += value
                elif stat == "agi":
                    # player.agility += value  # Agility removed
                    pass  # Agility system removed
                elif stat == "mag":
                    player.magic += value
                elif stat == "energy":
                    player.max_energy += value
                    player.energy = min(player.energy + value, player.max_energy)
                elif stat == "energy_regen":
                    player.energy_regen_rate += value
                    
        elif self.effect_type == "ability":
            # Add combat ability to the combat_abilities list so it can be equipped
            if self.effect_value not in player.combat_abilities:
                player.combat_abilities.append(self.effect_value)
                print(f"⚡ Combat Ability Unlocked: {self.effect_value}")
                
        elif self.effect_type == "trait":
            # Add passive trait
            if self.effect_value not in player.traits:
                player.traits.append(self.effect_value)
                
        elif self.effect_type == "special":
            # Apply special effects
            if self.effect_value == "equipment_slot":
                player.equipment_slots += 1
            elif self.effect_value == "inventory_slot":
                player.inventory_slots += 1


class EvolutionGrid:
    """
    Evolution Grid Class
    ===================
    
    This class manages the 13x13 evolution grid system, including tile unlocking,
    adjacency checking, and progression tracking.
    """
    
    def __init__(self):
        """
        Evolution Grid Constructor
        =========================
        
        This method initializes the evolution grid with a 13x13 layout.
        Players start in the center and can unlock adjacent tiles.
        """
        
        # Grid properties (13x13 for full progression to level 100)
        self.grid_size = 13
        self.evolution_position = (6, 6)  # Current position on grid (center of 13x13)
        self.unlocked_tiles = {(6, 6)}    # Set of unlocked tile coordinates
        self.available_tiles = set()      # Tiles that can be unlocked next
        self.tile_map = {}                # Map of tile coordinates to TileEffect objects
        
        # Player progression tracking
        self.abilities = []               # List of ability IDs
        self.traits = []                  # List of passive trait IDs
        self.evolution_points = 0         # Points available for unlocking tiles
        
        # Initialize the tile map
        self._initialize_tile_map()
        
        # Update available tiles
        self._update_available_tiles()
    
    def _initialize_tile_map(self):
        """
        Initialize Tile Map Method
        ==========================
        
        This method creates the tile map for the 13x13 demonling evolution grid.
        Each tile provides different effects based on the demonling theme.
        The grid is organized in rings around the center (6,6) with strategic themes.
        """
        
        # ===== TIER 1 - CORE STATS (Ring 1, adjacent to center) =====
        # These provide the foundation for different build paths
        # 1st Ring: Attack +2 (5,6), HP +10 (6,7), Magic +2 (6,5), Defense +2 (7,6)
        
        # NORTH - Magic Path (6,5)
        self.tile_map[(6, 5)] = TileEffect(
            "MAG+2", "Your demonic magic power increases, enhancing your abilities", 
            "stat_boost", {"mag": 2}
        )
        
        # SOUTH - Health Path (6,7)
        self.tile_map[(6, 7)] = TileEffect(
            "HP+10", "Your demonic vitality increases, making you harder to kill", 
            "stat_boost", {"hp": 10}
        )
        
        # EAST - Defensive Path (7,6)
        self.tile_map[(7, 6)] = TileEffect(
            "DEF+2", "Your demonic hide toughens, reducing damage taken", 
            "stat_boost", {"def": 2}
        )
        
        # WEST - Attack Path (5,6)
        self.tile_map[(5, 6)] = TileEffect(
            "ATK+2", "Your demonic claws become sharper, dealing more damage", 
            "stat_boost", {"atk": 2}
        )
        
        # ===== TIER 2 - ACTIVE ABILITIES (Ring 2) =====
        # These provide active combat abilities that can be equipped and used in battle
        # Based on directional themes: North=Offense, South=Defense, West=Magic, East=Health/Blood Magic
        
        # NORTHWEST - Magic-based offensive ability
        self.tile_map[(5, 5)] = TileEffect(
            "Arcane Claw", "Channel demonic magic through your claws for devastating strikes", 
            "ability", "Arcane Claw"
        )
        
        # NORTHEAST - Defensive/Agility Hybrid  
        self.tile_map[(7, 5)] = TileEffect(
            "Retribution Sigil", "Place a magical sigil that counters enemy attacks", 
            "ability", "Retribution Sigil"
        )
        
        # SOUTHWEST - Health/Attack Hybrid
        self.tile_map[(5, 7)] = TileEffect(
            "Fury Strike", "Channel your rage into a powerful attack that grows stronger when wounded", 
            "ability", "Fury Strike"
        )
        
        # SOUTHEAST - Health/Agility Hybrid
        self.tile_map[(7, 7)] = TileEffect(
            "Heal", "Channel demonic energy to restore your health", 
            "ability", "Heal"
        )
        
        # ===== TIER 3 - ABILITIES (Ring 3) =====
        # These introduce active and passive abilities based on build paths
        # Additional active abilities for the 2nd ring expansion
        
        # NORTH - Magic-based offensive ability
        self.tile_map[(6, 4)] = TileEffect(
            "Arcane Shot", "Launch a concentrated bolt of demonic magic at your target", 
            "ability", "Arcane Shot"
        )
        
        # SOUTH - Blood Magic ability
        self.tile_map[(6, 8)] = TileEffect(
            "Blood Strike", "Sacrifice your own health to deal devastating damage to enemies", 
            "ability", "Blood Strike"
        )
        
        # EAST - Defensive ability
        self.tile_map[(8, 6)] = TileEffect(
            "Counter Shield", "Create a magical barrier that reflects damage back at attackers", 
            "ability", "Counter Shield"
        )
        
        # WEST - Offensive ability
        self.tile_map[(4, 6)] = TileEffect(
            "Power Attack", "Channel all your strength into a single, devastating strike", 
            "ability", "Power Attack"
        )
        
        # ===== TIER 4 - ADVANCED ABILITIES (Ring 4) =====
        # These provide more powerful effects and build synergies
        # TODO: Add real values for Tier 4 tiles
        
        # NORTHWEST - Defensive Mastery
        self.tile_map[(5, 4)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # NORTHEAST - Agility Mastery
        self.tile_map[(7, 4)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # SOUTHWEST - Health Mastery
        self.tile_map[(5, 8)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # SOUTHEAST - Attack Mastery
        self.tile_map[(7, 8)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # ===== TIER 5 - SPECIALIZATION (Ring 5) =====
        # These provide unique effects that define build identity
        # TODO: Add real values for Tier 5 tiles
        
        # NORTH - Tank Specialization
        self.tile_map[(6, 3)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # SOUTH - Berserker Specialization
        self.tile_map[(6, 9)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # EAST - Assassin Specialization
        self.tile_map[(9, 6)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # WEST - Warrior Specialization
        self.tile_map[(3, 6)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # ===== CAPSTONE ABILITIES (Four Corners) =====
        # These are the most powerful abilities, requiring significant investment
        # TODO: Add real values for Capstone tiles
        
        # NORTHWEST CORNER - Defensive Capstone
        self.tile_map[(0, 0)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # NORTHEAST CORNER - Agility Capstone
        self.tile_map[(0, 12)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # SOUTHWEST CORNER - Health Capstone
        self.tile_map[(12, 0)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # SOUTHEAST CORNER - Attack Capstone
        self.tile_map[(12, 12)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "ability", "Placeholder"
        )
        
        # ===== ENERGY AND UTILITY TILES (Scattered throughout) =====
        # These provide energy bonuses and utility effects
        # TODO: Add real values for Energy and Utility tiles
        
        # Energy tiles for questing
        self.tile_map[(0, 6)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "stat_boost", {"energy": 0}
        )
        
        self.tile_map[(12, 6)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "stat_boost", {"energy": 0}
        )
        
        # Energy regeneration tiles
        self.tile_map[(6, 0)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "stat_boost", {"energy_regen": 0}
        )
        
        self.tile_map[(6, 12)] = TileEffect(
            "???", "Placeholder tile - to be implemented", 
            "stat_boost", {"energy_regen": 0}
        )
    
    def _is_adjacent(self, new_pos: Tuple[int, int]) -> bool:
        """
        Is Adjacent Method
        ==================
        
        This method checks if the new tile is adjacent (orthogonally) to any unlocked tile.
        
        Parameters:
        - new_pos: The position to check (row, column)
        
        Returns:
        - bool: True if adjacent to an unlocked tile, False otherwise
        """
        
        for tile in self.unlocked_tiles:
            r, c = tile
            nr, nc = new_pos
            
            # Check orthogonal adjacency (up, down, left, right - no diagonals)
            if (abs(r - nr) == 1 and c == nc) or (abs(c - nc) == 1 and r == nr):
                return True
        
        return False
    
    def _update_available_tiles(self):
        """
        Update Available Tiles Method
        =============================
        
        This method updates the set of tiles that can be unlocked next.
        """
        
        self.available_tiles.clear()
        
        # Check all possible positions
        for row in range(13):
            for col in range(13):
                pos = (row, col)
                
                # Skip if already unlocked
                if pos in self.unlocked_tiles:
                    continue
                
                # Check if adjacent to an unlocked tile
                if self._is_adjacent(pos):
                    self.available_tiles.add(pos)
    
    def unlock_tile(self, new_pos: Tuple[int, int], player) -> Tuple[bool, str, Dict]:
        """
        Unlock Tile Method
        ==================
        
        This method unlocks a new evolution tile if it's adjacent to a current one.
        
        Parameters:
        - new_pos: The position to unlock (row, column)
        - player: The player object to apply effects to
        
        Returns:
        - tuple: (success, message, effects) - whether unlocking succeeded and what happened
        """
        
        # Check if position is valid
        if not (0 <= new_pos[0] < 13 and 0 <= new_pos[1] < 13):
            return False, "Invalid tile position", {}
        
        # Check if already unlocked
        if new_pos in self.unlocked_tiles:
            return False, "Tile already unlocked", {}
        
        # Check if adjacent to an unlocked tile
        if not self._is_adjacent(new_pos):
            return False, "Tile must be adjacent to an unlocked tile", {}
        
        # Check if player has evolution points
        if self.evolution_points <= 0:
            return False, "No evolution points available", {}
        
        # Unlock the tile
        self.unlocked_tiles.add(new_pos)
        self.evolution_position = new_pos
        self.evolution_points -= 1
        
        # Apply tile effect if it exists
        effects = {}
        if new_pos in self.tile_map:
            tile_effect = self.tile_map[new_pos]
            tile_effect.apply_to(player)
            
            # Track what was applied
            if tile_effect.effect_type == "stat_boost":
                for stat, value in tile_effect.effect_value.items():
                    effects[stat] = f"+{value} {stat.upper()}"
            elif tile_effect.effect_type == "ability":
                effects["ability"] = f"Unlocked: {tile_effect.effect_value}"
            elif tile_effect.effect_type == "trait":
                effects["trait"] = f"Gained: {tile_effect.effect_value}"
        
        # Update available tiles
        self._update_available_tiles()
        
        # Check if this unlocked an ability and should trigger the combat abilities tutorial
        if new_pos in self.tile_map and self.tile_map[new_pos].effect_type == "ability":
            # Check if the tutorial should be triggered
            if hasattr(player, 'check_combat_abilities_tutorial_trigger'):
                if player.check_combat_abilities_tutorial_trigger():
                    # Add a flag to indicate the tutorial should be shown
                    effects["show_combat_tutorial"] = True
        
        return True, f"Unlocked {self.tile_map.get(new_pos, 'Unknown').label if new_pos in self.tile_map else 'Unknown'}!", effects
    
    def add_evolution_point(self, amount: int = 1):
        """
        Add Evolution Point Method
        ==========================
        
        This method adds evolution points to the player.
        
        Parameters:
        - amount: Number of evolution points to add
        """
        
        self.evolution_points += amount
    
    def respec_grid(self, player) -> Tuple[bool, str, int]:
        """
        Respec Grid Method
        ==================
        
        This method resets the evolution grid and refunds all evolution points.
        It removes all applied effects and returns the player to the starting position.
        
        Parameters:
        - player: The player object to remove effects from
        
        Returns:
        - tuple: (success, message, points_refunded) - whether respec succeeded and how many points were refunded
        """
        
        # Count how many points were spent (all unlocked tiles except the starting tile)
        points_spent = len(self.unlocked_tiles) - 1  # Subtract 1 for the starting tile (6,6)
        
        if points_spent <= 0:
            return False, "No evolution points have been spent yet!", 0
        
        # Remove all applied effects from the player
        for pos in self.unlocked_tiles:
            if pos == (6, 6):  # Skip the starting tile
                continue
                
            if pos in self.tile_map:
                tile_effect = self.tile_map[pos]
                self._remove_tile_effect(tile_effect, player)
        
        # Reset the grid to starting state
        self.unlocked_tiles = {(6, 6)}  # Only the starting tile
        self.evolution_position = (6, 6)  # Back to center
        self.evolution_points += points_spent  # Add refunded points to existing unspent points
        
        # Update available tiles
        self._update_available_tiles()
        
        return True, f"Evolution grid reset! Refunded {points_spent} evolution points.", points_spent
    
    def _remove_tile_effect(self, tile_effect, player):
        """
        Remove Tile Effect Method
        =========================
        
        This method removes the effects of a tile from the player.
        This is the reverse of the apply_to method.
        
        Parameters:
        - tile_effect: The TileEffect to remove
        - player: The player object to remove effects from
        """
        
        if tile_effect.effect_type == "stat_boost":
            # Remove stat boosts (hp, atk, def, agi, mag, energy, energy_regen)
            for stat, value in tile_effect.effect_value.items():
                if stat == "hp":
                    player.max_health -= value
                    player.current_health = min(player.current_health, player.max_health)
                elif stat == "atk":
                    player.attack -= value
                elif stat == "def":
                    player.defense -= value
                elif stat == "agi":
                    # player.agility -= value  # Agility removed
                    pass  # Agility system removed
                elif stat == "mag":
                    player.magic -= value
                elif stat == "energy":
                    player.max_energy -= value
                    player.energy = min(player.energy, player.max_energy)
                elif stat == "energy_regen":
                    player.energy_regen_rate -= value
                    
        elif tile_effect.effect_type == "ability":
            # Remove combat ability from combat_abilities list
            if tile_effect.effect_value in player.combat_abilities:
                player.combat_abilities.remove(tile_effect.effect_value)
            # Also remove from equipped abilities if equipped
            if tile_effect.effect_value in player.equipped_abilities:
                player.equipped_abilities.remove(tile_effect.effect_value)
                
        elif tile_effect.effect_type == "trait":
            # Remove passive trait
            if tile_effect.effect_value in player.traits:
                player.traits.remove(tile_effect.effect_value)
                
        elif tile_effect.effect_type == "special":
            # Remove special effects
            if tile_effect.effect_value == "equipment_slot":
                player.equipment_slots -= 1
            elif tile_effect.effect_value == "inventory_slot":
                player.inventory_slots -= 1
    
    def get_evolution_grid_display(self) -> str:
        """
        Get Evolution Grid Display Method
        =================================
        
        This method returns a formatted string showing the evolution grid.
        
        Returns:
        - str: Formatted evolution grid display
        """
        
        display = f"🎯 EVOLUTION GRID (Points: {self.evolution_points})\n"
        display += "=" * 50 + "\n\n"
        
        # Create the 13x13 grid display (showing a smaller view for readability)
        # We'll show a 7x7 view centered on the player's position
        center_row, center_col = self.evolution_position
        start_row = max(0, center_row - 3)
        end_row = min(13, center_row + 4)
        start_col = max(0, center_col - 3)
        end_col = min(13, center_col + 4)
        
        for row in range(start_row, end_row):
            for col in range(start_col, end_col):
                pos = (row, col)
                
                if pos in self.unlocked_tiles:
                    # Show as unlocked (green checkmark)
                    if pos in self.tile_map:
                        tile = self.tile_map[pos]
                        display += f"[✅{tile.label}]"
                    else:
                        display += "[✅START]"
                elif pos in self.available_tiles:
                    # Show as available (blue with effect name)
                    if pos in self.tile_map:
                        tile = self.tile_map[pos]
                        display += f"[🔓{tile.label}]"
                    else:
                        display += "[🔓???]"
                else:
                    # Show as locked (gray)
                    display += "[🔒   ]"
                
                display += " "
            
            display += "\n"  # New line after each row
        
        display += "\n" + "=" * 50 + "\n\n"
        
        # Show available tiles details
        if self.available_tiles:
            display += "Available Tiles:\n"
            display += "-" * 20 + "\n"
            
            for pos in sorted(self.available_tiles):
                if pos in self.tile_map:
                    tile = self.tile_map[pos]
                    display += f"[{pos[0]},{pos[1]}] {tile.label}: {tile.flavor_text}\n"
                else:
                    display += f"[{pos[0]},{pos[1]}] Unknown tile\n"
        else:
            display += "No tiles available to unlock.\n"
        
        return display
    
    def get_tile_info(self, pos: Tuple[int, int]) -> Optional[Dict]:
        """
        Get Tile Info Method
        ====================
        
        This method returns information about a specific tile.
        
        Parameters:
        - pos: The tile position (row, column)
        
        Returns:
        - dict: Tile information, or None if tile doesn't exist
        """
        
        if pos not in self.tile_map:
            return None
        
        tile = self.tile_map[pos]
        is_unlocked = pos in self.unlocked_tiles
        is_available = pos in self.available_tiles
        
        return {
            "position": pos,
            "label": tile.label,
            "flavor_text": tile.flavor_text,
            "effect_type": tile.effect_type,
            "effect_value": tile.effect_value,
            "is_unlocked": is_unlocked,
            "is_available": is_available
        }
    
    def save_evolution_data(self) -> Dict:
        """
        Save Evolution Data Method
        ==========================
        
        This method returns the evolution grid data for saving.
        
        Returns:
        - dict: Evolution grid data to save
        """
        
        return {
            "evolution_position": self.evolution_position,
            "unlocked_tiles": list(self.unlocked_tiles),
            "available_tiles": list(self.available_tiles),
            "abilities": self.abilities,
            "traits": self.traits,
            "evolution_points": self.evolution_points
        }
    
    def load_evolution_data(self, data: Dict):
        """
        Load Evolution Data Method
        ==========================
        
        This method loads evolution grid data from saved data.
        
        Parameters:
        - data: Evolution grid data to load
        """
        
        self.evolution_position = tuple(data.get("evolution_position", (2, 2)))
        self.unlocked_tiles = set(tuple(t) for t in data.get("unlocked_tiles", [(2, 2)]))
        self.available_tiles = set(tuple(t) for t in data.get("available_tiles", []))
        self.abilities = data.get("abilities", [])
        self.traits = data.get("traits", [])
        self.evolution_points = data.get("evolution_points", 0)
        
        # Update available tiles
        self._update_available_tiles()


# Example usage and testing
if __name__ == "__main__":
    """
    Test Code Block
    ===============
    
    This block contains test code that runs when this file is executed directly.
    It tests the evolution grid system functionality.
    """
    
    print("Testing Evolution Grid System...")  # Test message
    
    # Create evolution grid
    evolution_grid = EvolutionGrid()
    
    # Test grid display
    print(evolution_grid.get_evolution_grid_display())
    
    # Test unlocking a tile
    print("\nTesting tile unlocking...")
    success, message, effects = evolution_grid.unlock_tile((1, 2), None)
    print(f"Unlock result: {success}, {message}")
    if effects:
        print(f"Effects: {effects}")
    
    print("Evolution grid system test completed!")  # Test completion message 