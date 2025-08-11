# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Talent System Module
=========================================

This module defines the talent grid system for the demonling game.
Players can select new abilities and passive effects as they level up,
providing meaningful choices in character progression.

Author: Beginner Developer
Date: 2025
"""

import json
import random
from typing import Dict, List, Optional, Tuple


class Talent:
    """
    Talent Class
    ===========
    
    This class represents a single talent that can be selected by the player.
    Each talent provides either a passive effect or a special combat ability.
    """
    
    def __init__(self, talent_id: str, name: str, description: str, 
                 talent_type: str, level_requirement: int, 
                 effects: Dict, prerequisites: List[str] = None):
        """
        Talent Constructor
        ==================
        
        This method initializes a talent with its properties and effects.
        
        Parameters:
        - talent_id: Unique identifier for the talent
        - name: Display name of the talent
        - description: Detailed description of what the talent does
        - talent_type: Type of talent ('passive', 'combat', 'ultimate')
        - level_requirement: Minimum level required to select this talent
        - effects: Dictionary of effects this talent provides
        - prerequisites: List of talent IDs that must be unlocked first
        """
        
        self.talent_id = talent_id
        self.name = name
        self.description = description
        self.talent_type = talent_type
        self.level_requirement = level_requirement
        self.effects = effects
        self.prerequisites = prerequisites or []
        self.is_unlocked = False
        self.is_selected = False
    
    def can_select(self, player_level: int, unlocked_talents: List[str]) -> Tuple[bool, str]:
        """
        Can Select Method
        =================
        
        This method checks if the player can select this talent.
        
        Parameters:
        - player_level: Current player level
        - unlocked_talents: List of talent IDs the player has already unlocked
        
        Returns:
        - tuple: (can_select, reason) - whether talent can be selected and why/why not
        """
        
        # Check level requirement
        if player_level < self.level_requirement:
            return False, f"Requires level {self.level_requirement}"
        
        # Check prerequisites
        for prereq in self.prerequisites:
            if prereq not in unlocked_talents:
                return False, f"Requires {prereq}"
        
        # Check if already selected
        if self.is_selected:
            return False, "Already selected"
        
        return True, "Available"
    
    def apply_effects(self, player) -> Dict:
        """
        Apply Effects Method
        ===================
        
        This method applies the talent's effects to the player.
        
        Parameters:
        - player: The player object to apply effects to
        
        Returns:
        - dict: Information about what effects were applied
        """
        
        applied_effects = {}
        
        for effect_type, effect_value in self.effects.items():
            if effect_type == "health_bonus":
                player.max_health += effect_value
                player.health = min(player.health + effect_value, player.max_health)
                applied_effects["health"] = f"+{effect_value} Max Health"
                
            elif effect_type == "attack_bonus":
                player.attack += effect_value
                applied_effects["attack"] = f"+{effect_value} Attack"
                
            elif effect_type == "defense_bonus":
                player.defense += effect_value
                applied_effects["defense"] = f"+{effect_value} Defense"
                
                    elif effect_type == "agility_bonus":
            # player.agility += effect_value  # Agility removed
            # applied_effects["agility"] = f"+{effect_value} Agility"  # Agility removed
            pass
                
            elif effect_type == "energy_bonus":
                player.max_energy += effect_value
                player.energy = min(player.energy + effect_value, player.max_energy)
                applied_effects["energy"] = f"+{effect_value} Max Energy"
                
            elif effect_type == "energy_regen_bonus":
                player.energy_regen_rate += effect_value
                applied_effects["energy_regen"] = f"+{effect_value} Energy/Hour"
                
            elif effect_type == "combat_ability":
                # Add combat ability to player's abilities list
                if effect_value not in player.abilities:
                    player.abilities.append(effect_value)
                applied_effects["ability"] = f"Unlocked: {effect_value}"
        
        return applied_effects


class TalentGrid:
    """
    Talent Grid Class
    ================
    
    This class manages the talent grid system, including available talents,
    selection logic, and progression tracking.
    """
    
    def __init__(self):
        """
        Talent Grid Constructor
        ======================
        
        This method initializes the talent grid with all available talents.
        """
        
        self.talents = {}
        self.selected_talents = []
        self.talent_points = 0
        self._initialize_talents()
    
    def _initialize_talents(self):
        """
        Initialize Talents Method
        =========================
        
        This method creates all available talents in the talent grid.
        """
        
        # Tier 1 Talents (Level 1-5) - Basic improvements
        self.talents["health_1"] = Talent(
            "health_1", "Demonic Vitality", 
            "Your demonic nature grants you increased health.",
            "passive", 1, {"health_bonus": 20}
        )
        
        self.talents["attack_1"] = Talent(
            "attack_1", "Sharpened Claws", 
            "Your demonic claws become more deadly.",
            "passive", 1, {"attack_bonus": 3}
        )
        
        self.talents["defense_1"] = Talent(
            "defense_1", "Infernal Hide", 
            "Your demonic skin becomes tougher.",
            "passive", 1, {"defense_bonus": 2}
        )
        
                # self.talents["agility_1"] = Talent(  # Agility removed
        #     "agility_1", "Demonic Reflexes",
        #     "Your demonic reflexes improve your agility.",
        #     "passive", 1, {"agility_bonus": 2}
        # )
        
        # Tier 2 Talents (Level 5-10) - Enhanced abilities
        self.talents["energy_1"] = Talent(
            "energy_1", "Dark Energy", 
            "Your demonic essence provides more energy.",
            "passive", 5, {"energy_bonus": 5}
        )
        
        self.talents["energy_regen_1"] = Talent(
            "energy_regen_1", "Rapid Recovery", 
            "Your energy regenerates faster.",
            "passive", 5, {"energy_regen_bonus": 1}
        )
        
        self.talents["double_strike"] = Talent(
            "double_strike", "Twin Strike", 
            "Sometimes attack twice in one turn.",
            "combat", 5, {"combat_ability": "Double Strike"}
        )
        
        self.talents["life_steal"] = Talent(
            "life_steal", "Life Drain", 
            "Steal health from enemies when attacking.",
            "combat", 5, {"combat_ability": "Life Steal"}
        )
        
        # Tier 3 Talents (Level 10-15) - Advanced abilities
        self.talents["health_2"] = Talent(
            "health_2", "Demonic Fortitude", 
            "Your demonic nature grants even greater health.",
            "passive", 10, {"health_bonus": 30}, ["health_1"]
        )
        
        self.talents["attack_2"] = Talent(
            "attack_2", "Razor Claws", 
            "Your demonic claws become razor-sharp.",
            "passive", 10, {"attack_bonus": 5}, ["attack_1"]
        )
        
        self.talents["critical_strike"] = Talent(
            "critical_strike", "Critical Strike", 
            "Chance to deal massive damage.",
            "combat", 10, {"combat_ability": "Critical Strike"}
        )
        
        self.talents["defensive_stance"] = Talent(
            "defensive_stance", "Defensive Stance", 
            "Take reduced damage when defending.",
            "combat", 10, {"combat_ability": "Defensive Stance"}
        )
        
        # Tier 4 Talents (Level 15-20) - Master abilities
        self.talents["energy_2"] = Talent(
            "energy_2", "Infinite Dark", 
            "Your demonic essence provides vast energy reserves.",
            "passive", 15, {"energy_bonus": 10}, ["energy_1"]
        )
        
        self.talents["energy_regen_2"] = Talent(
            "energy_regen_2", "Instant Recovery", 
            "Your energy regenerates very rapidly.",
            "passive", 15, {"energy_regen_bonus": 2}, ["energy_regen_1"]
        )
        
        self.talents["demon_form"] = Talent(
            "demon_form", "Demon Form", 
            "Transform into a more powerful demonic form.",
            "ultimate", 15, {"combat_ability": "Demon Form"}
        )
        
        self.talents["soul_harvest"] = Talent(
            "soul_harvest", "Soul Harvest", 
            "Harvest souls from defeated enemies for bonuses.",
            "combat", 15, {"combat_ability": "Soul Harvest"}
        )
        
        # Tier 5 Talents (Level 20+) - Legendary abilities
        self.talents["health_3"] = Talent(
            "health_3", "Immortal Essence", 
            "Your demonic nature makes you nearly immortal.",
            "passive", 20, {"health_bonus": 50}, ["health_2"]
        )
        
        self.talents["attack_3"] = Talent(
            "attack_3", "Soul Rend", 
            "Your attacks can rend the very soul of enemies.",
            "passive", 20, {"attack_bonus": 8}, ["attack_2"]
        )
        
        self.talents["demon_lord"] = Talent(
            "demon_lord", "Demon Lord Ascension", 
            "Ascend to true demon lord status.",
            "ultimate", 25, {"combat_ability": "Demon Lord Form"}
        )
    
    def get_available_talents(self, player_level: int) -> List[Talent]:
        """
        Get Available Talents Method
        ============================
        
        This method returns all talents that the player can currently select.
        
        Parameters:
        - player_level: Current player level
        
        Returns:
        - list: List of available Talent objects
        """
        
        available = []
        
        for talent in self.talents.values():
            can_select, reason = talent.can_select(player_level, self.selected_talents)
            if can_select:
                available.append(talent)
        
        return available
    
    def get_talent_by_id(self, talent_id: str) -> Optional[Talent]:
        """
        Get Talent By ID Method
        =======================
        
        This method returns a talent by its ID.
        
        Parameters:
        - talent_id: The ID of the talent to find
        
        Returns:
        - Talent: The talent object, or None if not found
        """
        
        return self.talents.get(talent_id)
    
    def select_talent(self, talent_id: str, player) -> Tuple[bool, str, Dict]:
        """
        Select Talent Method
        ===================
        
        This method allows the player to select a talent.
        
        Parameters:
        - talent_id: The ID of the talent to select
        - player: The player object to apply effects to
        
        Returns:
        - tuple: (success, message, effects) - whether selection succeeded and what happened
        """
        
        # Check if talent exists
        talent = self.get_talent_by_id(talent_id)
        if not talent:
            return False, "Talent not found", {}
        
        # Check if player can select this talent
        can_select, reason = talent.can_select(player.level, self.selected_talents)
        if not can_select:
            return False, f"Cannot select talent: {reason}", {}
        
        # Check if player has talent points
        if self.talent_points <= 0:
            return False, "No talent points available", {}
        
        # Select the talent
        talent.is_selected = True
        self.selected_talents.append(talent_id)
        self.talent_points -= 1
        
        # Apply the talent's effects
        effects = talent.apply_effects(player)
        
        return True, f"Selected {talent.name}!", effects
    
    def add_talent_point(self, amount: int = 1):
        """
        Add Talent Point Method
        =======================
        
        This method adds talent points to the player.
        
        Parameters:
        - amount: Number of talent points to add
        """
        
        self.talent_points += amount
    
    def get_talent_grid_display(self, player_level: int) -> str:
        """
        Get Talent Grid Display Method
        ==============================
        
        This method returns a formatted string showing the talent grid.
        
        Parameters:
        - player_level: Current player level
        
        Returns:
        - str: Formatted talent grid display
        """
        
        display = f"🎯 TALENT GRID (Points: {self.talent_points})\n"
        display += "=" * 50 + "\n\n"
        
        # Group talents by tier
        tiers = {
            "Tier 1 (Level 1-5)": [],
            "Tier 2 (Level 5-10)": [],
            "Tier 3 (Level 10-15)": [],
            "Tier 4 (Level 15-20)": [],
            "Tier 5 (Level 20+)": []
        }
        
        for talent in self.talents.values():
            if talent.level_requirement <= 5:
                tiers["Tier 1 (Level 1-5)"].append(talent)
            elif talent.level_requirement <= 10:
                tiers["Tier 2 (Level 5-10)"].append(talent)
            elif talent.level_requirement <= 15:
                tiers["Tier 3 (Level 10-15)"].append(talent)
            elif talent.level_requirement <= 20:
                tiers["Tier 4 (Level 15-20)"].append(talent)
            else:
                tiers["Tier 5 (Level 20+)"].append(talent)
        
        # Display each tier
        for tier_name, tier_talents in tiers.items():
            if tier_talents:  # Only show tiers with talents
                display += f"{tier_name}:\n"
                display += "-" * len(tier_name) + "\n"
                
                for talent in tier_talents:
                    # Status indicator
                    if talent.is_selected:
                        status = "✅ SELECTED"
                    elif talent.talent_id in self.selected_talents:
                        status = "🔓 UNLOCKED"
                    else:
                        can_select, reason = talent.can_select(player_level, self.selected_talents)
                        if can_select:
                            status = "🟢 AVAILABLE"
                        else:
                            status = f"🔴 {reason}"
                    
                    display += f"[{status}] {talent.name} (Level {talent.level_requirement})\n"
                    display += f"    {talent.description}\n"
                    
                    # Show prerequisites if any
                    if talent.prerequisites:
                        prereq_names = [self.talents[prereq].name for prereq in talent.prerequisites if prereq in self.talents]
                        if prereq_names:
                            display += f"    Requires: {', '.join(prereq_names)}\n"
                    
                    display += "\n"
        
        return display
    
    def save_talent_data(self) -> Dict:
        """
        Save Talent Data Method
        =======================
        
        This method returns the talent system data for saving.
        
        Returns:
        - dict: Talent system data to save
        """
        
        return {
            "selected_talents": self.selected_talents,
            "talent_points": self.talent_points
        }
    
    def load_talent_data(self, data: Dict):
        """
        Load Talent Data Method
        =======================
        
        This method loads talent system data from saved data.
        
        Parameters:
        - data: Talent system data to load
        """
        
        self.selected_talents = data.get("selected_talents", [])
        self.talent_points = data.get("talent_points", 0)
        
        # Update talent selection status
        for talent_id in self.selected_talents:
            if talent_id in self.talents:
                self.talents[talent_id].is_selected = True


# Example usage and testing
if __name__ == "__main__":
    """
    Test Code Block
    ===============
    
    This block contains test code that runs when this file is executed directly.
    It tests the talent system functionality.
    """
    
    print("Testing Talent System...")  # Test message
    
    # Create talent grid
    talent_grid = TalentGrid()
    
    # Test getting available talents for different levels
    for level in [1, 5, 10, 15, 20]:
        available = talent_grid.get_available_talents(level)
        print(f"Level {level}: {len(available)} talents available")
        
        for talent in available[:3]:  # Show first 3
            print(f"  - {talent.name} (Level {talent.level_requirement})")
    
    print("Talent system test completed!")  # Test completion message 