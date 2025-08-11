# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Game Logic Package
=======================================

This package contains all the core game logic for the Demonling RPG.
It includes player management, combat systems, inventory, and world management.

Author: Beginner Developer
Date: 2025
"""

# This file makes the 'game' directory a Python package
# When you import from 'game', Python will look for this file first

# Version information for the game package
__version__ = '1.0.0'
__author__ = 'Beginner Developer'

# Import statements for easy access to game modules
# These will be uncommented as we create the actual modules

# from .player import Player
# from .enemy import Enemy
# from .combat import CombatSystem
from .inventory import Inventory
# from .world import World

print("Game package initialized - Demonling RPG Game Logic Loaded") 