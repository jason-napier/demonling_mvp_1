# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Status Conditions Module
============================================

This module implements a comprehensive status condition system for combat.
Status conditions add strategic depth by providing various effects like damage over time,
stat modifications, and control effects.

Author: Beginner Developer
Date: 2025
"""

import random
import time
from enum import Enum


class StatusType(Enum):
    """
    Status Type Enumeration
    ======================
    
    This enumeration defines all possible types of status conditions.
    Each type has different effects and behaviors.
    """
    
    # Damage over time effects
    POISON = "poison"           # Deals damage each turn
    BLEEDING = "bleeding"       # Deals damage each turn, can stack
    BURNING = "burning"         # Deals damage each turn, reduces healing
    
    # Stat modification effects
    WEAKENED = "weakened"       # Reduces attack power
    VULNERABLE = "vulnerable"   # Reduces defense
    ENERGIZED = "energized"     # Increases attack power
    PROTECTED = "protected"     # Increases defense
    
    # Control effects
    STUNNED = "stunned"        # Cannot act for duration
    SILENCED = "silenced"      # Cannot use abilities
    
    # Healing effects
    REGENERATING = "regenerating"  # Heals each turn
    SHIELDED = "shielded"      # Absorbs damage
    
    # Special effects
    MARKED = "marked"          # Takes extra damage from specific sources
    ENRAGED = "enraged"        # Increased damage but takes more damage


class StatusCondition:
    """
    Status Condition Class
    =====================
    
    This class represents a single status condition applied to a character.
    Each status condition has a type, duration, intensity, and specific effects.
    """
    
    def __init__(self, status_type, duration=3, intensity=1, source=None):
        """
        Status Condition Constructor
        ===========================
        
        This method initializes a new status condition.
        
        Parameters:
        - status_type: The type of status condition (from StatusType enum)
        - duration: How many turns the status lasts (default: 3)
        - intensity: The strength of the effect (default: 1)
        - source: What caused this status condition (optional)
        """
        
        self.status_type = status_type
        self.duration = duration
        self.intensity = intensity
        self.source = source
        self.turn_applied = 0  # Will be set when applied to a character
        
        # Status condition descriptions for UI
        self.descriptions = {
            StatusType.POISON: "Poisoned - Takes damage each turn",
            StatusType.BLEEDING: "Bleeding - Takes damage each turn",
            StatusType.BURNING: "Burning - Takes damage each turn, reduced healing",
            StatusType.WEAKENED: "Weakened - Reduced attack power",
            StatusType.VULNERABLE: "Vulnerable - Reduced defense",
            StatusType.ENERGIZED: "Energized - Increased attack power",
            StatusType.PROTECTED: "Protected - Increased defense",
            StatusType.STUNNED: "Stunned - Cannot act",
            StatusType.SILENCED: "Silenced - Cannot use abilities",
            StatusType.REGENERATING: "Regenerating - Heals each turn",
            StatusType.SHIELDED: "Shielded - Absorbs damage",
            StatusType.MARKED: "Marked - Takes extra damage",
            StatusType.ENRAGED: "Enraged - Increased damage but vulnerable"
        }
    
    def get_description(self, combat_round=None):
        """
        Get Description Method
        =====================
        
        This method returns a human-readable description of the status condition.
        
        Parameters:
        - combat_round: Current combat round (optional, for calculating remaining duration)
        
        Returns:
        - str: Description of the status condition
        """
        base_desc = self.descriptions.get(self.status_type, f"Unknown status: {self.status_type.value}")
        
        # Calculate remaining duration if combat_round is provided
        if combat_round is not None and hasattr(self, 'turn_applied'):
            remaining_duration = self.duration - (combat_round - self.turn_applied)
            remaining_duration = max(0, remaining_duration)  # Ensure it's not negative
            
            if remaining_duration > 1:
                base_desc += f" ({remaining_duration} turns remaining)"
            elif remaining_duration == 1:
                base_desc += f" (1 turn remaining)"
            else:
                base_desc += f" (expires this turn)"
        elif self.duration > 1:
            # Fallback to showing total duration if combat_round not provided
            base_desc += f" ({self.duration} turns)"
        
        if self.intensity > 1:
            base_desc += f" [x{self.intensity}]"
        
        return base_desc
    
    def get_icon(self):
        """
        Get Icon Method
        ===============
        
        This method returns an emoji icon for the status condition.
        
        Returns:
        - str: Emoji icon for the status condition
        """
        icons = {
            StatusType.POISON: "☠️",
            StatusType.BLEEDING: "🩸",
            StatusType.BURNING: "🔥",
            StatusType.WEAKENED: "💪",
            StatusType.VULNERABLE: "🛡️",
            StatusType.ENERGIZED: "⚡",
            StatusType.PROTECTED: "🛡️",
            StatusType.STUNNED: "💫",
            StatusType.SILENCED: "🤐",
            StatusType.REGENERATING: "💚",
            StatusType.SHIELDED: "🛡️",
            StatusType.MARKED: "🎯",
            StatusType.ENRAGED: "😤"
        }
        return icons.get(self.status_type, "❓")
    
    def apply_effect(self, target, combat_round):
        """
        Apply Effect Method
        ===================
        
        This method applies the status condition's effect to the target.
        Called each turn while the status is active.
        
        Parameters:
        - target: The character affected by this status (Player, Enemy, or Minion)
        - combat_round: Current combat round number
        
        Returns:
        - dict: Effect results with messages and data
        """
        effect_result = {
            "messages": [],
            "damage_dealt": 0,
            "healing_done": 0,
            "stat_changes": {},
            "status_removed": False
        }
        
        # Apply effects based on status type
        if self.status_type == StatusType.POISON:
            # Poison deals damage each turn (15% of max HP)
            damage = int(target.max_health * 0.15 * self.intensity)
            if hasattr(target, 'take_damage'):
                target.take_damage(damage)
                effect_result["damage_dealt"] = damage
                effect_result["messages"].append(f"☠️ {target.name} takes {damage} poison damage!")
        
        elif self.status_type == StatusType.BLEEDING:
            # Bleeding deals damage each turn (20% of max HP)
            damage = int(target.max_health * 0.20 * self.intensity)
            if hasattr(target, 'take_damage'):
                target.take_damage(damage)
                effect_result["damage_dealt"] = damage
                effect_result["messages"].append(f"🩸 {target.name} takes {damage} bleeding damage!")
        
        elif self.status_type == StatusType.BURNING:
            # Burning deals damage each turn (25% of max HP)
            damage = int(target.max_health * 0.25 * self.intensity)
            if hasattr(target, 'take_damage'):
                target.take_damage(damage)
                effect_result["damage_dealt"] = damage
                effect_result["messages"].append(f"🔥 {target.name} takes {damage} burn damage!")
        
        elif self.status_type == StatusType.REGENERATING:
            # Regeneration heals each turn (20% of max HP)
            healing = int(target.max_health * 0.20 * self.intensity)
            if hasattr(target, 'heal'):
                target.heal(healing)
                effect_result["healing_done"] = healing
                effect_result["messages"].append(f"💚 {target.name} regenerates {healing} health!")
        
        elif self.status_type == StatusType.STUNNED:
            # Stunned prevents actions
            effect_result["messages"].append(f"💫 {target.name} is stunned and cannot act!")
        
        elif self.status_type == StatusType.SHIELDED:
            # Shielded absorbs damage (30% of max HP)
            shield_amount = int(target.max_health * 0.30 * self.intensity)
            effect_result["messages"].append(f"🛡️ {target.name} has a shield absorbing up to {shield_amount} damage!")
        
        return effect_result
    
    def get_stat_modifiers(self, target=None):
        """
        Get Stat Modifiers Method
        =========================
        
        This method returns stat modifications caused by this status condition.
        Now uses percentage-based scaling for better balance across levels.
        
        Parameters:
        - target: The character to calculate modifiers for (optional, for percentage-based scaling)
        
        Returns:
        - dict: Stat modifications with stat names as keys and modifier values as values
        """
        modifiers = {}
        
        if self.status_type == StatusType.WEAKENED:
            # Reduce attack by 25% of base attack
            if target and hasattr(target, 'attack'):
                modifiers["attack"] = int(-target.attack * 0.25 * self.intensity)
            else:
                modifiers["attack"] = -5 * self.intensity  # Fallback for non-character targets
        
        elif self.status_type == StatusType.VULNERABLE:
            # Reduce defense by 25% of base defense
            if target and hasattr(target, 'defense'):
                modifiers["defense"] = int(-target.defense * 0.25 * self.intensity)
            else:
                modifiers["defense"] = -5 * self.intensity  # Fallback for non-character targets
        
        elif self.status_type == StatusType.ENERGIZED:
            # Increase attack by 25% of base attack
            if target and hasattr(target, 'attack'):
                modifiers["attack"] = int(target.attack * 0.25 * self.intensity)
            else:
                modifiers["attack"] = 5 * self.intensity  # Fallback for non-character targets
        
        elif self.status_type == StatusType.PROTECTED:
            # Increase defense by 25% of base defense
            if target and hasattr(target, 'defense'):
                modifiers["defense"] = int(target.defense * 0.25 * self.intensity)
            else:
                modifiers["defense"] = 5 * self.intensity  # Fallback for non-character targets
        
        elif self.status_type == StatusType.ENRAGED:
            # Increase attack by 30%, decrease defense by 15%
            if target and hasattr(target, 'attack') and hasattr(target, 'defense'):
                modifiers["attack"] = int(target.attack * 0.30 * self.intensity)
                modifiers["defense"] = int(-target.defense * 0.15 * self.intensity)
            else:
                modifiers["attack"] = 3 * self.intensity  # Fallback
                modifiers["defense"] = -1 * self.intensity  # Fallback
        
        return modifiers
    
    def can_stack_with(self, other_status):
        """
        Can Stack With Method
        =====================
        
        This method determines if this status condition can stack with another.
        Some status conditions can have multiple instances with different intensities.
        
        Parameters:
        - other_status: Another StatusCondition to check stacking with
        
        Returns:
        - bool: True if the status conditions can stack
        """
        # Status conditions that can stack
        stackable_statuses = [
            StatusType.BLEEDING,
            StatusType.REGENERATING,
            StatusType.SHIELDED
        ]
        
        return self.status_type in stackable_statuses and other_status.status_type == self.status_type
    
    def merge_with(self, other_status):
        """
        Merge With Method
        =================
        
        This method merges this status condition with another of the same type.
        Used when stacking status conditions.
        
        Parameters:
        - other_status: Another StatusCondition to merge with
        
        Returns:
        - StatusCondition: New merged status condition
        """
        if not self.can_stack_with(other_status):
            return self
        
        # Merge by taking the longer duration and higher intensity
        new_duration = max(self.duration, other_status.duration)
        new_intensity = self.intensity + other_status.intensity
        
        return StatusCondition(self.status_type, new_duration, new_intensity, self.source)


class StatusManager:
    """
    Status Manager Class
    ===================
    
    This class manages status conditions for a character (Player, Enemy, or Minion).
    It handles applying, removing, and tracking all active status conditions.
    """
    
    def __init__(self):
        """
        Status Manager Constructor
        =========================
        
        This method initializes a new status manager for a character.
        """
        self.active_statuses = {}  # Dictionary of status_type -> StatusCondition
        self.status_history = []   # List of all status conditions that have been applied
    
    def apply_status(self, status_condition, target, combat_round):
        """
        Apply Status Method
        ===================
        
        This method applies a status condition to the target.
        
        Parameters:
        - status_condition: The StatusCondition to apply
        - target: The character to apply the status to
        - combat_round: Current combat round number
        
        Returns:
        - dict: Result with success status and messages
        """
        status_type = status_condition.status_type
        
        # Check if target is immune to this status type
        if self.is_immune_to(status_type, target):
            return {
                "success": False,
                "message": f"❌ {target.name} is immune to {status_type.value}!"
            }
        
        # Set the turn when this status was applied
        status_condition.turn_applied = combat_round
        
        # Check if status already exists
        if status_type in self.active_statuses:
            existing_status = self.active_statuses[status_type]
            
            if status_condition.can_stack_with(existing_status):
                # Stack the status conditions
                merged_status = existing_status.merge_with(status_condition)
                self.active_statuses[status_type] = merged_status
                
                return {
                    "success": True,
                    "message": f"📈 {target.name}'s {status_type.value} intensity increased to {merged_status.intensity}!",
                    "status_applied": merged_status
                }
            else:
                # Always refresh the duration when the same status is applied again
                # This is the standard behavior for most status effects
                self.active_statuses[status_type] = status_condition
                
                return {
                    "success": True,
                    "message": f"🔄 {target.name}'s {status_type.value} duration refreshed to {status_condition.duration} turns!",
                    "status_applied": status_condition
                }
        else:
            # Apply new status condition
            self.active_statuses[status_type] = status_condition
            
            return {
                "success": True,
                "message": f"{status_condition.get_icon()} {target.name} is now {status_condition.get_description(combat_round)}!",
                "status_applied": status_condition
            }
    
    def remove_status(self, status_type, target):
        """
        Remove Status Method
        ====================
        
        This method removes a specific status condition from the target.
        
        Parameters:
        - status_type: The type of status condition to remove
        - target: The character to remove the status from
        
        Returns:
        - bool: True if status was removed, False if it wasn't active
        """
        if status_type in self.active_statuses:
            removed_status = self.active_statuses.pop(status_type)
            self.status_history.append(removed_status)
            
            return True
        return False
    
    def clear_all_statuses(self, target):
        """
        Clear All Statuses Method
        =========================
        
        This method removes all active status conditions from the target.
        
        Parameters:
        - target: The character to clear statuses from
        
        Returns:
        - int: Number of statuses removed
        """
        count = len(self.active_statuses)
        self.status_history.extend(self.active_statuses.values())
        self.active_statuses.clear()
        return count
    
    def process_turn_effects(self, target, combat_round):
        """
        Process Turn Effects Method
        ===========================
        
        This method processes all active status conditions for a character's turn.
        Called at the beginning of each character's turn.
        
        Parameters:
        - target: The character whose turn it is
        - combat_round: Current combat round number
        
        Returns:
        - dict: Combined effect results from all status conditions
        """
        combined_effects = {
            "messages": [],
            "damage_dealt": 0,
            "healing_done": 0,
            "stat_changes": {},
            "statuses_removed": []
        }
        
        # Process each active status condition
        statuses_to_remove = []
        
        for status_type, status_condition in self.active_statuses.items():
            # Apply the status effect
            effect_result = status_condition.apply_effect(target, combat_round)
            
            # Combine effects
            combined_effects["messages"].extend(effect_result["messages"])
            combined_effects["damage_dealt"] += effect_result["damage_dealt"]
            combined_effects["healing_done"] += effect_result["healing_done"]
            
            # Combine stat changes
            stat_modifiers = status_condition.get_stat_modifiers(target)
            for stat, modifier in stat_modifiers.items():
                if stat in combined_effects["stat_changes"]:
                    combined_effects["stat_changes"][stat] += modifier
                else:
                    combined_effects["stat_changes"][stat] = modifier
            
            # Check if status should expire
            if combat_round - status_condition.turn_applied >= status_condition.duration:
                statuses_to_remove.append(status_type)
                combined_effects["statuses_removed"].append(status_type)
                combined_effects["messages"].append(f"✨ {target.name}'s {status_type.value} has worn off!")
        
        # Remove expired statuses
        for status_type in statuses_to_remove:
            self.remove_status(status_type, target)
        
        return combined_effects
    
    def get_active_statuses(self):
        """
        Get Active Statuses Method
        ==========================
        
        This method returns all currently active status conditions.
        
        Returns:
        - dict: Dictionary of status_type -> StatusCondition
        """
        return self.active_statuses.copy()
    
    def has_status(self, status_type):
        """
        Has Status Method
        =================
        
        This method checks if the character has a specific status condition.
        
        Parameters:
        - status_type: The type of status condition to check for
        
        Returns:
        - bool: True if the status is active
        """
        return status_type in self.active_statuses
    
    def get_status_count(self):
        """
        Get Status Count Method
        =======================
        
        This method returns the number of active status conditions.
        
        Returns:
        - int: Number of active status conditions
        """
        return len(self.active_statuses)
    
    def is_immune_to(self, status_type, target):
        """
        Is Immune To Method
        ===================
        
        This method checks if the target is immune to a specific status type.
        Some characters may have natural immunities or temporary immunities.
        
        Parameters:
        - status_type: The type of status condition to check immunity for
        - target: The character to check immunity for
        
        Returns:
        - bool: True if the character is immune to this status type
        """
        # Check for natural immunities based on character type
        if hasattr(target, 'enemy_type'):
            # Enemy-specific immunities
            if target.enemy_type == "skeleton":
                # Skeletons are immune to poison and bleeding
                return status_type in [StatusType.POISON, StatusType.BLEEDING]
            elif target.enemy_type == "fire_elemental":
                # Fire elementals are immune to burning
                return status_type == StatusType.BURNING
        
        # Check for temporary immunities from active statuses
        if self.has_status(StatusType.PROTECTED):
            # Protected status provides immunity to some negative effects
            protected_immunities = [
                StatusType.WEAKENED,
                StatusType.VULNERABLE
            ]
            return status_type in protected_immunities
        
        return False
    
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
        display_info = []
        
        for status_type, status_condition in self.active_statuses.items():
            # Calculate remaining duration if combat_round is provided
            remaining_duration = None
            if combat_round is not None and hasattr(status_condition, 'turn_applied'):
                remaining_duration = status_condition.duration - (combat_round - status_condition.turn_applied)
                remaining_duration = max(0, remaining_duration)  # Ensure it's not negative
            
            display_info.append({
                "icon": status_condition.get_icon(),
                "name": status_type.value.title(),
                "description": status_condition.get_description(combat_round),
                "duration": remaining_duration if remaining_duration is not None else status_condition.duration,
                "intensity": status_condition.intensity
            })
        
        return display_info


# Factory functions for creating common status conditions
def create_poison(duration=3, intensity=1, source=None):
    """Create a poison status condition"""
    return StatusCondition(StatusType.POISON, duration, intensity, source)

def create_bleeding(duration=3, intensity=1, source=None):
    """Create a bleeding status condition"""
    return StatusCondition(StatusType.BLEEDING, duration, intensity, source)

def create_burning(duration=3, intensity=1, source=None):
    """Create a burning status condition"""
    return StatusCondition(StatusType.BURNING, duration, intensity, source)

def create_stun(duration=1, intensity=1, source=None):
    """Create a stun status condition"""
    return StatusCondition(StatusType.STUNNED, duration, intensity, source)

def create_weakened(duration=3, intensity=1, source=None):
    """Create a weakened status condition"""
    return StatusCondition(StatusType.WEAKENED, duration, intensity, source)

def create_vulnerable(duration=3, intensity=1, source=None):
    """Create a vulnerable status condition"""
    return StatusCondition(StatusType.VULNERABLE, duration, intensity, source)

def create_regeneration(duration=3, intensity=1, source=None):
    """Create a regeneration status condition"""
    return StatusCondition(StatusType.REGENERATING, duration, intensity, source)

def create_energized(duration=3, intensity=1, source=None):
    """Create an energized status condition"""
    return StatusCondition(StatusType.ENERGIZED, duration, intensity, source)

def create_protected(duration=3, intensity=1, source=None):
    """Create a protected status condition"""
    return StatusCondition(StatusType.PROTECTED, duration, intensity, source)

def create_silenced(duration=2, intensity=1, source=None):
    """Create a silenced status condition"""
    return StatusCondition(StatusType.SILENCED, duration, intensity, source)

def create_shielded(duration=3, intensity=1, source=None):
    """Create a shielded status condition"""
    return StatusCondition(StatusType.SHIELDED, duration, intensity, source)

def create_marked(duration=3, intensity=1, source=None):
    """Create a marked status condition"""
    return StatusCondition(StatusType.MARKED, duration, intensity, source)

def create_enraged(duration=3, intensity=1, source=None):
    """Create an enraged status condition"""
    return StatusCondition(StatusType.ENRAGED, duration, intensity, source)

def create_strengthened(duration=3, intensity=1, source=None):
    """Create a strengthened status condition"""
    return StatusCondition(StatusType.ENERGIZED, duration, intensity, source)

def create_resistant(duration=3, intensity=1, source=None):
    """Create a resistant status condition"""
    return StatusCondition(StatusType.PROTECTED, duration, intensity, source) 