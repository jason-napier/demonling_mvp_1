#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Talent Grid Script
=======================

This script tests the talent grid functionality to ensure it works correctly.
"""

# Import the game modules
from game.player import Player
from game.talent_system import TalentGrid

def test_talent_grid():
    """
    Test Talent Grid Function
    =========================
    
    This function tests the talent grid system to ensure it works correctly.
    """
    print("🎯 Testing Talent Grid System...")
    print("=" * 50)
    
    # Create a new player
    player = Player()
    print(f"👤 Created player: Level {player.level}")
    
    # Check initial talent points
    print(f"🎯 Initial talent points: {player.talent_grid.talent_points}")
    
    # Give the player some levels to get talent points
    print("\n📈 Leveling up player to get talent points...")
    for i in range(5):
        player.gain_experience(100)  # Give enough XP to level up
        print(f"   Level {player.level}: {player.talent_grid.talent_points} talent points")
    
    # Get available talents
    available_talents = player.talent_grid.get_available_talents(player.level)
    print(f"\n🎯 Available talents at level {player.level}: {len(available_talents)}")
    
    # Display the talent grid
    talent_display = player.talent_grid.get_talent_grid_display(player.level)
    print("\n🎯 TALENT GRID DISPLAY:")
    print("=" * 50)
    print(talent_display)
    
    # Try to select a talent if available
    if available_talents and player.talent_grid.talent_points > 0:
        first_talent = available_talents[0]
        print(f"\n🎯 Attempting to select talent: {first_talent.name}")
        
        try:
            player.talent_grid.select_talent(first_talent.talent_id, player)
            print(f"✅ Successfully selected: {first_talent.name}")
            print(f"🎯 Remaining talent points: {player.talent_grid.talent_points}")
        except Exception as e:
            print(f"❌ Error selecting talent: {e}")
    
    # Test save and load functionality
    print("\n💾 Testing save/load functionality...")
    try:
        # Save talent data
        talent_data = player.talent_grid.save_talent_data()
        print(f"✅ Saved talent data: {talent_data}")
        
        # Create a new talent grid and load the data
        new_talent_grid = TalentGrid()
        new_talent_grid.load_talent_data(talent_data)
        print(f"✅ Loaded talent data: {new_talent_grid.selected_talents}")
        print(f"✅ Loaded talent points: {new_talent_grid.talent_points}")
        
    except Exception as e:
        print(f"❌ Error in save/load test: {e}")
    
    print("\n🎯 Talent Grid Test Completed!")
    print("=" * 50)

if __name__ == '__main__':
    test_talent_grid() 