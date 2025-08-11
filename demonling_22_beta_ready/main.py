#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Main Entry Point
=====================================

This is the main file that starts the Demonling RPG game.
It initializes the Kivy application and sets up the basic game structure.

Author: Beginner Developer
Date: 2025
"""

# Import the main Kivy App class - this is the base class for all Kivy applications
from kivy.app import App

# Import the main window class that will contain our game
from kivy.uix.widget import Widget

# Import the BoxLayout for organizing UI elements in a vertical or horizontal layout
from kivy.uix.boxlayout import BoxLayout

# Import the GridLayout for creating grid-based layouts
from kivy.uix.gridlayout import GridLayout

# Import the ScrollView for scrollable content
from kivy.uix.scrollview import ScrollView

# Import the Label widget for displaying text
from kivy.uix.label import Label

# Import the Button widget for interactive elements
from kivy.uix.button import Button

# Import the Image widget for displaying character sprites and other images
from kivy.uix.image import Image

# Import the ScreenManager for handling different game screens (menu, game, etc.)
from kivy.uix.screenmanager import ScreenManager, Screen

# Import the Window class to control window properties
from kivy.core.window import Window

# Import os for file path operations
import os

# Import json for saving and loading game data
import json

# Import time for timing operations
import time

# Import kivy.metrics for dp
from kivy.metrics import dp

# Import kivy.clock for Clock
from kivy.clock import Clock

# Import kivy.properties for ObjectProperty
from kivy.properties import ObjectProperty

# Import kivy.graphics for drawing colored backgrounds
from kivy.graphics import Color, Rectangle

# Import datetime and timedelta for time calculations
from datetime import datetime, timedelta

# Import random for combat calculations
import random


# Import our game modules
from game.player import Player
from game.quest_system import QuestSystem
from game.enemy import Enemy
from game.conversation_system import ConversationManager


class MainMenuScreen(Screen):
    """
    Main Menu Screen Class
    =====================
    
    This class represents the main menu screen that players see when they first start the game.
    It contains buttons for starting a new game, loading a saved game, and accessing settings.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(MainMenuScreen, self).__init__(**kwargs)
        
        # Create a vertical layout to organize our menu items
        # BoxLayout arranges widgets in a box (either horizontally or vertically)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Create a title label for the game
        # The text will be displayed at the top of the screen
        title_label = Label(
            text='demonling',
            font_size='48sp',  # Set the font size to 48 scale-independent pixels
            size_hint_y=None,  # Don't let the label expand vertically
            height=100,        # Set a fixed height of 100 pixels
            color=(0.8, 0.2, 0.2, 1),  # Dark red color for demon theme
            bold=True
        )
        
        # Create a subtitle label
        subtitle_label = Label(
            text='Rise from Nothing - Beta Release',
            font_size='18sp',
            size_hint_y=None,
            height=50,
            color=(0.9, 0.6, 0.2, 1)  # Orange color
        )
        
        # Create a "New Game" button
        # This button will start a new game when pressed
        new_game_button = Button(
            text='New Game',
            size_hint_y=None,  # Don't let the button expand vertically
            height=60,         # Set a fixed height of 60 pixels
            background_color=(0.2, 0.8, 0.2, 1)  # Green background
        )
        # Connect the button press to the new_game method
        new_game_button.bind(on_press=self.new_game)
        
        # Create a "Load Game" button
        # This button will load a previously saved game
        load_game_button = Button(
            text='Load Game',
            size_hint_y=None,
            height=60,
            background_color=(0.2, 0.2, 0.8, 1)  # Blue background
        )
        # Connect the button press to the load_game method
        load_game_button.bind(on_press=self.load_game)
        
        # Create a "Settings" button
        # This button will open the settings menu
        settings_button = Button(
            text='Settings',
            size_hint_y=None,
            height=60,
            background_color=(0.8, 0.8, 0.2, 1)  # Yellow background
        )
        # Connect the button press to the settings method
        settings_button.bind(on_press=self.settings)
        
        # Create an "Exit" button
        # This button will close the game
        exit_button = Button(
            text='Exit',
            size_hint_y=None,
            height=60,
            background_color=(0.8, 0.2, 0.2, 1)  # Red background
        )
        # Connect the button press to the exit_game method
        exit_button.bind(on_press=self.exit_game)
        
        # Add all the widgets to our layout in the order we want them to appear
        layout.add_widget(title_label)
        layout.add_widget(subtitle_label)
        layout.add_widget(new_game_button)
        layout.add_widget(load_game_button)
        layout.add_widget(settings_button)
        layout.add_widget(exit_button)
        
        # Add the layout to this screen
        self.add_widget(layout)
    
    def new_game(self, instance):
        """
        New Game Method
        ===============
        
        This method is called when the "New Game" button is pressed.
        It will switch to the game screen, start a new game, and show
        the welcome conversation.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("🔥 Starting new demonling adventure...")  # Debug print to console
        # Get the game screen and tell it to start a new game
        game_screen = self.manager.get_screen('game_screen')
        game_screen.start_new_game()
        # Update the UI to reflect the new game state
        game_screen.update_status_display()
        game_screen.update_quest_display()
        # Switch to the game screen
        self.manager.current = 'game_screen'
        
        # Show the welcome conversation after a short delay
        # This ensures the game screen is fully loaded first
        Clock.schedule_once(lambda dt: game_screen.show_welcome_conversation(), 0.5)
    
    def load_game(self, instance):
        """
        Load Game Method
        ================
        
        This method is called when the "Load Game" button is pressed.
        It will attempt to load a previously saved game.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("📂 Loading saved demonling progress...")  # Debug print to console
        
        # Get the game screen and tell it to load the existing game
        game_screen = self.manager.get_screen('game_screen')
        
        try:
            if game_screen.load_existing_game():
                # Update the UI to reflect the loaded game state
                game_screen.update_status_display()
                game_screen.update_quest_display()
                # Switch to the game screen if load was successful
                self.manager.current = 'game_screen'
                print("✅ Game loaded successfully!")
            else:
                print("❌ No save file found, starting new game")
                # Start new game if load failed
                game_screen.start_new_game()
                # Update the UI to reflect the new game state
                game_screen.update_status_display()
                game_screen.update_quest_display()
                self.manager.current = 'game_screen'
                print("🆕 New game started!")
                
        except Exception as e:
            print(f"❌ Error loading game: {e}")
            # Start new game if there was an error
            game_screen.start_new_game()
            game_screen.update_status_display()
            game_screen.update_quest_display()
            self.manager.current = 'game_screen'
            print("🆕 New game started due to load error!")
    
    def settings(self, instance):
        """
        Settings Method
        ===============
        
        This method is called when the "Settings" button is pressed.
        It will open the settings menu.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("⚙️ Opening demonling settings...")  # Debug print to console
        # TODO: Switch to settings screen
        # For now, just show a message
        print("Settings screen coming soon!")
    
    def exit_game(self, instance):
        """
        Exit Game Method
        ================
        
        This method is called when the "Exit" button is pressed.
        It will close the game application.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("Exiting game...")  # Debug print to console
        # Stop the Kivy application
        App.get_running_app().stop()


class GameScreen(Screen):
    """
    Game Screen Class
    ================
    
    This class represents the main game screen where the actual gameplay happens.
    It will contain the game world, character, and all interactive elements.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(GameScreen, self).__init__(**kwargs)
        
        # Initialize game components
        self.player = Player()
        self.quest_system = QuestSystem()
        self.conversation_manager = ConversationManager()
        
        # Set up level-up callback for conversations
        self.player.set_level_up_callback(self.handle_level_up)
        
        # Create the main layout
        layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        # Title - "Demonling" in red
        title = Label(
            text='demonling',
            size_hint_y=None,
            height=dp(40),
            font_size='24sp',
            bold=True,
            color=(1, 0, 0, 1)  # Red color
        )
        layout.add_widget(title)
        
        # Simplified status display - two columns to prevent text cutoff
        status_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), spacing=dp(10))
        
        # Left column - Player name and level
        left_column = BoxLayout(orientation='vertical', size_hint_x=0.5, spacing=dp(5))
        self.player_name_label = Label(text='Player Name', size_hint_y=None, height=dp(25), font_size='16sp')
        self.level_label = Label(text='Level: 0', size_hint_y=None, height=dp(25))
        left_column.add_widget(self.player_name_label)
        left_column.add_widget(self.level_label)
        
        # Right column - Energy and soul shards
        right_column = BoxLayout(orientation='vertical', size_hint_x=0.5, spacing=dp(5))
        self.energy_label = Label(text='Energy: 10/10', size_hint_y=None, height=dp(25))
        self.soul_shards_label = Label(text='Soul Shards: 0', size_hint_y=None, height=dp(25))
        right_column.add_widget(self.energy_label)
        right_column.add_widget(self.soul_shards_label)
        
        status_layout.add_widget(left_column)
        status_layout.add_widget(right_column)
        
        layout.add_widget(status_layout)
        
        # Buttons
        button_layout = BoxLayout(orientation='vertical', spacing=dp(5))
        
        # Quest button - now opens quest screen
        self.quest_button = Button(
            text='[QUEST] Quest Board',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.8, 0.4, 0.2, 1]
        )
        self.quest_button.bind(on_release=self.open_quest_screen)
        button_layout.add_widget(self.quest_button)
        

        
        # Character Page button
        self.character_button = Button(
            text='[CHARACTER] Character Page',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.2, 0.8, 0.4, 1]
        )
        self.character_button.bind(on_release=self.open_character_page)
        button_layout.add_widget(self.character_button)
        
        # Inventory button
        self.inventory_button = Button(
            text='[INVENTORY] Item Bag',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.8, 0.2, 0.8, 1]
        )
        self.inventory_button.bind(on_release=self.open_inventory)
        button_layout.add_widget(self.inventory_button)
        
        # Shop button
        self.shop_button = Button(
            text='[SHOP] Item Shop',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.2, 0.8, 0.2, 1]
        )
        self.shop_button.bind(on_release=self.open_shop)
        button_layout.add_widget(self.shop_button)
        
        # Minion button
        self.minion_button = Button(
            text='[MINIONS] Minion Management',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.8, 0.6, 0.2, 1]
        )
        self.minion_button.bind(on_release=self.open_minion_screen)
        button_layout.add_widget(self.minion_button)
        

        
        # Manual Save button
        self.save_button = Button(
            text='[SAVE] Manual Save',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.8, 0.8, 0.2, 1]
        )
        self.save_button.bind(on_release=self.manual_save)
        button_layout.add_widget(self.save_button)
        
        # Restore Energy button (for testing)
        self.restore_energy_button = Button(
            text='[ENERGY] Restore Energy',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.2, 0.8, 0.8, 1]
        )
        self.restore_energy_button.bind(on_release=self.restore_energy)
        button_layout.add_widget(self.restore_energy_button)
        
        # Help button
        self.help_button = Button(
            text='[HELP] Tutorial & Guide',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.6, 0.4, 0.8, 1]
        )
        self.help_button.bind(on_release=self.open_help_screen)
        button_layout.add_widget(self.help_button)
        
        layout.add_widget(button_layout)
        
        # Add the layout to the screen
        self.add_widget(layout)
        
        # Start with a new game by default (after UI is created)
        self.start_new_game()
        
        # Start the energy refresh timer
        Clock.schedule_interval(self.refresh_energy, 1.0)
        

    
    def update_status_display(self):
        """Update all status labels with current player data"""
        # Player name
        self.player_name_label.text = self.player.name
        
        # Level
        self.level_label.text = f'Level: {self.player.level}'
        
        # Energy
        energy_info = self.player.get_energy_info()
        self.energy_label.text = f'Energy: {energy_info["current"]}/{energy_info["max"]}'
        
        # Soul Shards
        self.soul_shards_label.text = f'Soul Shards: {self.player.soul_shards}'
    
    def refresh_energy(self, dt):
        """Refresh energy display every second"""
        energy_info = self.player.get_energy_info()
        self.energy_label.text = f'Energy: {energy_info["current"]}/{energy_info["max"]}'
    
    def update_quest_display(self):
        """Update quest button display - now just shows quest board status"""
        available_quests = self.quest_system.get_available_quests(self.player)
        
        if available_quests:
            quest_count = len(available_quests)
            self.quest_button.text = f'[QUEST] Quest Board ({quest_count} Available)'
        else:
            self.quest_button.text = '[QUEST] Quest Board (No Quests)'
    
    def open_quest_screen(self, instance):
        """Open the quest screen to view and select quests"""
        print("Opening quest screen...")
        quest_screen = self.manager.get_screen('quest_screen')
        quest_screen.set_game_screen(self)
        self.manager.current = 'quest_screen'
    
    def open_evolution_grid(self, instance):
        """Open the evolution grid screen"""
        print("Opening evolution grid...")
        evolution_grid_screen = self.manager.get_screen('evolution_grid_screen')
        evolution_grid_screen.set_player(self.player, self)
        self.manager.current = 'evolution_grid_screen'
    
    def open_character_page(self, instance):
        """Open the character page screen"""
        print("Opening character page...")
        character_page_screen = self.manager.get_screen('character_page_screen')
        character_page_screen.set_player(self.player)
        self.manager.current = 'character_page_screen'
    
    def open_inventory(self, instance):
        """Open the inventory screen"""
        print("Opening inventory...")
        inventory_screen = self.manager.get_screen('inventory_screen')
        inventory_screen.set_player(self.player)
        self.manager.current = 'inventory_screen'
    
    def open_shop(self, instance):
        """Open the shop screen"""
        print("Opening shop...")
        shop_screen = self.manager.get_screen('shop_screen')
        shop_screen.set_player(self.player)
        self.manager.current = 'shop_screen'
    
    def open_minion_screen(self, instance):
        """Open the minion management screen"""
        print("Opening minion management...")
        
        # Check if player has any minions
        all_minions = self.player.get_all_minions()
        if not all_minions:
            # Player has no minions, show the no minions conversation
            self.show_no_minions_conversation()
        else:
            # Player has minions, open the minion management screen
            minion_screen = self.manager.get_screen('minion_screen')
            minion_screen.set_player(self.player)
            self.manager.current = 'minion_screen'
    

    
    def manual_save(self, instance):
        """Manually save the game with user feedback"""
        try:
            # Create the data directory if it doesn't exist
            os.makedirs("data", exist_ok=True)
            
            # Prepare save data with both player and quest system data
            save_data = {
                "player": self.player.save_game(),
                "quest_system": self.quest_system.save_game()
            }
            
            # Save to file
            filepath = os.path.join("data", "save_data.json")
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, indent=4, ensure_ascii=False)
            
            # Update button text to show success
            self.save_button.text = '[SAVE] ✓ Saved!'
            self.save_button.background_color = [0.2, 0.8, 0.2, 1]  # Green for success
            
            print(f"💾 Game saved successfully to {filepath}!")
            
            # Reset button after 2 seconds
            Clock.schedule_once(self.reset_save_button, 2.0)
            
        except Exception as e:
            # Update button text to show error
            self.save_button.text = '[SAVE] ✗ Error!'
            self.save_button.background_color = [0.8, 0.2, 0.2, 1]  # Red for error
            
            print(f"❌ Error saving game: {e}")
            
            # Reset button after 3 seconds
            Clock.schedule_once(self.reset_save_button, 3.0)
    
    def reset_save_button(self, dt):
        """Reset the save button to normal state"""
        self.save_button.text = '[SAVE] Manual Save'
        self.save_button.background_color = [0.8, 0.8, 0.2, 1]  # Back to yellow
    
    def restore_energy(self, instance):
        """Restore energy to full (for testing)"""
        self.player.current_energy = self.player.max_energy
        self.update_status_display()
        print(f"Energy restored to {self.player.max_energy}!")
    
    def open_help_screen(self, instance):
        """Open the help screen with tutorial information"""
        self.manager.current = 'help_screen'
    
    def start_new_game(self):
        """
        Start New Game Method
        ====================
        
        This method initializes the game with a fresh start.
        It resets the player and quest system to their default states.
        """
        print("🔥 Starting fresh demonling adventure...")
        
        # Reset player to starting state
        self.player = Player()
        
        # Set up level-up callback for the new player
        self.player.set_level_up_callback(self.handle_level_up)
        
        # Reset quest system to starting state
        self.quest_system = QuestSystem()
        self.quest_system.tutorial_completed = False
        self.quest_system.tutorial_step = 0
        self.quest_system.current_quest_chain = 'tutorial_chain'
        
        print("✅ New game started successfully!")
    
    def show_welcome_conversation(self):
        """
        Show Welcome Conversation Method
        ===============================
        
        This method displays the welcome conversation when starting a new game.
        It shows the "welcome_to_underworld" conversation to introduce the player
        to the game world and mechanics.
        """
        print("🎭 Showing welcome conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ Welcome conversation was skipped")
            else:
                print("✅ Welcome conversation completed")
            
            # The conversation is done, player can now interact with the game
            print("🎮 Player can now interact with the game!")
        
        # Show the welcome conversation
        self.conversation_manager.show_conversation('welcome_to_underworld', on_conversation_complete)
    
    def load_existing_game(self):
        """
        Load Existing Game Method
        =========================
        
        This method attempts to load a previously saved game.
        
        Returns:
        - bool: True if load was successful, False otherwise
        """
        print("📂 Attempting to load existing game...")
        
        # Check if save file exists
        if not os.path.exists('data/save_data.json'):
            print("❌ No save file found")
            return False
        
        try:
            with open('data/save_data.json', 'r') as file:
                save_data = json.load(file)
            
            # Check if this is the new format (with player and quest_system sections)
            if 'player' in save_data and 'quest_system' in save_data:
                # New format
                self.player.load_game(save_data['player'])
                self.quest_system.load_game(save_data['quest_system'])
                print(f"✅ Loaded game from {os.path.abspath('data/save_data.json')} (new format)")
            else:
                # Old format - convert to new format
                print("📝 Converting old save format to new format...")
                self.player.load_game(save_data)  # Load player data directly
                # Initialize quest system with default values
                self.quest_system.tutorial_completed = True  # Assume tutorial is done if they have progress
                self.quest_system.tutorial_step = 3
                self.quest_system.current_quest_chain = save_data.get('current_quest_chain', 'goblin_gambit_chain')
                self.quest_system.completed_quests = save_data.get('completed_quests', [])
                self.quest_system.quest_progress = save_data.get('quest_progress', {})
                print(f"✅ Converted and loaded game from {os.path.abspath('data/save_data.json')} (old format)")
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to load game: {e}")
            return False
    
    def handle_level_up(self, level):
        """
        Handle Level Up Method
        ======================
        
        This method is called when the player levels up. It triggers appropriate
        conversations based on the new level.
        
        Parameters:
        - level: The new level the player has reached
        """
        print(f"🎭 Player reached level {level}, checking for conversations...")
        
        # Check for specific level conversations
        if level == 2:
            self.show_level_2_conversation()
    
    def show_level_2_conversation(self):
        """
        Show Level 2 Conversation Method
        ================================
        
        This method displays the level 2 celebration conversation that explains
        the evolution system to the player.
        """
        print("🎭 Showing level 2 celebration conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ Level 2 conversation was skipped")
            else:
                print("✅ Level 2 conversation completed")
            
            # The conversation is done, player can continue playing
            print("🎮 Player can continue playing!")
        
        # Show the level 2 celebration conversation
        self.conversation_manager.show_conversation('level_2_celebration', on_conversation_complete)
    
    def show_no_minions_conversation(self):
        """
        Show No Minions Conversation Method
        ===================================
        
        This method displays the no minions conversation when the player
        tries to access minion management but has no minions.
        """
        print("🎭 Showing no minions conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ No minions conversation was skipped")
            else:
                print("✅ No minions conversation completed")
            
            # After conversation, player returns to the game screen
            print("🎮 Player returns to game screen!")
        
        # Show the no minions conversation
        self.conversation_manager.show_conversation('no_minions', on_conversation_complete)


class CharacterPageScreen(Screen):
    def __init__(self, **kwargs):
        super(CharacterPageScreen, self).__init__(**kwargs)
        
        # Create the main layout
        layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        # Title
        title = Label(
            text='Character Page',
            size_hint_y=None,
            height=dp(40),
            font_size='20sp',
            bold=True
        )
        layout.add_widget(title)
        
        # Create scrollable content
        scroll_view = ScrollView(size_hint=(1, 1))
        content_layout = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None)
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Character Stats Section
        stats_section = self.create_stats_section()
        content_layout.add_widget(stats_section)
        
        # Evolution Grid Button
        evolution_button = Button(
            text='[EVOLUTION] Evolution Grid',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.4, 0.2, 0.8, 1]
        )
        evolution_button.bind(on_release=self.open_evolution_grid)
        content_layout.add_widget(evolution_button)
        
        # Abilities Section
        abilities_section = self.create_abilities_section()
        content_layout.add_widget(abilities_section)
        
        # Traits Section
        traits_section = self.create_traits_section()
        content_layout.add_widget(traits_section)
        

        
        # Back button
        back_button = Button(
            text='[BACK] Return to Game',
            size_hint_y=None,
            height=dp(50),
            background_color=[0.6, 0.6, 0.6, 1]
        )
        back_button.bind(on_release=self.go_back)
        content_layout.add_widget(back_button)
        
        scroll_view.add_widget(content_layout)
        layout.add_widget(scroll_view)
        
        self.add_widget(layout)
        
        # Store references for updates
        self.content_layout = content_layout
        self.player = None
    
    def create_stats_section(self):
        """Create the character stats section"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200))
        
        # Section title
        title = Label(
            text='Character Stats',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        # Stats grid (2 columns)
        stats_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(160))
        
        # Left column
        left_column = BoxLayout(orientation='vertical', size_hint_x=0.5)
        self.level_label = Label(text='Level: 0', size_hint_y=None, height=dp(25))
        self.health_label = Label(text='Health: 10/10', size_hint_y=None, height=dp(25))
        self.attack_label = Label(text='Attack: 5', size_hint_y=None, height=dp(25))
        self.defense_label = Label(text='Defense: 3', size_hint_y=None, height=dp(25))
        # self.agility_label = Label(text='Agility: 4', size_hint_y=None, height=dp(25))  # Agility removed
        self.magic_label = Label(text='Magic: 2', size_hint_y=None, height=dp(25))
        
        left_column.add_widget(self.level_label)
        left_column.add_widget(self.health_label)
        left_column.add_widget(self.attack_label)
        left_column.add_widget(self.defense_label)
        # left_column.add_widget(self.agility_label)  # Agility removed
        left_column.add_widget(self.magic_label)
        
        # Right column
        right_column = BoxLayout(orientation='vertical', size_hint_x=0.5)
        self.energy_label = Label(text='Energy: 10/10', size_hint_y=None, height=dp(25))
        self.mana_label = Label(text='Mana: 0/0', size_hint_y=None, height=dp(25))
        self.gold_label = Label(text='Gold: 0', size_hint_y=None, height=dp(25))
        self.soul_shards_label = Label(text='Soul Shards: 0', size_hint_y=None, height=dp(25))
        self.xp_label = Label(text='XP: 0/100', size_hint_y=None, height=dp(25))
        self.evolution_points_label = Label(text='Evolution Points: 0', size_hint_y=None, height=dp(25))
        
        right_column.add_widget(self.energy_label)
        right_column.add_widget(self.mana_label)
        right_column.add_widget(self.gold_label)
        right_column.add_widget(self.soul_shards_label)
        right_column.add_widget(self.xp_label)
        right_column.add_widget(self.evolution_points_label)
        
        stats_layout.add_widget(left_column)
        stats_layout.add_widget(right_column)
        section.add_widget(stats_layout)
        
        return section
    

    
    def create_abilities_section(self):
        """Create the abilities section"""
        section = BoxLayout(orientation='vertical', size_hint_y=None)
        section.bind(minimum_height=section.setter('height'))
        
        # Section title
        title = Label(
            text='Combat Abilities',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        # Abilities slots info
        slots_info = Label(
            text='Equipped Abilities: 0/3',
            size_hint_y=None,
            height=dp(25),
            font_size='12sp'
        )
        section.add_widget(slots_info)
        self.ability_slots_label = slots_info
        
        # Abilities list (dynamic height)
        abilities_layout = BoxLayout(orientation='vertical', spacing=dp(5), size_hint_y=None)
        abilities_layout.bind(minimum_height=abilities_layout.setter('height'))
        
        # Store reference for updates
        self.abilities_layout = abilities_layout
        section.add_widget(abilities_layout)
        
        return section
    
    def create_traits_section(self):
        """Create the traits section"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150))
        
        # Section title
        title = Label(
            text='Traits',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        # Traits display
        self.traits_display = Label(
            text='No traits unlocked yet',
            size_hint_y=None,
            height=dp(100),
            font_size='12sp',
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        section.add_widget(self.traits_display)
        
        return section
    
    def update_abilities_display(self):
        """
        Update Abilities Display Method
        ==============================
        
        This method updates the abilities section to show all available abilities
        with equip/unequip toggles for the player to select combat abilities.
        """
        
        if not self.player:
            return
        
        # Clear existing abilities layout
        self.abilities_layout.clear_widgets()
        
        # Get all available abilities (level-based, combat abilities, and evolution grid abilities)
        all_abilities = []
        
        # Add level-based abilities
        for level, ability_name in self.player.level_abilities.items():
            if level <= self.player.level:  # Only show abilities for current level or lower
                all_abilities.append(ability_name)
        
        # Add combat abilities (these are always available)
        all_abilities.extend(self.player.combat_abilities)
        
        # Add evolution grid abilities (abilities unlocked from the evolution grid)
        all_abilities.extend(self.player.abilities)
        
        # Add combat abilities from evolution grid (these are stored in combat_abilities)
        all_abilities.extend(self.player.combat_abilities)
        

        
        # Remove duplicates while preserving order
        seen_abilities = set()
        unique_abilities = []
        for ability in all_abilities:
            if ability not in seen_abilities:
                seen_abilities.add(ability)
                unique_abilities.append(ability)
        all_abilities = unique_abilities
        
        # Get currently equipped abilities
        equipped_abilities = self.player.get_equipped_abilities()
        
        # Update slots info
        self.ability_slots_label.text = f'Equipped Abilities: {len(equipped_abilities)}/{self.player.max_ability_slots}'
        
        # Create ability buttons
        for ability_name in all_abilities:
            # Create ability button
            ability_button = Button(
                text=ability_name,
                size_hint_y=None,
                height=dp(40),
                font_size='12sp'
            )
            
            # Store ability name for toggle function
            ability_button.ability_name = ability_name
            
            # Check if ability is equipped
            is_equipped = ability_name in equipped_abilities
            
            # Set button appearance based on equipped status
            if is_equipped:
                ability_button.background_color = (0.2, 0.8, 0.2, 1)  # Green for equipped
                ability_button.text = f"✓ {ability_name}"
            else:
                ability_button.background_color = (0.4, 0.4, 0.4, 1)  # Gray for unequipped
                ability_button.text = f"○ {ability_name}"
            
            # Bind to toggle function
            ability_button.bind(on_press=self.toggle_ability)
            
            # Add to layout
            self.abilities_layout.add_widget(ability_button)
    
    def toggle_ability(self, button):
        """
        Toggle Ability Method
        ====================
        
        This method handles equipping/unequipping abilities when toggle buttons are pressed.
        
        Parameters:
        - button: The button that was pressed (contains ability_name)
        """
        
        if not self.player:
            return
        
        ability_name = button.ability_name
        is_equipped = ability_name in self.player.get_equipped_abilities()
        
        if is_equipped:
            # Unequip the ability
            result = self.player.remove_equipped_ability(ability_name)
        else:
            # Equip the ability
            result = self.player.add_equipped_ability(ability_name)
        
        # Update the display to reflect changes
        self.update_abilities_display()
        
        # Show result message (optional - could be a toast or status message)
        print(result["message"])
    
    def set_player(self, player):
        """Set the player and update the display"""
        self.player = player
        self.update_display()
    
    def update_display(self):
        """Update all displays with current player data"""
        if not self.player:
            return
        
        # Update stats
        self.level_label.text = f'Level: {self.player.level}'
        self.health_label.text = f'Health: {self.player.current_health}/{self.player.max_health}'
        self.attack_label.text = f'Attack: {self.player.attack}'
        self.defense_label.text = f'Defense: {self.player.defense}'
        # self.agility_label.text = f'Agility: {self.player.agility}'  # Agility removed
        self.magic_label.text = f'Magic: {self.player.magic}'
        
        energy_info = self.player.get_energy_info()
        self.energy_label.text = f'Energy: {energy_info["current"]}/{energy_info["max"]} ({energy_info["percentage"]:.1f}%)'
        mana_info = self.player.get_mana_info()
        self.mana_label.text = f'Mana: {mana_info["current"]}/{mana_info["max"]}'
        self.gold_label.text = f'Gold: {self.player.gold}'
        self.soul_shards_label.text = f'Soul Shards: {self.player.soul_shards}'
        self.xp_label.text = f'XP: {self.player.xp}/{self.player.xp_to_next_level()}'
        self.evolution_points_label.text = f'Evolution Points: {self.player.evolution_grid.evolution_points}'
        

        
        # Update abilities section
        self.update_abilities_display()
        
        # Update traits
        if self.player.traits:
            traits_text = "Unlocked Traits:\n"
            for trait in self.player.traits:
                traits_text += f"• {trait}\n"
        else:
            traits_text = "No traits unlocked yet"
        self.traits_display.text = traits_text
    

    
    def go_back(self, instance):
        """Return to the main game screen"""
        self.manager.current = 'game_screen'
    
    def open_evolution_grid(self, instance):
        """Open the evolution grid screen"""
        print("Opening evolution grid...")
        evolution_grid_screen = self.manager.get_screen('evolution_grid_screen')
        evolution_grid_screen.set_player(self.player, self)
        self.manager.current = 'evolution_grid_screen'
    
    def update_status_display(self):
        """Update the status display - called by evolution grid"""
        if self.player:
            self.update_display()


class CombatScreen(Screen):
    """
    Enhanced Combat Screen Class
    ===========================
    
    This class represents the enhanced combat screen with improved UI layout.
    It displays multiple enemies, player with minions, and advanced combat options.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(CombatScreen, self).__init__(**kwargs)
        
        # Game data references
        self.player = None
        self.quest = None
        self.enemies = []
        self.minions = []
        self.combat_log = []
        
        # UI element references for updating
        self.enemy_widgets = []
        self.minion_widgets = []
        self.player_widget = None
        self.log_text_widget = None
        self.action_buttons = []
        
        # Quest combat variables
        self.quest_id = None
        self.is_quest_combat = False
        
        # Turn order system for multi-enemy combat
        self.turn_order = []  # List of combatants in turn order
        self.current_turn_index = 0  # Current position in turn order
        self.round_number = 1  # Current round number
        
        # Minion participation tracking for current combat
        self.minions_participated_in_combat = set()
        
        # Targeting system
        self.targeting_mode = False
        self.pending_action = None
        self.pending_action_type = None
        self.pending_ability_button = None
        
        # Main layout with ScrollView to handle overflow
        main_layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(5))
        
        # Create a ScrollView to contain the main content
        scroll_view = ScrollView(size_hint=(1, 1))
        content_layout = BoxLayout(orientation='vertical', spacing=dp(5), size_hint_y=None)
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Top section - Enemy Units (up to 3)
        enemy_section = self.create_enemy_section()
        content_layout.add_widget(enemy_section)
        
        # Middle section - Player and Minions
        player_section = self.create_player_section()
        content_layout.add_widget(player_section)
        
        # Bottom section - Actions and Combat Log
        action_section = self.create_action_section()
        content_layout.add_widget(action_section)
        
        # Add content to scroll view
        scroll_view.add_widget(content_layout)
        main_layout.add_widget(scroll_view)
        
        # Bottom buttons (outside scroll view so they stay visible)
        button_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50), spacing=dp(10))
        
        # New battle button
        new_battle_button = Button(
            text='New Battle',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.2, 0.8, 0.2, 1)
        )
        new_battle_button.bind(on_press=self.new_battle)
        button_layout.add_widget(new_battle_button)
        
        # End combat button
        end_combat_button = Button(
            text='End Combat',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.8, 0.2, 0.2, 1)
        )
        end_combat_button.bind(on_press=self.end_combat)
        button_layout.add_widget(end_combat_button)
        
        main_layout.add_widget(button_layout)
        
        self.add_widget(main_layout)
        
        # Clear all enemy widgets initially to prevent artifacts
        # This will be called after enemy_widgets are populated in create_enemy_section
        Clock.schedule_once(lambda dt: self.clear_all_enemy_widgets(), 0.1)
    
    def create_enemy_section(self):
        """Create the enemy units section"""
        # Create a black backdrop container to prevent artifacts
        enemy_container = ColoredBoxLayout(
            orientation='horizontal', 
            size_hint_y=None, 
            height=dp(120), 
            spacing=dp(10),
            background_color=(0, 0, 0, 1),  # Black backdrop
            padding=dp(5)
        )
        
        # Create 3 enemy unit placeholders (will be updated with real data later)
        for i in range(3):
            enemy_widget = self.create_enemy_unit(
                "Enemy", 10, 15, "HP: 10/15", "ATK: 3", "DEF: 2"
            )
            self.enemy_widgets.append(enemy_widget)
            enemy_container.add_widget(enemy_widget)
        
        return enemy_container
    
    def create_enemy_unit(self, name, current_hp, max_hp, hp_text, atk_text, def_text, enemy_type=None):
        """Create a single enemy unit widget with simplified layout"""
        unit = ColoredBoxLayout(
            orientation='vertical',
            size_hint_x=0.33,
            background_color=(0.3, 0.1, 0.1, 0.8),
            padding=dp(5),
            spacing=dp(3)
        )
        
        # Store enemy reference for targeting
        unit.enemy_reference = None
        
        # 1. Monster Name (top)
        name_label = Label(
            text=name,
            font_size='12sp',
            size_hint_y=None,
            height=dp(20),
            color=(1, 1, 1, 1),
            bold=True
        )
        unit.add_widget(name_label)
        
        # 2. Monster Image (middle)
        if enemy_type:
            try:
                # Load enemy assets configuration
                with open('data/enemy_assets.json', 'r') as f:
                    enemy_assets = json.load(f)
                
                # Get sprite path for this enemy type
                sprite_path = enemy_assets.get('enemy_sprites', {}).get(enemy_type)
                if sprite_path and os.path.exists(sprite_path):
                    sprite_image = Image(
                        source=sprite_path,
                        size_hint=(None, None),
                        size=(dp(60), dp(60)),
                        pos_hint={'center_x': 0.5}
                    )
                    unit.add_widget(sprite_image)
                else:
                    # Fallback to colored placeholder if sprite not found
                    placeholder = ColoredBoxLayout(
                        size_hint=(None, None),
                        size=(dp(60), dp(60)),
                        background_color=(0.8, 0.2, 0.2, 1),
                        pos_hint={'center_x': 0.5}
                    )
                    unit.add_widget(placeholder)
            except Exception as e:
                print(f"Error loading enemy sprite for {enemy_type}: {e}")
                # Fallback to colored placeholder
                placeholder = ColoredBoxLayout(
                    size_hint=(None, None),
                    size=(dp(60), dp(60)),
                    background_color=(0.8, 0.2, 0.2, 1),
                    pos_hint={'center_x': 0.5}
                )
                unit.add_widget(placeholder)
        else:
            # No enemy type provided, use colored placeholder
            placeholder = ColoredBoxLayout(
                size_hint=(None, None),
                size=(dp(60), dp(60)),
                background_color=(0.8, 0.2, 0.2, 1),
                pos_hint={'center_x': 0.5}
            )
            unit.add_widget(placeholder)
        
        # 3. Current/Max HP (bottom)
        hp_label = Label(
            text=f"HP: {current_hp}/{max_hp}",
            font_size='12sp',
            color=(1, 1, 1, 1),
            bold=True,
            size_hint_y=None,
            height=dp(20)
        )
        unit.add_widget(hp_label)
        
        return unit
    
    def on_enemy_touch(self, instance, touch):
        """
        On Enemy Touch Method
        =====================
        
        This method handles when a player touches an enemy during targeting mode.
        
        Parameters:
        - instance: The enemy widget that was touched
        - touch: The touch event
        """
        print(f"DEBUG: Enemy touch detected - targeting_mode: {self.targeting_mode}, enemy_reference: {instance.enemy_reference}, collide_point: {instance.collide_point(*touch.pos)}")
        
        # Only handle touches if we're in targeting mode and the touch is within the widget
        if not self.targeting_mode:
            print("DEBUG: Not in targeting mode")
            return False
        if not instance.enemy_reference:
            print("DEBUG: No enemy reference")
            return False
        if not instance.collide_point(*touch.pos):
            print("DEBUG: Touch not within widget bounds")
            return False
        
        print(f"DEBUG: Processing enemy touch for {instance.enemy_reference.name}")
        
        # Get the enemy object from the widget
        target_enemy = instance.enemy_reference
        
        # Check if the enemy is alive
        if not target_enemy.is_alive:
            self.add_combat_log_entry(f"❌ {target_enemy.name} is already defeated!")
            return True
        
        # Execute the pending action with the selected target
        if self.pending_action_type == "attack":
            print(f"DEBUG: Executing attack on {target_enemy.name}")
            self.execute_attack(target_enemy)
        elif self.pending_action_type == "ability":
            print(f"DEBUG: Executing ability attack on {target_enemy.name}")
            self.execute_ability_attack(target_enemy)
        
        # Exit targeting mode
        self.exit_targeting_mode()
        return True
    
    def on_enemy_click(self, instance):
        """
        On Enemy Click Method
        =====================
        
        This method handles when a player clicks on an enemy during targeting mode.
        
        Parameters:
        - instance: The enemy widget that was clicked
        """
        print(f"DEBUG: on_enemy_click called - targeting_mode: {self.targeting_mode}, has_reference: {hasattr(instance, 'enemy_reference')}")
        if not self.targeting_mode or not instance.enemy_reference:
            print(f"DEBUG: Click ignored - targeting_mode: {self.targeting_mode}, enemy_reference: {instance.enemy_reference}")
            return
        
        # Get the enemy object from the widget
        target_enemy = instance.enemy_reference
        
        # Check if the enemy is alive
        if not target_enemy.is_alive:
            self.add_combat_log_entry(f"❌ {target_enemy.name} is already defeated!")
            return
        
        # Execute the pending action with the selected target
        print(f"DEBUG: Executing {self.pending_action_type} on {target_enemy.name}")
        if self.pending_action_type == "attack":
            self.execute_attack(target_enemy)
        elif self.pending_action_type == "ability":
            self.execute_ability_attack(target_enemy)
        
        # Exit targeting mode
        self.exit_targeting_mode()
    
    def enter_targeting_mode(self, action_type, ability_button=None):
        """
        Enter Targeting Mode Method
        ===========================
        
        This method enters targeting mode for selecting an enemy to attack.
        
        Parameters:
        - action_type: Type of action ("attack" or "ability")
        - ability_button: The ability button that was pressed (for abilities)
        """
        print(f"DEBUG: Entering targeting mode - action_type: {action_type}, alive_enemies: {len(self.enemies)}")
        
        # Count alive enemies
        alive_enemies = [enemy for enemy in self.enemies if enemy.is_alive]
        
        if len(alive_enemies) == 0:
            self.add_combat_log_entry("❌ No enemies to target!")
            return
        
        # Always enter targeting mode for special abilities, regardless of enemy count
        if action_type == "ability":
            self.targeting_mode = True
            self.pending_action_type = action_type
            self.pending_ability_button = ability_button
            
            # Update enemy widgets to show they're clickable
            self.update_enemy_targeting_display()
            
            # Show cancel targeting button
            if hasattr(self, 'cancel_targeting_button'):
                self.cancel_targeting_button.opacity = 1
            
            # Add targeting instruction to combat log
            self.add_combat_log_entry("🎯 Select a target for your ability!")
            return
        
        # For basic attacks, auto-target if only one enemy
        if len(alive_enemies) == 1:
            # Auto-target the single enemy
            target_enemy = alive_enemies[0]
            if action_type == "attack":
                self.execute_attack(target_enemy)
            return
        
        # Multiple enemies - enter targeting mode for basic attacks
        self.targeting_mode = True
        self.pending_action_type = action_type
        self.pending_ability_button = ability_button
        
        # Update enemy widgets to show they're clickable
        self.update_enemy_targeting_display()
        
        # Show cancel targeting button
        if hasattr(self, 'cancel_targeting_button'):
            self.cancel_targeting_button.opacity = 1
        
        # Add targeting instruction to combat log
        self.add_combat_log_entry("🎯 Select a target to attack!")
    
    def exit_targeting_mode(self):
        """
        Exit Targeting Mode Method
        ==========================
        
        This method exits targeting mode and restores normal UI.
        """
        self.targeting_mode = False
        self.pending_action_type = None
        self.pending_ability_button = None
        
        # Update enemy widgets to normal display
        self.update_enemy_targeting_display()
        
        # Hide cancel targeting button
        if hasattr(self, 'cancel_targeting_button'):
            self.cancel_targeting_button.opacity = 0
    
    def cancel_targeting(self, instance):
        """
        Cancel Targeting Method
        =======================
        
        This method cancels targeting mode and returns to normal combat.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        self.add_combat_log_entry("❌ Targeting cancelled.")
        self.exit_targeting_mode()
    
    def update_enemy_targeting_display(self):
        """
        Update Enemy Targeting Display Method
        =====================================
        
        This method updates the enemy widgets to show targeting mode or normal mode.
        """
        print(f"DEBUG: Updating enemy targeting display - targeting_mode: {self.targeting_mode}, enemy_widgets: {len(self.enemy_widgets)}, enemies: {len(self.enemies)}")
        
        for i, widget in enumerate(self.enemy_widgets):
            if i < len(self.enemies):
                enemy = self.enemies[i]
                print(f"DEBUG: Widget {i} - enemy: {enemy.name}, alive: {enemy.is_alive}, has_reference: {hasattr(widget, 'enemy_reference')}")
                if enemy.is_alive:
                    if self.targeting_mode:
                        # Highlight clickable enemies in targeting mode with bright red background
                        widget.background_color = (0.9, 0.2, 0.2, 0.9)
                        # Make the entire enemy widget clickable for targeting
                        # Add a visual indicator that this enemy is clickable
                        if not hasattr(widget, 'target_indicator'):
                            # Add a target indicator label
                            target_label = Label(
                                text="🎯 CLICK TO TARGET",
                                font_size='12sp',
                                color=(1, 1, 1, 1),
                                size_hint=(None, None),
                                size=(dp(120), dp(30)),
                                pos_hint={'top': 1, 'right': 1},
                                bold=True
                            )
                            widget.target_indicator = target_label
                            widget.add_widget(target_label)
                        
                        # Bind the entire widget to be clickable
                        if not hasattr(widget, 'target_bound'):
                            def create_widget_click_handler(enemy_widget):
                                def widget_click_handler(instance, touch):
                                    if enemy_widget.collide_point(*touch.pos):
                                        print(f"DEBUG: Enemy widget clicked for enemy: {enemy_widget.enemy_reference.name if enemy_widget.enemy_reference else 'None'}")
                                        self.on_enemy_click(enemy_widget)
                                        return True
                                    return False
                                return widget_click_handler
                            
                            widget.bind(on_touch_down=create_widget_click_handler(widget))
                            widget.target_bound = True
                    else:
                        # Normal enemy appearance
                        widget.background_color = (0.3, 0.1, 0.1, 0.8)
                        # Remove target indicator
                        if hasattr(widget, 'target_indicator'):
                            widget.remove_widget(widget.target_indicator)
                            delattr(widget, 'target_indicator')
                        # Remove target bound flag
                        if hasattr(widget, 'target_bound'):
                            delattr(widget, 'target_bound')
    
    def execute_attack(self, target_enemy):
        """
        Execute Attack Method
        =====================
        
        This method executes a basic attack on the specified target.
        
        Parameters:
        - target_enemy: The enemy to attack
        """
        if not self.player or not target_enemy.is_alive:
            return
        
        # Player attacks enemy
        attack_result = self.player.attack_enemy(target_enemy)
        self.add_combat_log_entry(attack_result["message"])
        
        # Update displays
        self.update_enemy_displays()
        self.update_player_display()
        
        # Check if enemy is defeated
        if not attack_result["enemy_alive"]:
            self.add_combat_log_entry("🎉 Enemy defeated!")
            self.enemies.remove(target_enemy)
            self.update_enemy_displays()
            
            # Check if all enemies are defeated
            if not self.enemies:
                self.handle_victory()
                return
        
        # Disable player actions and advance to next turn
        self.disable_player_actions()
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.0)
    
    def execute_ability_attack(self, target_enemy):
        """
        Execute Ability Attack Method
        =============================
        
        This method executes a special ability attack on the specified target.
        
        Parameters:
        - target_enemy: The enemy to attack with ability
        """
        if not self.player or not self.pending_ability_button or not target_enemy.is_alive:
            return
        
        # Use the equipped ability with the selected target
        # Pass the current round number for status condition timing
        result = self.player.use_equipped_ability(self.pending_ability_button.ability_id, target_enemy, self.round_number)
        
        if result["success"]:
            self.add_combat_log_entry(result["message"])
            
            # Apply actual ability effects to combat
            effect = result.get("effect", {})
            effect_type = effect.get("type", "placeholder")
            
            if effect_type == "damage" and self.enemies:
                # Damage is already applied in the ability, just check for defeat
                # Check if the target enemy is defeated
                if not target_enemy.is_alive:
                    self.add_combat_log_entry(f"💀 {target_enemy.name} was defeated!")
                    self.enemies.remove(target_enemy)
                    
                    # Update enemy displays immediately after removing enemy
                    self.update_enemy_displays()
                    
                    # Check for victory
                    if not self.enemies:
                        Clock.schedule_once(self.handle_victory, 1.0)
                        return
            
            elif effect_type == "damage_and_status":
                # Handle abilities that deal damage and apply status conditions
                # Check if the target enemy is defeated
                if not target_enemy.is_alive:
                    self.add_combat_log_entry(f"💀 {target_enemy.name} was defeated!")
                    self.enemies.remove(target_enemy)
                    
                    # Update enemy displays immediately after removing enemy
                    self.update_enemy_displays()
                    
                    # Check for victory
                    if not self.enemies:
                        Clock.schedule_once(self.handle_victory, 1.0)
                        return
            
            elif effect_type == "status_only":
                # Handle abilities that only apply status conditions (like Regeneration Aura)
                # Status effects are already applied in the ability, just update displays
                pass
            
            elif effect_type == "heal":
                # Heal effect is already applied in the player's use_equipped_ability method
                # Just update the display
                self.update_player_display()
            
            # Update displays
            self.update_enemy_displays()
            self.update_player_display()
            self.update_abilities_display()  # Update ability buttons to show cooldowns
            
        else:
            self.add_combat_log_entry(result["message"])
        
        # Exit targeting mode if we were in it
        if self.targeting_mode:
            self.exit_targeting_mode()
        
        # Disable player actions and advance to next turn
        self.disable_player_actions()
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.5)
    
    def create_player_section(self):
        """Create the player character section"""
        player_section = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(120))
        
        # Check if minions should be available
        minions_available = self.are_minions_available()
        
        # Left minion space - remove the label and use full space for minion
        left_minion = BoxLayout(orientation='vertical', size_hint_x=0.25)
        # Create placeholder minion widget that will be updated with actual minion data
        minion1_widget = self.create_minion_unit("Empty", 0, 1, "HP: 0/0", "ATK: 0", "DEF: 0", is_greyed_out=not minions_available)
        left_minion.add_widget(minion1_widget)
        self.minion1_widget = minion1_widget
        
        # Center player character - use the proper player widget
        player_widget = self.create_player_unit()
        self.player_widget = player_widget  # Store reference for updates
        
        # Right minion space - remove the label and use full space for minion
        right_minion = BoxLayout(orientation='vertical', size_hint_x=0.25)
        # Create placeholder minion widget that will be updated with actual minion data
        minion2_widget = self.create_minion_unit("Empty", 0, 1, "HP: 0/0", "ATK: 0", "DEF: 0", is_greyed_out=not minions_available)
        right_minion.add_widget(minion2_widget)
        self.minion2_widget = minion2_widget
        
        # Add sections to player section
        player_section.add_widget(left_minion)
        player_section.add_widget(player_widget)
        player_section.add_widget(right_minion)
        
        return player_section
    
    def create_minion_unit(self, name, current_hp, max_hp, hp_text, atk_text, def_text, level=None, is_greyed_out=False):
        """Create a single minion unit widget"""
        # Set background color based on whether minions are available
        if is_greyed_out:
            bg_color = (0.3, 0.3, 0.3, 0.8)  # Grey background
        else:
            bg_color = (0.1, 0.3, 0.1, 0.8)  # Normal green background
            
        unit = ColoredBoxLayout(
            orientation='vertical',
            size_hint_x=1.0,  # Use full width available
            background_color=bg_color,
            padding=dp(6),
            spacing=dp(3)
        )
        
        # Minion name with level - make it more prominent
        if level:
            name_with_level = f"{name} (Lv.{level})"
        else:
            name_with_level = name
            
        name_label = Label(
            text=name_with_level,
            font_size='14sp',  # Increased font size
            size_hint_y=None,
            height=dp(25),  # Increased height
            color=(1, 1, 1, 1),
            bold=True
        )
        unit.add_widget(name_label)
        
        # Health bar with better proportions
        health_bar_bg = ColoredBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(20),  # Increased height
            background_color=(0.2, 0.2, 0.2, 1)
        )
        
        # Health bar fill
        health_percentage = current_hp / max_hp if max_hp > 0 else 0
        health_bar_fill = ColoredBoxLayout(
            size_hint_x=health_percentage,
            background_color=(0.2, 0.8, 0.2, 1)
        )
        health_bar_bg.add_widget(health_bar_fill)
        
        # Health text - make it more prominent and use full space
        health_text = Label(
            text=hp_text,
            font_size='12sp',  # Increased font size
            size_hint_y=None,
            height=dp(20),  # Increased height
            color=(1, 1, 1, 1),
            bold=True
        )
        health_bar_bg.add_widget(health_text)
        
        unit.add_widget(health_bar_bg)
        
        # Compact stats layout - separate ATK and DEF clearly
        stats_layout = BoxLayout(
            orientation='vertical',  # Changed to vertical to prevent overlap
            size_hint_y=None, 
            height=dp(32),  # Increased height for vertical layout
            spacing=dp(2)
        )
        
        # ATK and DEF on separate lines for clarity
        atk_label = Label(
            text=atk_text, 
            font_size='10sp', 
            color=(1, 1, 1, 1), 
            bold=True,
            size_hint_y=None,
            height=dp(15)
        )
        def_label = Label(
            text=def_text, 
            font_size='10sp', 
            color=(1, 1, 1, 1), 
            bold=True,
            size_hint_y=None,
            height=dp(15)
        )
        
        stats_layout.add_widget(atk_label)
        stats_layout.add_widget(def_label)
        
        unit.add_widget(stats_layout)
        
        # Action button at the bottom
        ability_btn = Button(
            text="⚔️ Attack",
            font_size='10sp',
            size_hint_y=None,
            height=dp(20),
            background_color=(0.4, 0.2, 0.8, 1)
        )
        ability_btn.bind(on_press=lambda x: self.use_minion_ability(ability_btn))
        unit.add_widget(ability_btn)
        
        return unit
    
    def create_player_unit(self):
        """Create the player character widget"""
        unit = ColoredBoxLayout(
            orientation='vertical',
            size_hint_x=0.5,
            background_color=(0.2, 0.2, 0.4, 0.9),
            padding=dp(10),
            spacing=dp(5)
        )
        
        # Player name - start directly with name, no portrait box
        name_label = Label(
            text="Player",
            font_size='14sp',
            size_hint_y=None,
            height=dp(20),
            color=(1, 1, 1, 1)
        )
        unit.add_widget(name_label)
        
        # Health bar
        health_bar_bg = ColoredBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(20),
            background_color=(0.2, 0.2, 0.2, 1)
        )
        
        health_bar_fill = ColoredBoxLayout(
            size_hint_x=1.0,
            background_color=(0.2, 0.8, 0.2, 1)
        )
        health_bar_bg.add_widget(health_bar_fill)
        
        health_text = Label(
            text="HP: 40/50",
            font_size='12sp',
            size_hint_y=None,
            height=dp(20),
            color=(1, 1, 1, 1)
        )
        health_bar_bg.add_widget(health_text)
        
        unit.add_widget(health_bar_bg)
        
        # Mana bar
        mana_bar_bg = ColoredBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(20),
            background_color=(0.2, 0.2, 0.2, 1)
        )
        
        mana_bar_fill = ColoredBoxLayout(
            size_hint_x=1.0,
            background_color=(0.2, 0.2, 0.8, 1)
        )
        mana_bar_bg.add_widget(mana_bar_fill)
        
        mana_text = Label(
            text="MP: 20/20",
            font_size='12sp',
            size_hint_y=None,
            height=dp(20),
            color=(1, 1, 1, 1)
        )
        mana_bar_bg.add_widget(mana_text)
        
        unit.add_widget(mana_bar_bg)
        
        # Player stats
        stats_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(20), spacing=dp(5))
        
        atk_label = Label(text="ATK: 8", font_size='11sp', color=(1, 1, 1, 1))
        def_label = Label(text="DEF: 5", font_size='11sp', color=(1, 1, 1, 1))
        mag_label = Label(text="MAG: 4", font_size='11sp', color=(1, 1, 1, 1))
        
        stats_layout.add_widget(atk_label)
        stats_layout.add_widget(def_label)
        stats_layout.add_widget(mag_label)
        
        unit.add_widget(stats_layout)
        
        return unit
    
    def create_action_section(self):
        """Create the actions and combat log section"""
        action_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(400), spacing=dp(10))
        
        # Left side - Special abilities and items
        left_actions = BoxLayout(orientation='vertical', size_hint_x=0.4, spacing=dp(.02))
        
        # Special abilities section - will be hidden if no abilities available
        abilities_layout = BoxLayout(orientation='vertical', spacing=dp(5))
        self.abilities_layout = abilities_layout  # Store reference for conditional display
        
        for i in range(3):
            ability_btn = Button(
                text=f"Ability {i+1}",
                size_hint_y=None,
                height=dp(50),
                background_color=(0.6, 0.3, 0.8, 1)
            )
            ability_btn.bind(on_press=lambda x, btn=ability_btn: self.use_special_ability(btn))
            abilities_layout.add_widget(ability_btn)
            self.action_buttons.append(ability_btn)
        
        left_actions.add_widget(abilities_layout)
        
        # Items section - will be hidden if no items available
        items_layout = BoxLayout(orientation='vertical', spacing=dp(5))
        self.items_layout = items_layout  # Store reference for conditional display
        
        # Create item buttons (will be updated with actual combat items)
        self.item_buttons = []
        for i in range(3):
            item_btn = Button(
                text=f"Item {i+1}",
                size_hint_y=None,
                height=dp(50),
                background_color=(0.8, 0.6, 0.2, 1)
            )
            item_btn.bind(on_press=lambda x, btn=item_btn: self.use_combat_item(btn))
            items_layout.add_widget(item_btn)
            self.item_buttons.append(item_btn)
            self.action_buttons.append(item_btn)
        
        left_actions.add_widget(items_layout)
        
        action_layout.add_widget(left_actions)
        
        # Right side - Standard actions and combat log
        right_actions = BoxLayout(orientation='vertical', size_hint_x=0.6, spacing=dp(5))
        
        # Standard actions (Attack & Defend)
        standard_actions = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50), spacing=dp(10))
        
        attack_button = Button(
            text='Attack',
            size_hint_x=10.5,
            background_color=(0.8, 0.2, 0.2, 1)
        )
        attack_button.bind(on_press=self.player_attack)
        standard_actions.add_widget(attack_button)
        self.action_buttons.append(attack_button)
        
        defend_button = Button(
            text='Defend',
            size_hint_x=10.5,
            background_color=(0.2, 0.2, 0.8, 1)
        )
        defend_button.bind(on_press=self.player_defend)
        standard_actions.add_widget(defend_button)
        self.action_buttons.append(defend_button)
        
        # Cancel targeting button (hidden by default)
        cancel_targeting_button = Button(
            text='Cancel Targeting',
            size_hint_x=1.0,
            background_color=(0.6, 0.6, 0.6, 1),
            opacity=0  # Hidden by default
        )
        cancel_targeting_button.bind(on_press=self.cancel_targeting)
        self.cancel_targeting_button = cancel_targeting_button
        standard_actions.add_widget(cancel_targeting_button)
        
        right_actions.add_widget(standard_actions)
        
        # Combat log
        log_label = Label(
            text="Combat Log",
            font_size='14sp',
            size_hint_y=None,
            height=dp(25),
            color=(1, 1, 1, 1)
        )
        right_actions.add_widget(log_label)
        
        self.log_text_widget = Label(
            text="Combat Log:\nReady for battle!",
            font_size='12sp',
            size_hint_y=None,
            height=dp(300),
            color=(0.9, 0.9, 0.9, 1),
            text_size=(None, None),
            halign='left',
            valign='top',
            padding=(10, 10)
        )
        right_actions.add_widget(self.log_text_widget)
        
        action_layout.add_widget(right_actions)
        
        return action_layout
    

    
    def set_player(self, player):
        """
        Set Player Method
        =================
        
        This method sets the player instance from the game screen.
        This ensures that combat rewards are applied to the same player.
        
        Parameters:
        - player: The Player instance from the game screen
        """
        self.player = player
        # Update all displays with the new player (including minion availability check)
        print(f"🔧 Setting player: {self.player.name}, Level {self.player.level}, HP {self.player.current_health}/{self.player.max_health}")
        self.update_all_displays()
    
    def set_quest(self, quest):
        """
        Set Quest Method
        =================
        
        This method sets up the combat screen for a specific quest.
        
        Parameters:
        - quest: The quest data dictionary
        """
        self.quest_id = quest['id']
        self.is_quest_combat = True
        self.quest = quest
        
        # Get the game screen to access the quest system
        game_screen = self.manager.get_screen('game_screen')
        quest_system = game_screen.quest_system
        
        # Create enemies based on quest
        self.create_quest_enemies(quest_system)
        
        # Create placeholder minions
        self.create_placeholder_minions()
        
        # Initialize combat state
        self.combat_active = True
        self.combat_round = 1
        
        # Restore player's mana to full at start of combat
        if self.player:
            mana_info = self.player.get_mana_info()
            self.player.current_mana = mana_info["max"]
            
            # Clear any existing cooldowns from previous combat
            self.player.ability_cooldowns.clear()
        
        # Initialize combat log
        self.combat_log = [
            "[COMBAT STARTED]",
            f"Quest: {quest['name']}",
            f"Enemies detected: {len(self.enemies)}"
        ]
        
        # Update all displays
        print(f"⚔️ Quest combat initialized: {len(self.enemies)} enemies for quest {self.quest_id}")
        self.update_all_displays()
        
        # Set up turn order and start combat
        self.setup_turn_order()
        Clock.schedule_once(self.execute_turn, 1.0)

    def player_turn(self, dt=None):
        """Handle player's turn in combat"""
        if not self.player or not self.enemies:
            return
        
        # Regenerate mana at the start of player's turn
        self.player.regenerate_mana_per_turn()
        
        # Update displays to show new mana
        self.update_player_display()
        self.update_abilities_display()
        
        # Add mana regeneration message to combat log
        mana_info = self.player.get_mana_info()
        if mana_info["regen_per_turn"] > 0:
            self.add_combat_log_entry(f"🔮 Regenerated {mana_info['regen_per_turn']} mana")
        
        # Enable player actions
        self.enable_player_actions()
        
        # Add turn indicator to combat log
        self.add_combat_log_entry(f"🎯 Your turn! Round {self.round_number}")

    def enable_player_actions(self):
        """Enable player action buttons"""
        for button in self.action_buttons:
            button.disabled = False

    def disable_player_actions(self):
        """Disable player action buttons"""
        for button in self.action_buttons:
            button.disabled = True
        
        # Also hide cancel targeting button
        if hasattr(self, 'cancel_targeting_button'):
            self.cancel_targeting_button.opacity = 0

    def create_quest_enemies(self, quest_system):
        """Create enemies based on the quest"""
        self.enemies = []
        
        if self.quest and 'enemy' in self.quest and self.quest['enemy'] != 'none':
            # Create enemy from quest
            enemy_type = quest_system.get_quest_enemy(self.quest_id)
            enemy_count = quest_system.get_quest_enemy_count(self.quest_id)
            
            # Create the specified number of enemies
            for i in range(enemy_count):
                enemy = Enemy(enemy_type)
                self.enemies.append(enemy)
            
            # For higher level quests, add additional enemies (legacy support)
            if self.quest_id in ['quest_1_3', 'quest_2_1', 'quest_2_2']:
                # Add a second enemy for more challenging quests
                if enemy_type == 'bandit':
                    second_enemy = Enemy("rat")  # Add a rat as backup
                elif enemy_type == 'bat':
                    second_enemy = Enemy("goblin")  # Add a goblin as backup
                else:
                    second_enemy = Enemy("goblin")  # Default backup enemy
                self.enemies.append(second_enemy)
            
            # For Forest Friends quest, add both Baby Squirrel and Tiny Mushroom
            elif self.quest_id == 'quest_forest_3':
                # Add Tiny Mushroom as the second enemy
                second_enemy = Enemy("tiny_mushroom")
                self.enemies.append(second_enemy)
                
            # For the most challenging quests, add a third enemy
            if self.quest_id in ['quest_3_1', 'quest_3_2']:
                third_enemy = Enemy("skeleton")  # Add a skeleton as third enemy
                self.enemies.append(third_enemy)
                
        else:
            # Create default test enemies for non-combat quests
            enemy1 = Enemy("baby_rat")
            self.enemies = [enemy1]
    
    def create_placeholder_minions(self):
        """Create placeholder minion data"""
        # Use player's equipped minions
        if hasattr(self, 'player') and self.player:
            equipped_minions = self.player.get_equipped_minions()
            self.minions = []
            for minion in equipped_minions:
                minion_data = {
                    "id": minion["id"],
                    "name": minion["name"],
                    "current_hp": minion["current_hp"],
                    "max_hp": minion["max_hp"],
                    "attack": minion["attack"],
                    "defense": minion["defense"],
                    "is_alive": minion["is_alive"],
                    "combat_ability": minion.get("combat_ability", None),  # Include equipped ability
                    "level": minion.get("level", 1)  # Include level for display
                }
                self.minions.append(minion_data)
        else:
            self.minions = []
    
    def are_minions_available(self):
        """Check if minions should be available (after defeating Goblin King)"""
        if not hasattr(self, 'player') or not self.player:
            return False
        
        # Check if the player has completed the Goblin King quest
        if hasattr(self.player, 'quest_system') and self.player.quest_system:
            return 'quest_goblin_3' in self.player.quest_system.completed_quests
        elif hasattr(self, 'quest_system') and self.quest_system:
            return 'quest_goblin_3' in self.quest_system.completed_quests
        
        return False
    
    def setup_turn_order(self):
        """
        Setup Turn Order Method
        =======================
        
        This method sets up the turn order for the current combat round.
        Turn order: Player => Enemy 1 => Minion 1 => Enemy 2 => Minion 2 => Enemy 3
        """
        self.turn_order = []
        self.current_turn_index = 0
        
        # Add player first
        self.turn_order.append({"type": "player", "entity": self.player})
        
        # Add enemies and minions in alternating order
        enemy_index = 0
        minion_index = 0
        
        while enemy_index < len(self.enemies) or minion_index < len(self.minions):
            # Add enemy if available
            if enemy_index < len(self.enemies):
                self.turn_order.append({"type": "enemy", "entity": self.enemies[enemy_index], "index": enemy_index})
                enemy_index += 1
            
            # Add minion if available
            if minion_index < len(self.minions):
                self.turn_order.append({"type": "minion", "entity": self.minions[minion_index], "index": minion_index})
                minion_index += 1
        
        # Mark all equipped minions as participating in this combat
        if hasattr(self, 'player') and self.player and self.player.minions:
            for minion in self.player.minions:
                if minion.get("is_equipped", False):
                    self.minions_participated_in_combat.add(minion["id"])
                    print(f"👥 Minion {minion['name']} marked as participating in combat")
        
        print(f"🔄 Turn order set up: {len(self.turn_order)} combatants")
        for i, combatant in enumerate(self.turn_order):
            print(f"  {i+1}. {combatant['type']}: {combatant['entity'].name if hasattr(combatant['entity'], 'name') else 'Unknown'}")
    
    def get_current_combatant(self):
        """
        Get Current Combatant Method
        ============================
        
        This method returns the current combatant whose turn it is.
        
        Returns:
        - dict: Current combatant info or None if no combatants
        """
        if not self.turn_order or self.current_turn_index >= len(self.turn_order):
            return None
        return self.turn_order[self.current_turn_index]
    
    def advance_turn(self):
        """
        Advance Turn Method
        ===================
        
        This method advances to the next turn in the combat order.
        If we reach the end, it starts a new round.
        """
        self.current_turn_index += 1
        
        # Check if we've completed a round
        if self.current_turn_index >= len(self.turn_order):
            self.current_turn_index = 0  # Reset to start of turn order
            self.round_number += 1
            print(f"🔄 Starting round {self.round_number}")
            
            # Reduce ability cooldowns and effect durations at the start of each round
            if self.player:
                self.player.reduce_ability_cooldowns()
                self.player.reduce_effect_durations()
                self.update_abilities_display()
        
        # Get the new current combatant
        current_combatant = self.get_current_combatant()
        if current_combatant:
            print(f"⚔️ {current_combatant['type'].title()}'s turn: {current_combatant['entity'].name if hasattr(current_combatant['entity'], 'name') else 'Unknown'}")
    
    def execute_turn(self, dt=None):
        """
        Execute Turn Method
        ===================
        
        This method executes the current combatant's turn based on their type.
        
        Parameters:
        - dt: Time delta (optional, used by Clock.schedule_once)
        """
        current_combatant = self.get_current_combatant()
        if not current_combatant:
            return
        
        combatant_type = current_combatant['type']
        
        # Process status effects at the beginning of each turn
        if combatant_type == "player":
            # Process player status effects
            status_effects = self.player.process_status_effects(self.round_number)
            if status_effects["messages"]:
                for message in status_effects["messages"]:
                    self.add_combat_log_entry(message)
            
            # Check if player is stunned
            if self.player.is_stunned():
                self.add_combat_log_entry("💫 You are stunned and cannot act!")
                self.disable_player_actions()
                self.advance_turn()
                Clock.schedule_once(self.execute_turn, 1.0)
                return
            
            # Player's turn - enable actions
            self.enable_player_actions()
            self.add_combat_log_entry(f"🎯 Your turn! Round {self.round_number}")
            
        elif combatant_type == "enemy":
            # Process enemy status effects
            enemy = current_combatant['entity']
            status_effects = enemy.process_status_effects(self.round_number)
            if status_effects["messages"]:
                for message in status_effects["messages"]:
                    self.add_combat_log_entry(message)
            
            # Check if enemy is stunned
            if enemy.is_stunned():
                self.add_combat_log_entry(f"💫 {enemy.name} is stunned and cannot act!")
                self.advance_turn()
                Clock.schedule_once(self.execute_turn, 1.0)
                return
            
            # Enemy's turn - execute AI
            self.execute_enemy_turn(enemy)
            
        elif combatant_type == "minion":
            # Process minion status effects (if minions have status system)
            minion = current_combatant['entity']
            # TODO: Add status condition system to minions if needed
            
            # Minion's turn - execute AI
            self.execute_minion_turn(minion)
    
    def execute_enemy_turn(self, enemy):
        """
        Execute Enemy Turn Method
        =========================
        
        This method handles an individual enemy's turn.
        
        Parameters:
        - enemy: The enemy entity taking their turn
        """
        if not enemy.is_alive:
            # Skip dead enemies
            self.advance_turn()
            Clock.schedule_once(self.execute_turn, 0.5)
            return
        
        # Disable player actions during enemy turn
        self.disable_player_actions()
        
        # Enemy chooses action and executes it
        action = enemy.choose_action(self.player)
        
        if action == "attack":
            # Enemy chooses target (player or minions)
            target = self.choose_enemy_target(enemy)
            
            if target["type"] == "player":
                # Enemy attacks player
                attack_result = enemy.attack_player(self.player)
                damage = attack_result["damage"]
                
                # Update displays
                self.update_player_display()
                self.add_combat_log_entry(f"💥 {enemy.name} attacks you for {damage} damage!")
                
                # Check if player is defeated
                if not self.player.is_alive():
                    self.handle_defeat()
                    return
            else:
                # Enemy attacks minion
                minion = target["minion"]
                damage = enemy.attack - minion.get("defense", 0)
                damage = max(1, damage)  # Minimum 1 damage
                
                # Apply damage to minion
                minion["current_hp"] = max(0, minion["current_hp"] - damage)
                if minion["current_hp"] <= 0:
                    minion["is_alive"] = False
                    minion["current_hp"] = 0
                
                # Update displays
                self.update_minion_displays()
                self.add_combat_log_entry(f"💥 {enemy.name} attacks {minion['name']} for {damage} damage!")
                
                # Check if minion died
                if not minion["is_alive"]:
                    self.add_combat_log_entry(f"💀 {minion['name']} has fallen!")
        
        elif action == "defend":
            # Enemy defends
            enemy.defend()
            self.add_combat_log_entry(f"🛡️ {enemy.name} takes a defensive stance!")
        
        # Check if enemy was defeated during their turn (e.g., by Counter Shield)
        if not enemy.is_alive and enemy in self.enemies:
            self.add_combat_log_entry(f"💀 {enemy.name} was defeated!")
            self.enemies.remove(enemy)
            self.update_enemy_displays()
            
            # Check if all enemies are defeated
            if not self.enemies:
                Clock.schedule_once(self.handle_victory, 1.0)
                return
        
        # Update enemy display
        self.update_enemy_displays()
        
        # Advance to next turn after a delay
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.0)
    
    def choose_enemy_target(self, enemy):
        """
        Choose Enemy Target Method
        ==========================
        
        This method determines which target an enemy should attack.
        Enemies will prioritize minions if they exist, otherwise attack the player.
        
        Parameters:
        - enemy: The enemy making the targeting decision
        
        Returns:
        - dict: Target information with "type" and optional "minion" data
        """
        # Get alive minions
        alive_minions = []
        for minion in self.minions:
            if minion.get("is_alive", True):
                alive_minions.append(minion)
        
        # If there are alive minions, enemy has a chance to target them
        if alive_minions:
            # Use enemy's specific targeting chance
            targeting_chance = getattr(enemy, 'minion_targeting_chance', 0.3)  # Default 30%
            if random.random() < targeting_chance:
                # Choose a random alive minion
                target_minion = random.choice(alive_minions)
                return {
                    "type": "minion",
                    "minion": target_minion
                }
        
        # Default to targeting player
        return {
            "type": "player"
        }
    
    def choose_minion_target(self, minion):
        """
        Choose Minion Target Method
        ===========================
        
        This method determines which enemy a minion should target.
        Minions will prioritize weaker enemies or those with specific conditions.
        
        Parameters:
        - minion: The minion making the targeting decision
        
        Returns:
        - Enemy: The chosen target enemy, or None if no valid targets
        """
        alive_enemies = [enemy for enemy in self.enemies if enemy.is_alive]
        
        if not alive_enemies:
            return None
        
        # Simple targeting logic: prioritize weakest enemy
        target_enemy = min(alive_enemies, key=lambda e: e.current_health)
        
        return target_enemy
    
    def should_minion_use_ability(self, minion):
        """
        Should Minion Use Ability Method
        ================================
        
        This method determines if a minion should use their ability this turn.
        
        Parameters:
        - minion: The minion making the decision
        
        Returns:
        - bool: True if minion should use ability, False for basic attack
        """
        # Check if minion has a combat ability set
        combat_ability = minion.get("combat_ability")
        if not combat_ability:
            return False
        
        # Check if ability is on cooldown
        if hasattr(self, 'player') and self.player:
            if self.player.is_minion_ability_on_cooldown(minion["id"], combat_ability):
                return False
        
        # 40% chance to use ability when available
        return random.random() < 0.4
    
    def execute_minion_ability(self, minion, target_enemy):
        """
        Execute Minion Ability Method
        =============================
        
        This method executes a minion's ability against a target.
        
        Parameters:
        - minion: The minion using the ability
        - target_enemy: The target enemy
        """
        ability_name = minion.get("combat_ability")
        if not ability_name:
            return
        
        # Set cooldown for the ability based on minion type
        if hasattr(self, 'player') and self.player:
            # Get the minion's base stats to find the cooldown
            minion_type = minion.get("type", "goblin")
            base_stats = self.player._get_minion_base_stats(minion_type)
            ability_cooldowns = base_stats.get("ability_cooldowns", {})
            cooldown_rounds = ability_cooldowns.get(ability_name, 3)  # Default 3 rounds
            
            self.player.set_minion_ability_cooldown(minion["id"], ability_name, cooldown_rounds)
        
        # Execute the ability based on type
        if ability_name == "Dirty Trick":
            # Deal normal damage + 50% chance to inflict bleeding
            damage = minion.get('attack', 5) + random.randint(-1, 1)
            damage = max(1, damage)
            
            target_enemy.take_damage(damage)
            self.add_combat_log_entry(f"🎭 {minion['name']} uses Dirty Trick on {target_enemy.name} for {damage} damage!")
            
            # 50% chance for bleeding effect
            if random.random() < 0.5:
                self.add_combat_log_entry(f"🩸 {target_enemy.name} is bleeding!")
                # TODO: Implement bleeding effect
        
        elif ability_name == "Goblin Rush":
            # Deal 1.5x damage but take 1 damage
            damage = int((minion.get('attack', 5) + random.randint(-1, 1)) * 1.5)
            damage = max(1, damage)
            
            target_enemy.take_damage(damage)
            minion["current_hp"] = max(1, minion["current_hp"] - 1)
            
            self.add_combat_log_entry(f"💨 {minion['name']} uses Goblin Rush on {target_enemy.name} for {damage} damage!")
            self.add_combat_log_entry(f"💔 {minion['name']} takes 1 damage from the rush!")
        
        elif ability_name == "Goblin Swarm":
            # Multi-target ability: attack all enemies for reduced damage
            alive_enemies = [e for e in self.enemies if e.is_alive]
            if len(alive_enemies) > 1:
                damage_per_enemy = max(1, minion.get('attack', 5) // 2)  # Half damage to each
                
                for enemy in alive_enemies:
                    enemy.take_damage(damage_per_enemy)
                
                self.add_combat_log_entry(f"🐛 {minion['name']} uses Goblin Swarm! All enemies take {damage_per_enemy} damage!")
                
                # Check for defeated enemies
                defeated_enemies = [e for e in alive_enemies if not e.is_alive]
                for enemy in defeated_enemies:
                    self.add_combat_log_entry(f"💀 {enemy.name} has been defeated!")
                    self.enemies.remove(enemy)
                
                # Check for victory
                if not self.enemies:
                    self.handle_victory()
                    return
            else:
                # Single target: normal damage
                damage = minion.get('attack', 5) + random.randint(-1, 1)
                damage = max(1, damage)
                target_enemy.take_damage(damage)
                self.add_combat_log_entry(f"🐛 {minion['name']} uses Goblin Swarm on {target_enemy.name} for {damage} damage!")
        
        else:
            # Default ability: just deal extra damage
            damage = minion.get('attack', 5) + random.randint(1, 3)
            damage = max(1, damage)
            
            target_enemy.take_damage(damage)
            self.add_combat_log_entry(f"✨ {minion['name']} uses {ability_name} on {target_enemy.name} for {damage} damage!")
    
    def execute_minion_turn(self, minion):
        """
        Execute Minion Turn Method
        ==========================
        
        This method handles an individual minion's turn.
        
        Parameters:
        - minion: The minion entity taking their turn
        """
        if not minion.get('is_alive', True):
            # Skip dead minions
            self.advance_turn()
            Clock.schedule_once(self.execute_turn, 0.5)
            return
        
        # Disable player actions during minion turn
        self.disable_player_actions()
        
        # Record minion participation in combat (for lifetime stats)
        if hasattr(self, 'player') and self.player:
            self.player.minion_participate_in_combat(minion["id"])
        
        # Minion AI: Choose action and target
        if self.enemies:
            # Choose target (smart targeting)
            target_enemy = self.choose_minion_target(minion)
            
            if target_enemy and target_enemy.is_alive:
                # Decide whether to use ability or basic attack
                should_use_ability = self.should_minion_use_ability(minion)
                
                if should_use_ability:
                    # Use ability
                    self.execute_minion_ability(minion, target_enemy)
                else:
                    # Basic attack
                    damage = minion.get('attack', 5) + random.randint(-2, 2)
                    damage = max(1, damage)  # Minimum 1 damage
                    
                    damage_result = target_enemy.take_damage(damage)
                    self.add_combat_log_entry(f"⚔️ {minion['name']} attacks {target_enemy.name} for {damage} damage!")
                
                # Check if enemy is defeated
                if not target_enemy.is_alive:
                    self.add_combat_log_entry(f"💀 {target_enemy.name} has been defeated!")
                    
                    self.enemies.remove(target_enemy)
                    
                    # Check for victory
                    if not self.enemies:
                        self.handle_victory()
                        return
                
                # Update displays
                self.update_enemy_displays()
        
        # Sync minion health with player data
        if hasattr(self, 'player') and self.player:
            # Update the player's minion data to reflect current combat state
            for player_minion in self.player.minions:
                if player_minion["id"] == minion["id"]:
                    player_minion["current_hp"] = minion["current_hp"]
                    player_minion["is_alive"] = minion["is_alive"]
                    break
        
        # Advance to next turn after a delay
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.0)
    
    def update_abilities_display(self):
        """
        Update Abilities Display Method
        ==============================
        
        This method updates the special abilities buttons with the player's equipped abilities.
        Shows equipped abilities and darkens empty slots.
        """
        
        if not self.player:
            return
        
        # Get player's equipped abilities
        equipped_abilities = self.player.get_equipped_abilities()
        
        # Update ability buttons
        for i, button in enumerate(self.action_buttons[:3]):  # First 3 buttons are abilities
            if i < len(equipped_abilities):
                # Set button to show equipped ability
                ability_name = equipped_abilities[i]
                button.text = ability_name
                button.ability_id = ability_name  # Store ability_id for use_special_ability
                
                # Get ability status
                ability_status = self.player.get_ability_status(ability_name)
                
                if ability_status["can_use"]:
                    # Ability can be used
                    button.background_color = (0.6, 0.3, 0.8, 1)  # Purple color for available abilities
                    button.disabled = False
                    # Add mana cost to button text
                    mana_cost = ability_status["mana_cost"]
                    button.text = f"{ability_name}\n({mana_cost} MP)"
                else:
                    # Ability cannot be used (cooldown or no mana)
                    button.background_color = (0.4, 0.4, 0.4, 1)  # Gray color for unavailable abilities
                    button.disabled = True
                    
                    if ability_status["is_on_cooldown"]:
                        cooldown = ability_status["cooldown_remaining"]
                        button.text = f"{ability_name}\n(CD: {cooldown})"
                    else:
                        mana_cost = ability_status["mana_cost"]
                        button.text = f"{ability_name}\n({mana_cost} MP)"
            else:
                # Set button to show empty slot
                button.text = f"Ability {i+1}"
                button.ability_id = None
                button.background_color = (0.3, 0.3, 0.3, 1)  # Gray color (darkened) for empty slots
                button.disabled = True
    
    def update_combat_items_display(self):
        """
        Update Combat Items Display Method
        ==================================
        
        This method updates the combat items buttons with the player's selected combat items.
        Darkens buttons that have no items selected.
        """
        
        if not self.player:
            return
        
        # Get combat items
        combat_items = self.player.get_combat_items()
        
        # Update item buttons
        for i, button in enumerate(self.item_buttons):
            if i < len(combat_items):
                # Set button to show combat item
                item_id = combat_items[i]
                
                # Get item name from inventory
                item_name = item_id  # Default to item_id if not found
                for item in self.player.inventory.items:
                    if item.item_id == item_id:
                        item_name = item.name
                        break
                
                button.text = f"Use {item_name}"
                button.item_id = item_id  # Store item_id for use_combat_item
                button.background_color = (0.8, 0.6, 0.2, 1)  # Orange color
                button.disabled = False
            else:
                # Set button to show empty slot (darkened)
                button.text = f"Item {i+1}"
                button.item_id = None
                button.background_color = (0.3, 0.3, 0.3, 1)  # Gray color (darkened)
                button.disabled = True
    
    def update_ui_visibility(self):
        """
        Update UI Visibility Method
        ===========================
        
        This method conditionally shows or hides UI elements based on what's available.
        This reduces clutter and provides a cleaner appearance.
        """
        # Check if minions are available
        has_minions = len(self.minions) > 0
        
        # Hide/show minion widgets
        if hasattr(self, 'left_minion_widget'):
            self.left_minion_widget.opacity = 1 if has_minions else 0
            self.left_minion_widget.disabled = not has_minions
        
        if hasattr(self, 'right_minion_widget'):
            self.right_minion_widget.opacity = 1 if has_minions else 0
            self.right_minion_widget.disabled = not has_minions
        
        # Always show abilities and items sections, but update their button states
        # Abilities section - always visible
        if hasattr(self, 'abilities_layout'):
            self.abilities_layout.opacity = 1
            self.abilities_layout.disabled = False
        
        # Items section - always visible
        if hasattr(self, 'items_layout'):
            self.items_layout.opacity = 1
            self.items_layout.disabled = False
        
        # Update ability and item button states
        self.update_abilities_display()
        self.update_combat_items_display()
    
    def update_all_displays(self):
        """Update all UI elements with current game data"""
        print("🔄 Starting update_all_displays...")
        self.update_enemy_displays()
        self.update_player_display()
        self.update_minion_displays()
        self.update_abilities_display()
        self.update_combat_items_display()
        self.update_combat_log()
        self.update_ui_visibility()
        print("✅ Finished update_all_displays")
    
    def update_enemy_displays(self):
        """Update enemy unit displays with current data"""
        print(f"DEBUG: update_enemy_displays() called with {len(self.enemies)} enemies")
        
        # Clear all enemy widgets first to prevent artifacts
        for widget in self.enemy_widgets:
            self.clear_enemy_widget(widget)
        
        # If no enemies, ensure all widgets are hidden and return
        if len(self.enemies) == 0:
            print("DEBUG: No enemies remaining, hiding all enemy widgets")
            for widget in self.enemy_widgets:
                widget.opacity = 0.0
                widget.enemy_reference = None
            return
        
        # Show and update only active enemies
        for i, enemy in enumerate(self.enemies):
            if i < len(self.enemy_widgets):
                widget = self.enemy_widgets[i]
                widget.opacity = 1.0
                print(f"DEBUG: Updating widget {i} for enemy {enemy.enemy_type}")
                
                # Force recreate the widget structure to ensure correct layout
                self.recreate_enemy_widget(widget, enemy)
        
        # Hide any remaining widgets that don't have enemies
        for i in range(len(self.enemies), len(self.enemy_widgets)):
            if i < len(self.enemy_widgets):
                widget = self.enemy_widgets[i]
                widget.opacity = 0.0
                widget.enemy_reference = None
                print(f"DEBUG: Hiding widget {i} (no enemy)")
        
        # Update targeting display if in targeting mode
        if self.targeting_mode:
            # Use Clock to ensure targeting display is applied after widget updates
            Clock.schedule_once(lambda dt: self.update_enemy_targeting_display(), 0.1)
    
    def clear_enemy_widget(self, widget):
        """Clear an enemy widget to prevent artifacts from previous battles"""
        # Set opacity to 0 to hide the widget
        widget.opacity = 0.0
        
        # Clear enemy reference
        widget.enemy_reference = None
        
        # Clear all text labels and images in the widget
        for child in widget.children:
            if isinstance(child, Label):
                child.text = ""
            elif isinstance(child, Image):
                # Clear sprite image
                child.source = ""
            elif isinstance(child, ColoredBoxLayout):
                # Clear placeholder sprites
                child.background_color = (0.2, 0.2, 0.2, 1)  # Reset to dark grey
    
    def clear_all_enemy_widgets(self):
        """Clear all enemy widgets to prevent artifacts"""
        for widget in self.enemy_widgets:
            self.clear_enemy_widget(widget)
    
    def recreate_enemy_widget(self, widget, enemy):
        """Recreate enemy widget with correct structure: Name, Image, HP"""
        print(f"DEBUG: recreate_enemy_widget called for {enemy.enemy_type}")
        
        # Store enemy reference for targeting
        widget.enemy_reference = enemy
        
        # Store targeting indicator if it exists
        target_indicator = None
        if hasattr(widget, 'target_indicator'):
            target_indicator = widget.target_indicator
        
        # Clear all existing children
        widget.clear_widgets()
        
        # 1. Monster Name (top)
        name_label = Label(
            text=enemy.enemy_type.replace('_', ' ').title(),
            font_size='12sp',
            size_hint_y=None,
            height=dp(20),
            color=(1, 1, 1, 1),
            bold=True
        )
        widget.add_widget(name_label)
        
        # 2. Monster Image (middle)
        try:
            # Load enemy assets configuration
            with open('data/enemy_assets.json', 'r') as f:
                enemy_assets = json.load(f)
            
            # Get sprite path for this enemy type
            sprite_path = enemy_assets.get('enemy_sprites', {}).get(enemy.enemy_type)
            if sprite_path and os.path.exists(sprite_path):
                sprite_image = Image(
                    source=sprite_path,
                    size_hint=(None, None),
                    size=(dp(60), dp(60)),
                    pos_hint={'center_x': 0.5}
                )
                widget.add_widget(sprite_image)
            else:
                # Fallback to colored placeholder if sprite not found
                placeholder = ColoredBoxLayout(
                    size_hint=(None, None),
                    size=(dp(60), dp(60)),
                    background_color=(0.8, 0.2, 0.2, 1),
                    pos_hint={'center_x': 0.5}
                )
                widget.add_widget(placeholder)
        except Exception as e:
            print(f"Error loading enemy sprite for {enemy.enemy_type}: {e}")
            # Fallback to colored placeholder
            placeholder = ColoredBoxLayout(
                size_hint=(None, None),
                size=(dp(60), dp(60)),
                background_color=(0.8, 0.2, 0.2, 1),
                pos_hint={'center_x': 0.5}
            )
            widget.add_widget(placeholder)
        
        # 3. Current/Max HP (bottom)
        hp_label = Label(
            text=f"HP: {enemy.current_health}/{enemy.max_health}",
            font_size='12sp',
            color=(1, 1, 1, 1),
            bold=True,
            size_hint_y=None,
            height=dp(20)
        )
        widget.add_widget(hp_label)
        
        print(f"DEBUG: Recreated widget with {len(widget.children)} children")
        for i, child in enumerate(widget.children):
            print(f"DEBUG: Child {i}: {type(child).__name__} - {getattr(child, 'text', 'No text')}")
        
        # Restore targeting indicator if it existed
        if target_indicator:
            widget.target_indicator = target_indicator
            widget.add_widget(target_indicator)

    def update_enemy_widget(self, widget, enemy):
        """Update a single enemy widget with enemy data"""
        print(f"DEBUG: update_enemy_widget called for {enemy.enemy_type}, widget has {len(widget.children)} children")
        
        # Store enemy reference for targeting
        widget.enemy_reference = enemy
        
        # Update enemy sprite image
        self.update_enemy_sprite(widget, enemy.enemy_type)
        
        # Debug: Let's see what's actually in the widget
        for i, child in enumerate(widget.children):
            print(f"DEBUG: Child {i}: {type(child).__name__} - {getattr(child, 'text', 'No text')}")
        
        # The widget structure should be (from create_enemy_unit):
        # - Child 0: Label (name - top)
        # - Child 1: Image (sprite - middle) 
        # - Child 2: Label (HP - bottom)
        
        # Update the name label (first child)
        if len(widget.children) >= 1:
            name_label = widget.children[0]  # First child
            if isinstance(name_label, Label):
                name_label.text = enemy.enemy_type.replace('_', ' ').title()
                print(f"DEBUG: Updated name label to: {name_label.text}")
            else:
                print(f"DEBUG: Expected Label for name, got {type(name_label).__name__}")
        
        # Update the HP label (third child)
        if len(widget.children) >= 3:
            hp_label = widget.children[2]  # Third child
            if isinstance(hp_label, Label):
                hp_label.text = f"HP: {enemy.current_health}/{enemy.max_health}"
                print(f"DEBUG: Updated HP label to: {hp_label.text}")
            else:
                print(f"DEBUG: Expected Label for HP, got {type(hp_label).__name__}")
    
    def update_enemy_sprite(self, widget, enemy_type):
        """Update the enemy sprite image in the widget"""
        try:
            # Load enemy assets configuration
            with open('data/enemy_assets.json', 'r') as f:
                enemy_assets = json.load(f)
            
            # Get sprite path for this enemy type
            sprite_path = enemy_assets.get('enemy_sprites', {}).get(enemy_type)
            
            if sprite_path and os.path.exists(sprite_path):
                # Find existing sprite image or placeholder in the widget
                sprite_found = False
                for child in widget.children:
                    if isinstance(child, Image):
                        # Update existing sprite
                        child.source = sprite_path
                        sprite_found = True
                        break
                    elif isinstance(child, ColoredBoxLayout) and hasattr(child, 'background_color'):
                        # Replace placeholder with sprite
                        widget.remove_widget(child)
                        sprite_image = Image(
                            source=sprite_path,
                            size_hint=(None, None),
                            size=(dp(60), dp(60)),
                            pos_hint={'center_x': 0.5}
                        )
                        widget.add_widget(sprite_image)
                        sprite_found = True
                        break
                
                if not sprite_found:
                    # Add new sprite image
                    sprite_image = Image(
                        source=sprite_path,
                        size_hint=(None, None),
                        size=(dp(60), dp(60)),
                        pos_hint={'center_x': 0.5}
                    )
                    widget.add_widget(sprite_image)
                    
        except Exception as e:
            print(f"Error updating enemy sprite for {enemy_type}: {e}")
    
    def update_player_display(self):
        """Update the player character display"""
        if not self.player or not hasattr(self, 'player_widget'):
            return
        
        # Find and update the player widget components
        player_widget = self.player_widget
        
        # Update player name (first child)
        if len(player_widget.children) > 0:
            name_label = player_widget.children[-1]  # First child (last in children list)
            if isinstance(name_label, Label):
                name_label.text = self.player.name
        
        # Update health bar (second child)
        if len(player_widget.children) > 1:
            health_bar_bg = player_widget.children[-2]  # Second child
            if isinstance(health_bar_bg, ColoredBoxLayout) and len(health_bar_bg.children) >= 2:
                health_fill = health_bar_bg.children[-1]  # Health bar fill
                health_text = health_bar_bg.children[-2]  # Health text
                
                if isinstance(health_fill, ColoredBoxLayout) and isinstance(health_text, Label):
                    health_percentage = self.player.current_health / self.player.max_health if self.player.max_health > 0 else 0
                    health_fill.size_hint_x = health_percentage
                    health_text.text = f"HP: {self.player.current_health}/{self.player.max_health}"
                    
                    # Change health bar color based on health percentage
                    if health_percentage > 0.6:
                        health_fill.background_color = (0.2, 0.8, 0.2, 1)  # Green
                    elif health_percentage > 0.3:
                        health_fill.background_color = (0.8, 0.8, 0.2, 1)  # Yellow
                    else:
                        health_fill.background_color = (0.8, 0.2, 0.2, 1)  # Red
        
        # Update mana bar (third child)
        if len(player_widget.children) > 2:
            mana_bar_bg = player_widget.children[-3]  # Third child
            if isinstance(mana_bar_bg, ColoredBoxLayout) and len(mana_bar_bg.children) >= 2:
                mana_fill = mana_bar_bg.children[-1]  # Mana bar fill
                mana_text = mana_bar_bg.children[-2]  # Mana text
                
                if isinstance(mana_fill, ColoredBoxLayout) and isinstance(mana_text, Label):
                    mana_info = self.player.get_mana_info()
                    mana_percentage = mana_info["current"] / mana_info["max"] if mana_info["max"] > 0 else 0
                    mana_fill.size_hint_x = mana_percentage
                    mana_text.text = f"MP: {mana_info['current']}/{mana_info['max']}"
                    
                    # Ensure mana bar stays blue
                    mana_fill.background_color = (0.2, 0.2, 0.8, 1)  # Blue
        
        # Update stats (fourth child)
        if len(player_widget.children) > 3:
            stats_layout = player_widget.children[-4]  # Fourth child
            if isinstance(stats_layout, BoxLayout) and len(stats_layout.children) >= 3:
                # Stats are: ATK (last), DEF (second to last), MAG (third to last)
                atk_label = stats_layout.children[-1]
                def_label = stats_layout.children[-2]
                mag_label = stats_layout.children[-3]
                
                if isinstance(atk_label, Label) and isinstance(def_label, Label) and isinstance(mag_label, Label):
                    atk_label.text = f"ATK: {self.player.attack}"
                    def_label.text = f"DEF: {self.player.defense}"
                    mag_label.text = f"MAG: {self.player.magic}"

    def update_minion_displays(self):
        """Update minion displays with current data"""
        # Update minion1 widget if we have a minion
        if len(self.minions) > 0:
            minion = self.minions[0]
            self.update_minion_widget(self.minion1_widget, minion)
        else:
            # Reset minion1 widget to empty state
            self.update_minion_widget(self.minion1_widget, {
                "name": "Empty",
                "current_hp": 0,
                "max_hp": 1,
                "attack": 0,
                "defense": 0,
                "is_alive": False
            })
        
        # Update minion2 widget if we have a second minion
        if len(self.minions) > 1:
            minion = self.minions[1]
            self.update_minion_widget(self.minion2_widget, minion)
        else:
            # Reset minion2 widget to empty state
            self.update_minion_widget(self.minion2_widget, {
                "name": "Empty",
                "current_hp": 0,
                "max_hp": 1,
                "attack": 0,
                "defense": 0,
                "is_alive": False
            })
    
    def update_minion_widget(self, widget, minion):
        """Update a single minion widget with minion data"""
        # Check if minions should be available
        minions_available = self.are_minions_available()
        
        # Update the widget background color based on availability
        if hasattr(widget, 'background_color'):
            if not minions_available:
                widget.background_color = (0.3, 0.3, 0.3, 0.8)  # Grey background
            else:
                widget.background_color = (0.1, 0.3, 0.1, 0.8)  # Normal green background
        
        # The widget structure from create_minion_unit is:
        # - First child: name label (Label)
        # - Second child: health bar background (ColoredBoxLayout)
        # - Third child: stats layout (BoxLayout) - now vertical
        # - Fourth child: ability button (Button)
        
        # Update the name label (first child)
        if len(widget.children) > 0:
            name_label = widget.children[-1]  # Last child is first added
            if isinstance(name_label, Label):
                # Add status icon and level to make it more informative
                if not minions_available:
                    # Show locked message when minions aren't available
                    name_label.text = "🔒 Minion Slot\n(Locked)"
                    name_label.color = (0.7, 0.7, 0.7, 1)  # Grey text
                else:
                    status_icon = "🟢" if minion['is_alive'] else "🔴"
                    level = minion.get('level', 1)
                    name_label.text = f"{status_icon} {minion['name']} (Lv.{level})"
                    name_label.color = (1, 1, 1, 1)  # White text
        
        # Update the health bar (second child)
        if len(widget.children) > 1:
            health_bar_bg = widget.children[-2]  # Second to last child
            if isinstance(health_bar_bg, ColoredBoxLayout) and len(health_bar_bg.children) >= 2:
                # Health bar fill is the first child of health_bar_bg
                health_fill = health_bar_bg.children[-1]  # Last child of health bar bg
                # Health text is the second child of health_bar_bg
                health_text = health_bar_bg.children[-2]  # Second to last child of health bar bg
                
                if isinstance(health_fill, ColoredBoxLayout) and isinstance(health_text, Label):
                    if not minions_available:
                        # Show locked state for health bar
                        health_fill.size_hint_x = 0
                        health_text.text = "Locked"
                        health_text.color = (0.7, 0.7, 0.7, 1)  # Grey text
                    else:
                        health_percentage = minion['current_hp'] / minion['max_hp'] if minion['max_hp'] > 0 else 0
                        health_fill.size_hint_x = health_percentage
                        # Show full health text with HP label
                        health_text.text = f"HP: {minion['current_hp']}/{minion['max_hp']}"
                        health_text.color = (1, 1, 1, 1)  # White text
                        
                        # Change health bar color based on health percentage
                        if health_percentage > 0.6:
                            health_fill.background_color = (0.2, 0.8, 0.2, 1)  # Green
                        elif health_percentage > 0.3:
                            health_fill.background_color = (0.8, 0.8, 0.2, 1)  # Yellow
                        else:
                            health_fill.background_color = (0.8, 0.2, 0.2, 1)  # Red
        
        # Update the stats layout (third child) - now vertical
        if len(widget.children) > 2:
            stats_layout = widget.children[-3]  # Third to last child
            if isinstance(stats_layout, BoxLayout) and len(stats_layout.children) >= 2:
                # Stats are now vertical: ATK (last), DEF (second to last)
                atk_label = stats_layout.children[-1]  # Last child
                def_label = stats_layout.children[-2]  # Second to last child
                
                if isinstance(atk_label, Label) and isinstance(def_label, Label):
                    if not minions_available:
                        # Show locked state for stats
                        atk_label.text = "ATK: --"
                        def_label.text = "DEF: --"
                        atk_label.color = (0.7, 0.7, 0.7, 1)  # Grey text
                        def_label.color = (0.7, 0.7, 0.7, 1)  # Grey text
                    else:
                        atk_label.text = f"ATK: {minion['attack']}"
                        def_label.text = f"DEF: {minion['defense']}"
                        atk_label.color = (1, 1, 1, 1)  # White text
                        def_label.color = (1, 1, 1, 1)  # White text
        
        # Update the ability button (fourth child)
        if len(widget.children) > 3:
            ability_btn = widget.children[-4]  # Fourth to last child
            if isinstance(ability_btn, Button):
                if not minions_available:
                    # Show locked state for ability button
                    ability_btn.text = "🔒 Locked"
                    ability_btn.background_color = (0.5, 0.5, 0.5, 1)  # Grey
                    ability_btn.disabled = True  # Disable the button
                else:
                    # Show different text based on minion status
                    if minion['is_alive']:
                        # Get the minion's equipped ability and cooldown status
                        equipped_ability = minion.get('combat_ability', None)
                        
                        if equipped_ability:
                            # Check if ability is on cooldown
                            if hasattr(self, 'player') and self.player:
                                is_on_cooldown = self.player.is_minion_ability_on_cooldown(minion["id"], equipped_ability)
                                
                                if is_on_cooldown:
                                    # Get remaining cooldown rounds
                                    minion_obj = self.player.get_minion_by_id(minion["id"])
                                    if minion_obj and "ability_cooldowns" in minion_obj:
                                        cooldown_remaining = minion_obj["ability_cooldowns"].get(equipped_ability, 0)
                                        ability_btn.text = f"⏳ {equipped_ability}\n({cooldown_remaining})"
                                        ability_btn.background_color = (0.6, 0.6, 0.6, 1)  # Gray (on cooldown)
                                    else:
                                        ability_btn.text = f"⏳ {equipped_ability}"
                                        ability_btn.background_color = (0.6, 0.6, 0.6, 1)  # Gray (on cooldown)
                                else:
                                    # Ability is ready
                                    ability_btn.text = f"⚔️ {equipped_ability}"
                                    ability_btn.background_color = (0.4, 0.2, 0.8, 1)  # Purple (ready)
                            else:
                                # Fallback if player not available
                                ability_btn.text = f"⚔️ {equipped_ability}"
                                ability_btn.background_color = (0.4, 0.2, 0.8, 1)  # Purple
                        else:
                            # No ability equipped
                            ability_btn.text = "⚔️ Attack"
                            ability_btn.background_color = (0.4, 0.2, 0.8, 1)  # Purple
                    else:
                        ability_btn.text = "💀 Dead"
                        ability_btn.background_color = (0.5, 0.1, 0.1, 1)  # Dark red
                    
                    ability_btn.disabled = False  # Enable the button
    
    def update_combat_log(self):
        """Update the combat log display"""
        if self.log_text_widget:
            self.log_text_widget.text = '\n'.join(self.combat_log)
    
    def add_combat_log_entry(self, message):
        """Add a message to the combat log"""
        self.combat_log.insert(0, message)
        # Keep only the last 15 entries
        if len(self.combat_log) > 15:
            self.combat_log = self.combat_log[:15]
        self.update_combat_log()
    
    def add_combat_log_message(self, message):
        """
        Add Combat Log Message Method
        =============================
        
        This method adds a message to the combat log display.
        
        Parameters:
        - message: The message to add to the combat log
        """
        self.add_combat_log_entry(message)
    

    
    def player_attack(self, instance):
        """
        Player Attack Method
        ====================
        
        This method handles the player attacking the enemy.
        Now uses targeting system for multiple enemies.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        if not self.player or not self.enemies:
            return
        
        if not self.enemies:
            self.add_combat_log_entry("No enemies to attack!")
            return
        
        # Enter targeting mode for attack
        self.enter_targeting_mode("attack")
    
    def player_defend(self, instance):
        """
        Player Defend Method
        ====================
        
        This method handles the player defending.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        if not self.player:
            return
        
        self.add_combat_log_entry(f"{self.player.name} takes a defensive stance!")
        # TODO: Implement defense mechanics
        
        # Disable player actions and advance to next turn
        self.disable_player_actions()
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.0)
    

    

    
    def enemy_turn(self, dt=None):
        """
        Enemy Turn Method
        =================
        
        This method handles the enemy's turn in combat.
        """
        if not self.enemies or not self.player:
            return
        
        # Reduce ability cooldowns and effect durations at the end of enemy's turn
        self.player.reduce_ability_cooldowns()
        self.player.reduce_effect_durations()
        
        # Update ability displays to show cooldown changes
        self.update_abilities_display()
        
        # Disable player actions during enemy turn
        self.disable_player_actions()
        
        # Get the first enemy (for now, we'll handle multiple enemies later)
        enemy = self.enemies[0] if self.enemies else None
        if not enemy:
            return
        
        # Enemy attacks player
        attack_result = enemy.attack_player(self.player)
        damage = attack_result["damage"]
        self.player.take_damage(damage)
        
        # Update displays
        self.update_player_display()
        self.add_combat_log_entry(f"💥 {enemy.name} attacks for {damage} damage!")
        
        # Check if player is defeated
        if not self.player.is_alive():
            self.handle_defeat()
            return
        
        # Continue to next player turn
        Clock.schedule_once(self.player_turn, 1.0)
    
    def handle_victory(self, dt=None):
        """
        Handle Victory Method
        ====================
        
        This method handles what happens when the player wins combat.
        
        Parameters:
        - dt: Time delta (optional, used when called by Clock.schedule_once)
        """
        # Calculate total rewards from defeated enemies
        # Note: We need to track defeated enemies separately since they're removed from self.enemies
        total_xp = 0
        total_gold = 0
        
        # For now, we'll use a simple approach - give rewards based on quest or enemy type
        if self.is_quest_combat and self.quest:
            # Quest rewards are handled by the quest system
            pass
        else:
            # Default rewards for non-quest combat
            total_xp = 10  # Default XP for defeating enemies
            total_gold = 5  # Default gold for defeating enemies
        
        self.add_combat_log_entry(f"🎉 Victory! All enemies defeated!")
        self.add_combat_log_entry(f"💰 Total Rewards: {total_xp} XP, {total_gold} Gold")
        
        # Give rewards to player
        if self.player:
            self.player.gain_experience(total_xp)
            self.player.gold += total_gold
            self.update_player_display()
        
        # Revive minions after combat
        if hasattr(self, 'player') and self.player:
            self.player.revive_minions()
        
        # If this is quest combat, complete the quest
        if self.is_quest_combat and self.quest_id:
            self.complete_quest_combat()
    
    def handle_defeat(self):
        """
        Handle Defeat Method
        ===================
        
        This method handles what happens when the player loses combat.
        """
        self.add_combat_log_entry("💀 Defeat! The enemies were too strong...")
        # TODO: Implement defeat consequences
    
    def complete_quest_combat(self):
        """
        Complete Quest Combat Method
        ============================
        
        This method handles quest completion after successful combat.
        """
        if not self.is_quest_combat or not self.quest_id:
            return
        
        # Get the game screen to access the quest system
        game_screen = self.manager.get_screen('game_screen')
        quest_system = game_screen.quest_system
        
        # Complete the quest
        rewards = quest_system.complete_quest(self.quest_id, self.player)
        
        if rewards:
            self.add_combat_log_entry(f"🎉 Quest completed! Rewards: {rewards['xp']} XP, {rewards['gold']} Gold")
            
            # Give XP to all minions that participated in this combat
            if hasattr(self, 'player') and self.player and self.minions:
                self._reward_participating_minions(rewards['xp'])
            
            # Store quest_id before clearing it
            completed_quest_id = self.quest_id
            
            # Clear quest combat state
            self.is_quest_combat = False
            self.quest_id = None
            
            # Check if this is the "First Blood" quest and show victory conversation
            if completed_quest_id == 'tutorial_3':  # First Blood quest ID
                self.show_first_blood_victory_conversation(completed_quest_id)
                return
            
            # If the Goblin King quest was completed, refresh minion displays
            if completed_quest_id == 'quest_goblin_3':
                print("👑 Goblin King defeated! Minions are now available!")
                # Refresh minion displays to show they're now available
                self.update_minion_displays()
            
            print(f"✅ Quest {completed_quest_id} completed successfully!")
            print(f"💰 Player now has {self.player.xp} XP and {self.player.gold} Gold")
        else:
            self.add_combat_log_entry("❌ Failed to complete quest!")
            print(f"❌ Failed to complete quest {self.quest_id}")
    
    def show_first_blood_victory_conversation(self, quest_id):
        """
        Show First Blood Victory Conversation Method
        ===========================================
        
        This method displays the first blood victory conversation when the player
        completes the "First Blood" quest.
        
        Parameters:
        - quest_id: The ID of the completed quest
        """
        print("🎭 Showing first blood victory conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ First blood victory conversation was skipped")
            else:
                print("✅ First blood victory conversation completed")
            
            # After conversation, return to game screen
            print("🎮 Returning to game screen...")
            self.manager.current = 'game_screen'
            
            # Update the game screen's displays
            game_screen = self.manager.get_screen('game_screen')
            game_screen.update_status_display()
            game_screen.update_quest_display()
        
        # Get the conversation manager from the game screen
        game_screen = self.manager.get_screen('game_screen')
        game_screen.conversation_manager.show_conversation('first_blood_victory', on_conversation_complete)
    

    
    def _reward_participating_minions(self, quest_xp):
        """
        Reward Participating Minions Method
        ===================================
        
        This method gives XP to all minions that participated in the completed quest.
        
        Parameters:
        - quest_xp: The XP reward from the quest
        """
        if not hasattr(self, 'player') or not self.player or not self.player.minions:
            return
        
        # Calculate minion XP reward (a portion of quest XP)
        minion_xp_reward = max(1, quest_xp // 4)  # Minions get 1/4 of quest XP, minimum 1
        
        leveled_up_minions = []
        
        for minion in self.player.minions:
            # Check if this minion participated in the current combat
            if minion["id"] in self.minions_participated_in_combat:
                # Give XP to the minion
                leveled_up = self.player.minion_gain_experience(minion["id"], minion_xp_reward)
                if leveled_up:
                    leveled_up_minions.append(minion["name"])
        
        # Log the rewards
        if leveled_up_minions:
            self.add_combat_log_entry(f"🎉 Minions leveled up: {', '.join(leveled_up_minions)}")
        
        if self.minions_participated_in_combat:
            self.add_combat_log_entry(f"👥 Minions gained {minion_xp_reward} XP each for quest participation!")
        
        # Clear the participation tracking for next combat
        self.minions_participated_in_combat.clear()
    
    def new_battle(self, instance):
        """
        New Battle Method
        =================
        
        This method starts a new battle with fresh enemies.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("🔄 Starting new battle...")  # Debug print to console
        self.reset_combat()
    
    def reset_combat(self):
        """
        Reset Combat Method
        ===================
        
        This method resets the combat state for a new battle.
        """
        # Clear all enemy widgets first to prevent artifacts
        for widget in self.enemy_widgets:
            self.clear_enemy_widget(widget)
        
        # Create new enemies based on quest or defaults
        if self.is_quest_combat and self.quest:
            game_screen = self.manager.get_screen('game_screen')
            quest_system = game_screen.quest_system
            self.create_quest_enemies(quest_system)
        else:
            # Create default test enemies
            self.enemies = [Enemy("baby_rat")]
        
        # Reset player health to full (for testing)
        if self.player:
            self.player.current_health = self.player.max_health
            self.update_player_display()
        
        # Clear combat log for new battle
        if self.is_quest_combat:
            self.combat_log = [
                "[COMBAT RESET]",
                f"Quest: {self.quest['name']}",
                f"Enemies detected: {len(self.enemies)}"
            ]
        else:
            self.combat_log = [
                "[COMBAT RESET]",
                "Ready for new battle!",
                f"Enemies detected: {len(self.enemies)}"
            ]
        
        # Clear minion participation tracking for new combat
        self.minions_participated_in_combat.clear()
        
        # Reduce minion ability cooldowns
        if hasattr(self, 'player') and self.player:
            self.player.reduce_minion_ability_cooldowns()
        
        # Update all displays
        self.update_all_displays()
        
        # Set up turn order and start combat
        self.setup_turn_order()
        
        print("🔄 Combat reset for new battle!")
    
    def use_special_ability(self, button):
        """
        Use Special Ability Method
        ==========================
        
        This method handles using equipped special abilities in combat.
        Now uses targeting system for offensive abilities.
        
        Parameters:
        - button: The button that was pressed (contains ability_id)
        """
        
        if not self.player or not button.ability_id:
            self.add_combat_log_entry("❌ No ability available to use!")
            return
        
        # Check if this is an offensive ability that needs targeting
        ability_name = button.ability_id
        # print(f"DEBUG: Checking if {ability_name} is offensive")  # Debug removed
        
        # Prevent using abilities if already in targeting mode
        if self.targeting_mode:
            return
        
        # Prevent rapid successive clicks
        import time
        current_time = time.time()
        if hasattr(self, 'last_ability_click_time') and current_time - self.last_ability_click_time < 0.5:
            return
        self.last_ability_click_time = current_time
            
        if ability_name in ["Power Attack", "Arcane Claw", "Fury Strike", "Blood Strike", "Arcane Shot", "Poison Strike", "Stun Strike", "Weaken Strike", "Vulnerable Strike"]:
            # Offensive ability - use targeting system
            self.enter_targeting_mode("ability", button)
            return
        
        elif ability_name == "Demon Wave":
            # Multi-target ability - execute immediately
            self.execute_multi_target_ability(ability_name)
            return
        
        # Non-offensive ability (heal, buff, etc.) - use directly
        result = self.player.use_equipped_ability(ability_name, None)
        
        if result["success"]:
            self.add_combat_log_entry(result["message"])
            
            # Apply actual ability effects to combat
            effect = result.get("effect", {})
            effect_type = effect.get("type", "placeholder")
            
            if effect_type == "damage" and self.enemies:
                # Damage is already applied in the ability, just check for defeat
                # For non-targeting abilities, check if any enemy is defeated
                defeated_enemies = [enemy for enemy in self.enemies if not enemy.is_alive]
                for enemy in defeated_enemies:
                    self.add_combat_log_entry(f"💀 {enemy.name} was defeated!")
                    self.enemies.remove(enemy)
                
                # Check for victory
                if not self.enemies:
                    Clock.schedule_once(self.handle_victory, 1.0)
                    return
            
            elif effect_type == "heal":
                # Heal effect is already applied in the player's use_equipped_ability method
                # Just update the display
                self.update_player_display()
            
            # Update displays
            self.update_enemy_displays()
            self.update_player_display()
            self.update_abilities_display()  # Update ability buttons to show cooldowns
            
        else:
            self.add_combat_log_entry(result["message"])
        
        # Disable player actions and advance to next turn
        self.disable_player_actions()
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.5)
    
    def execute_multi_target_ability(self, ability_name):
        """
        Execute Multi-Target Ability Method
        ===================================
        
        This method executes abilities that affect multiple targets.
        
        Parameters:
        - ability_name: The name of the ability to execute
        """
        if not self.player or not self.enemies:
            return
        
        if ability_name == "Demon Wave":
            # Demon Wave: Damage all enemies for 1.5x Magic damage
            damage = int(self.player.magic * 1.5)
            damage = max(1, damage)  # Minimum 1 damage
            
            # Apply damage to all alive enemies
            alive_enemies = [e for e in self.enemies if e.is_alive]
            for enemy in alive_enemies:
                enemy.take_damage(damage)
            
            self.add_combat_log_entry(f"🌊 Demon Wave hits all enemies for {damage} damage!")
            
            # Check for defeated enemies
            defeated_enemies = [e for e in alive_enemies if not e.is_alive]
            for enemy in defeated_enemies:
                self.add_combat_log_entry(f"💀 {enemy.name} was defeated!")
                self.enemies.remove(enemy)
            
            # Check for victory
            if not self.enemies:
                Clock.schedule_once(self.handle_victory, 1.0)
                return
        
        # Update displays
        self.update_enemy_displays()
        self.update_player_display()
        self.update_abilities_display()
        
        # Disable player actions and advance to next turn
        self.disable_player_actions()
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.5)
    
    def use_combat_item(self, button):
        """
        Use Combat Item Method
        ======================
        
        This method uses a combat item during combat.
        
        Parameters:
        - button: The button that was pressed
        """
        
        if not self.player:
            return
        
        # Get the item ID from the button
        item_id = getattr(button, 'item_id', None)
        
        if not item_id:
            self.add_combat_log_entry("No item selected")
            return
        
        # Use the combat item
        result = self.player.use_combat_item(item_id)
        
        # Add result to combat log
        self.add_combat_log_entry(result["message"])
        
        # Update displays
        self.update_player_display()
        self.update_combat_items_display()
        
        # Disable player actions and advance to next turn
        self.disable_player_actions()
        self.advance_turn()
        Clock.schedule_once(self.execute_turn, 1.0)
    
    def use_item(self, button):
        """Placeholder for item usage"""
        self.add_combat_log_entry(f"Used item: {button.text}")
        # TODO: Implement item system
    
    def use_minion_ability(self, button):
        """Placeholder for minion ability usage"""
        self.add_combat_log_entry(f"Minion used ability: {button.text}")
        # TODO: Implement minion abilities
    
    def end_combat(self, instance):
        """
        End Combat Method
        =================
        
        This method ends the combat screen and returns to the game screen.
        It also updates the game screen's player with any changes from combat.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("Ending combat...")  # Debug print to console
        
        # Update the game screen's player with our player's current state
        game_screen = self.manager.get_screen('game_screen')
        game_screen.player = self.player
        
        # Debug: Print player stats before UI update
        print(f"🔍 Before UI update - Player XP: {self.player.xp}, Gold: {self.player.gold}")
        
        game_screen.update_status_display()
        game_screen.update_quest_display()
        
        # Debug: Print player stats after UI update
        print(f"🔍 After UI update - Player XP: {self.player.xp}, Gold: {self.player.gold}")
        
        # Clear quest combat state if returning from quest combat
        if self.is_quest_combat:
            self.is_quest_combat = False
            self.quest_id = None
            print("🔄 Returning from quest combat")
        
        # Reset combat for next time
        self.reset_combat()
        # Switch back to the game screen
        self.manager.current = 'game_screen'


class EvolutionGridScreen(Screen):
    """
    Evolution Grid Screen Class
    ==========================
    
    This class represents the screen where players can view and unlock evolution tiles.
    It displays the 5x5 evolution grid and allows players to make strategic choices.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(EvolutionGridScreen, self).__init__(**kwargs)
        
        # Create a vertical layout for the talent grid screen
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Create a title label
        title_label = Label(
            text='Evolution Grid',
            font_size='24sp',
            size_hint_y=None,
            height=60,
            color=(0.9, 0.6, 0.2, 1)  # Orange color
        )
        
        # Create a scrollable area for the evolution grid display
        from kivy.uix.scrollview import ScrollView
        from kivy.uix.gridlayout import GridLayout
        
        # Create a scroll view to handle overflow
        scroll_view = ScrollView(size_hint=(1, 1))
        
        # Create a grid layout for the evolution display
        self.evolution_grid_layout = GridLayout(
            cols=1,  # Single column for now
            spacing=10,
            size_hint_y=None,
            padding=10
        )
        self.evolution_grid_layout.bind(minimum_height=self.evolution_grid_layout.setter('height'))
        
        # Add the grid layout to the scroll view
        scroll_view.add_widget(self.evolution_grid_layout)
        
        # Create a label for evolution points
        self.evolution_points_label = Label(
            text='Evolution Points: 0',
            font_size='16sp',
            size_hint_y=None,
            height=40,
            color=(0.2, 0.8, 0.2, 1)  # Green color
        )
        
        # Create a button layout for the bottom buttons
        button_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            spacing=10,
            padding=[0, 10, 0, 0]
        )
        
        # Create a respec button
        respec_button = Button(
            text='[RESPEC] Reset Grid',
            size_hint_x=0.5,
            background_color=(0.8, 0.2, 0.2, 1)  # Red background for warning
        )
        respec_button.bind(on_press=self.respec_grid)
        
        # Create a back button
        back_button = Button(
            text='Return',
            size_hint_x=0.5,
            background_color=(0.5, 0.5, 0.5, 1)  # Gray background
        )
        back_button.bind(on_press=self.back_to_character_page)
        
        # Add buttons to button layout
        button_layout.add_widget(respec_button)
        button_layout.add_widget(back_button)
        
        # Add all widgets to layout
        layout.add_widget(title_label)
        layout.add_widget(self.evolution_points_label)
        layout.add_widget(scroll_view)
        layout.add_widget(button_layout)
        
        # Add the layout to this screen
        self.add_widget(layout)
        
        # Initialize player reference
        self.player = None
        self.game_screen = None
    
    def set_player(self, player, game_screen=None):
        """
        Set Player Method
        =================
        
        This method sets the player reference and updates the display.
        
        Parameters:
        - player: The player object
        - game_screen: Reference to the game screen for updating stats
        """
        self.player = player
        self.game_screen = game_screen
        self.update_evolution_display()
    
    def update_evolution_display(self):
        """
        Update Evolution Display Method
        ===============================
        
        This method updates the evolution grid display with current player data.
        Creates a visual 13x13 grid with larger, more interactive buttons.
        Shows a 7x7 view centered on the player's position for readability.
        """
        if not self.player:
            return
        
        # Clear existing widgets
        self.evolution_grid_layout.clear_widgets()
        
        # Update evolution points display
        evolution_points = self.player.evolution_grid.evolution_points
        self.evolution_points_label.text = f'Evolution Points: {evolution_points}'
        
        # Create a title for the visual grid
        grid_title = Label(
            text='Evolution Grid (13x13) - Centered View',
            font_size='18sp',
            size_hint_y=None,
            height=50,
            color=(0.9, 0.6, 0.2, 1),  # Orange color
            bold=True
        )
        self.evolution_grid_layout.add_widget(grid_title)
        
        # Create a visual 7x7 grid using GridLayout (centered view of 13x13)
        from kivy.metrics import dp
        
        # Create the main grid container
        grid_container = GridLayout(
            cols=7,  # 7 columns for 7x7 view
            rows=7,  # 7 rows for 7x7 view
            spacing=dp(8),  # Space between grid cells
            size_hint_y=None,
            height=dp(400),  # Fixed height for the grid
            padding=dp(10)
        )
        
        # Get player's evolution grid data
        unlocked_tiles = self.player.evolution_grid.unlocked_tiles
        available_tiles = self.player.evolution_grid.available_tiles
        tile_map = self.player.evolution_grid.tile_map
        center_pos = self.player.evolution_grid.evolution_position
        
        # Calculate the view range (7x7 centered on player position)
        start_row = max(0, center_pos[0] - 3)
        end_row = min(13, center_pos[0] + 4)
        start_col = max(0, center_pos[1] - 3)
        end_col = min(13, center_pos[1] + 4)
        
        # Create the 7x7 visual grid (centered view)
        for row in range(start_row, end_row):
            for col in range(start_col, end_col):
                pos = (row, col)
                tile_effect = tile_map.get(pos)
                
                # Create a button for each grid position
                if pos in unlocked_tiles:
                    # Unlocked tile - show as green with checkmark
                    tile_button = Button(
                        text='✓\nUNLOCKED',
                        size_hint=(1, 1),
                        background_color=(0.2, 0.8, 0.2, 1),  # Green
                        color=(1, 1, 1, 1),  # White text
                        font_size='12sp',
                        bold=True
                    )
                    # Add tooltip with tile info
                    if tile_effect:
                        tile_button.text = f'✓\n{tile_effect.label}'
                        tile_button.background_color = (0.1, 0.7, 0.1, 1)  # Darker green for unlocked
                elif pos in available_tiles and evolution_points > 0:
                    # Available tile - show as blue and clickable
                    if tile_effect:
                        tile_button = Button(
                            text=f'🔓\n{tile_effect.label}',
                            size_hint=(1, 1),
                            background_color=(0.3, 0.5, 0.9, 1),  # Blue
                            color=(1, 1, 1, 1),  # White text
                            font_size='10sp',
                            bold=True
                        )
                        # Bind click event to unlock this tile
                        tile_button.bind(on_press=lambda btn, p=pos: self.unlock_tile(p))
                    else:
                        tile_button = Button(
                            text='🔓\nAVAILABLE',
                            size_hint=(1, 1),
                            background_color=(0.3, 0.5, 0.9, 1),  # Blue
                            color=(1, 1, 1, 1),  # White text
                            font_size='10sp',
                            bold=True
                        )
                else:
                    # Locked tile - show as gray and disabled
                    if tile_effect:
                        tile_button = Button(
                            text=f'🔒\n{tile_effect.label}',
                            size_hint=(1, 1),
                            background_color=(0.4, 0.4, 0.4, 1),  # Gray
                            color=(0.7, 0.7, 0.7, 1),  # Light gray text
                            font_size='10sp',
                            disabled=True
                        )
                    else:
                        tile_button = Button(
                            text='🔒\nLOCKED',
                            size_hint=(1, 1),
                            background_color=(0.4, 0.4, 0.4, 1),  # Gray
                            color=(0.7, 0.7, 0.7, 1),  # Light gray text
                            font_size='10sp',
                            disabled=True
                        )
                
                # Add the tile button to the grid
                grid_container.add_widget(tile_button)
        
        # Add the visual grid to the layout
        self.evolution_grid_layout.add_widget(grid_container)
        
        # Add a legend explaining the grid
        legend_label = Label(
            text='Legend: ✓ = Unlocked | 🔓 = Available | 🔒 = Locked',
            font_size='12sp',
            size_hint_y=None,
            height=30,
            color=(0.8, 0.8, 0.8, 1)  # Light gray
        )
        self.evolution_grid_layout.add_widget(legend_label)
        
        # Show detailed information for available tiles
        if available_tiles and evolution_points > 0:
            # Create a label for available tiles details
            available_label = Label(
                text='\nAvailable Tiles for Unlocking:',
                font_size='14sp',
                size_hint_y=None,
                height=40,
                color=(0.2, 0.8, 0.2, 1),  # Green color
                bold=True
            )
            self.evolution_grid_layout.add_widget(available_label)
            
            # Add detailed buttons for each available tile
            for pos in sorted(available_tiles):
                tile_info = self.player.evolution_grid.get_tile_info(pos)
                if tile_info:
                    # Create a more detailed button with better formatting
                    tile_button = Button(
                        text=f'[{pos[0]},{pos[1]}] {tile_info["label"]}\n{tile_info["flavor_text"]}',
                        size_hint_y=None,
                        height=dp(100),  # Larger height for better readability
                        background_color=(0.2, 0.6, 0.2, 1),  # Green background
                        font_size='12sp',
                        color=(1, 1, 1, 1)  # White text
                    )
                    tile_button.bind(on_press=lambda btn, p=pos: self.unlock_tile(p))
                    self.evolution_grid_layout.add_widget(tile_button)
        else:
            if evolution_points <= 0:
                no_points_label = Label(
                    text='No evolution points available. Level up to gain evolution points!',
                    font_size='14sp',
                    size_hint_y=None,
                    height=40,
                    color=(0.8, 0.2, 0.2, 1),  # Red color
                    bold=True
                )
                self.evolution_grid_layout.add_widget(no_points_label)
            else:
                no_tiles_label = Label(
                    text='No tiles available to unlock at your current position.',
                    font_size='14sp',
                    size_hint_y=None,
                    height=40,
                    color=(0.8, 0.8, 0.2, 1),  # Yellow color
                    bold=True
                )
                self.evolution_grid_layout.add_widget(no_tiles_label)
    
    def unlock_tile(self, pos):
        """
        Unlock Tile Method
        ==================
        
        This method handles tile unlocking.
        
        Parameters:
        - pos: The tile position (row, column) to unlock
        """
        if not self.player:
            return
        
        try:
            # Try to unlock the tile
            success, message, effects = self.player.evolution_grid.unlock_tile(pos, self.player)
            print(f"🎯 {message}")
            
            if success and effects:
                print(f"🎯 Effects applied: {effects}")
            
            # Update the display
            self.update_evolution_display()
            
            # Update the game screen's stats display if available
            if self.game_screen:
                self.game_screen.update_status_display()
            
            # Check if the combat abilities tutorial should be triggered
            if success and effects and effects.get("show_combat_tutorial"):
                self.show_combat_abilities_tutorial()
            
        except Exception as e:
            print(f"🎯 Error unlocking tile: {e}")
    
    def respec_grid(self, instance):
        """
        Respec Grid Method
        ==================
        
        This method resets the evolution grid and refunds all evolution points.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        if not self.player:
            return
        
        try:
            # Call the evolution grid's respec method
            success, message, points_refunded = self.player.evolution_grid.respec_grid(self.player)
            print(f"🔄 {message}")
            
            if success:
                print(f"🔄 Refunded {points_refunded} evolution points!")
                
                # Update the display
                self.update_evolution_display()
                
                # Update the game screen's stats display if available
                if self.game_screen:
                    self.game_screen.update_status_display()
            else:
                print(f"🔄 {message}")
                
        except Exception as e:
            print(f"🔄 Error during respec: {e}")
    
    def back_to_character_page(self, instance):
        """
        Back to Character Page Method
        =============================
        
        This method returns the player to the character page screen.
        
        Parameters:
        - instance: The button that was pressed (required by Kivy)
        """
        print("Returning to character page...")  # Debug print to console
        # Update the character page before switching to it
        character_page_screen = self.manager.get_screen('character_page_screen')
        if character_page_screen.player:
            character_page_screen.update_display()
        # Switch back to the character page screen
        self.manager.current = 'character_page_screen'
    
    def show_combat_abilities_tutorial(self):
        """
        Show Combat Abilities Tutorial Method
        ====================================
        
        This method displays the combat abilities tutorial conversation when the player
        learns their first combat ability.
        """
        print("🎭 Showing combat abilities tutorial...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ Combat abilities tutorial was skipped")
            else:
                print("✅ Combat abilities tutorial completed")
            
            # After conversation, player can continue with the evolution grid
            print("🎮 Player can continue with evolution grid!")
        
        # Get the conversation manager from the game screen
        if self.game_screen and hasattr(self.game_screen, 'conversation_manager'):
            self.game_screen.conversation_manager.show_conversation('combat_abilities_tutorial', on_conversation_complete)
        else:
            print("❌ Conversation manager not available in GameScreen.")
            # Try to get it from the screen manager
            try:
                game_screen = self.manager.get_screen('game_screen')
                if game_screen and hasattr(game_screen, 'conversation_manager'):
                    game_screen.conversation_manager.show_conversation('combat_abilities_tutorial', on_conversation_complete)
                else:
                    print("❌ Conversation manager not available in screen manager.")
                    on_conversation_complete('combat_abilities_tutorial', False)  # Call callback directly if manager not found
            except Exception as e:
                print(f"❌ Error accessing conversation manager: {e}")
                on_conversation_complete('combat_abilities_tutorial', False)  # Call callback directly if manager not found


class QuestScreen(Screen):
    """
    Quest Screen Class
    ==================
    
    This screen provides a dedicated interface for viewing and selecting quests.
    Players can see all available quests, their requirements, and rewards.
    Non-tutorial quests are repeatable for farming and training.
    """
    
    def __init__(self, **kwargs):
        super(QuestScreen, self).__init__(**kwargs)
        
        # Create the main layout
        layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        # Title
        title = Label(
            text='Quest Board',
            size_hint_y=None,
            height=dp(40),
            font_size='20sp',
            bold=True
        )
        layout.add_widget(title)
        
        # Create scrollable quest list
        scroll_view = ScrollView(size_hint=(1, 1))
        self.quest_layout = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None)
        self.quest_layout.bind(minimum_height=self.quest_layout.setter('height'))
        
        scroll_view.add_widget(self.quest_layout)
        layout.add_widget(scroll_view)
        
        # Back button
        back_button = Button(
            text='Back to Game',
            size_hint_y=None,
            height=dp(50)
        )
        back_button.bind(on_press=self.go_back)
        layout.add_widget(back_button)
        
        self.add_widget(layout)
        
        # Initialize variables
        self.player = None
        self.quest_system = None
        self.game_screen = None
    
    def set_game_screen(self, game_screen):
        """Set reference to game screen for accessing player and quest system"""
        self.game_screen = game_screen
        self.player = game_screen.player
        self.quest_system = game_screen.quest_system
        
        # Check if tutorial is completed and we haven't shown the completion conversation yet
        if (self.quest_system and 
            self.quest_system.tutorial_completed and 
            not self.player.quest_board_tutorial_shown):
            self.show_tutorial_completion_conversation()
        else:
            self.update_quest_display()
    
    def show_tutorial_completion_conversation(self):
        """
        Show Tutorial Completion Conversation Method
        ===========================================
        
        This method displays the tutorial completion conversation when the player
        enters the quest screen for the first time after completing the tutorial.
        """
        print("🎭 Showing tutorial completion conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ Tutorial completion conversation was skipped")
            else:
                print("✅ Tutorial completion conversation completed")
            
            # Mark that we've shown the conversation
            self.player.quest_board_tutorial_shown = True
            
            # After conversation, update the quest display
            print("🎮 Updating quest display...")
            self.update_quest_display()
        
        # Get the conversation manager from the game screen
        game_screen = self.manager.get_screen('game_screen')
        game_screen.conversation_manager.show_conversation('quest_board_tutorial_complete', on_conversation_complete)
    
    def update_quest_display(self):
        """Update the quest display with all available quests"""
        # Clear existing quest widgets
        self.quest_layout.clear_widgets()
        
        if not self.quest_system:
            return
        
        # Get all available quests
        available_quests = self.quest_system.get_available_quests(self.player)
        
        if not available_quests:
            # Show message if no quests available
            no_quests_label = Label(
                text='No quests available at this time.',
                size_hint_y=None,
                height=dp(40)
            )
            self.quest_layout.add_widget(no_quests_label)
            return
        
        # Group quests by chain
        quest_chains = {}
        for quest in available_quests:
            chain_id = quest.get('chain_id', 'unknown')
            if chain_id not in quest_chains:
                quest_chains[chain_id] = []
            quest_chains[chain_id].append(quest)
        
        # Display quests by chain
        for chain_id, quests in quest_chains.items():
            # Chain header
            chain_info = self.quest_system.get_chain_info(chain_id)
            chain_name = chain_info.get('name', chain_id.replace('_', ' ').title())
            
            chain_header = Label(
                text=f'=== {chain_name} ===',
                size_hint_y=None,
                height=dp(30),
                font_size='16sp',
                bold=True
            )
            self.quest_layout.add_widget(chain_header)
            
            # Quest descriptions
            for quest in quests:
                quest_widget = self.create_quest_widget(quest)
                self.quest_layout.add_widget(quest_widget)
    
    def create_quest_widget(self, quest):
        """Create a widget for displaying a single quest"""
        # Check quest status for button coloring
        is_unlocked = self.quest_system.is_quest_unlocked(quest, self.player)
        is_completed = quest['id'] in self.quest_system.completed_quests
        
        # Main quest container with consistent black background
        quest_container = ColoredBoxLayout(
            orientation='vertical', 
            size_hint_y=None, 
            height=dp(120),
            background_color=(0.1, 0.1, 0.1, 0.9),  # Consistent black background
            padding=dp(5)
        )
        
        # Quest header with name and energy cost
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(30))
        
        quest_name = Label(
            text=f"{quest['name']} ({quest['energy_cost']} Energy)",
            size_hint_x=0.7,
            font_size='14sp',
            bold=True
        )
        header_layout.add_widget(quest_name)
        
        # Check if player has enough energy
        can_afford = self.player.current_energy >= quest['energy_cost']
        energy_status = Label(
            text=f"Energy: {self.player.current_energy}/{quest['energy_cost']}",
            size_hint_x=0.3,
            font_size='12sp',
            color=(1, 0, 0, 1) if not can_afford else (0, 1, 0, 1)
        )
        header_layout.add_widget(energy_status)
        
        quest_container.add_widget(header_layout)
        
        # Quest description
        description = Label(
            text=quest['description'],
            size_hint_y=None,
            height=dp(40),
            font_size='12sp'
        )
        quest_container.add_widget(description)
        
        # Rewards and start button
        footer_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(40))
        
        # Rewards display
        rewards_text = f"Rewards: {quest['rewards']['xp']} XP, {quest['rewards']['gold']} Gold"
        if quest['rewards']['soul_shards'] > 0:
            rewards_text += f", {quest['rewards']['soul_shards']} Soul Shards"
        
        rewards_label = Label(
            text=rewards_text,
            size_hint_x=0.6,
            font_size='11sp'
        )
        footer_layout.add_widget(rewards_label)
        
        # Determine button color and text based on quest status
        if is_completed:
            button_text = 'Start Quest'
            button_color = (0.4, 0.1, 0.6, 1)  # Dark purple for completed but repeatable
            button_disabled = not can_afford
        elif is_unlocked:
            button_text = 'Start Quest'
            button_color = (0.1, 0.6, 0.1, 1)  # Green for unlocked but incomplete
            button_disabled = not can_afford
        else:
            button_text = 'Locked'
            button_color = (0.2, 0.2, 0.2, 1)  # Dark grey for locked
            button_disabled = True
        
        # Start quest button with color coding
        start_button = Button(
            text=button_text,
            size_hint_x=0.4,
            background_color=button_color,
            disabled=button_disabled
        )
        start_button.bind(on_press=lambda instance: self.start_quest(quest))
        footer_layout.add_widget(start_button)
        
        quest_container.add_widget(footer_layout)
        
        return quest_container
    
    def start_quest(self, quest):
        """Start the selected quest"""
        if not self.player or not self.quest_system:
            return
        
        # Check energy again (in case it changed)
        if self.player.current_energy < quest['energy_cost']:
            print(f"Not enough energy! Need {quest['energy_cost']}, have {self.player.current_energy}")
            return
        
        # Check if this is the "First Steps" quest and show conversation
        if quest['id'] == 'tutorial_2':  # First Steps quest ID
            self.show_first_steps_conversation(quest)
            return
        
        # Check if this is the "First Blood" quest and show conversation
        if quest['id'] == 'tutorial_3':  # First Blood quest ID
            self.show_first_blood_conversation(quest)
            return
        
        # Check if this is the "Goblin King" quest and show conversation (first time only)
        if quest['id'] == 'quest_goblin_3' and not self.player.goblin_king_intro_shown:
            self.show_goblin_king_intro_conversation(quest)
            return
        
        # For other quests, proceed normally
        self.proceed_with_quest(quest)
    
    def show_first_steps_conversation(self, quest):
        """
        Show First Steps Conversation Method
        ===================================
        
        This method displays the first steps conversation when the player
        starts the "First Steps" quest.
        
        Parameters:
        - quest: The quest data for First Steps
        """
        print("🎭 Showing first steps conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ First steps conversation was skipped")
            else:
                print("✅ First steps conversation completed")
            
            # After conversation, proceed with the quest
            print("🎮 Proceeding with First Steps quest...")
            self.proceed_with_quest(quest)
        
        # Get the conversation manager from the game screen
        game_screen = self.manager.get_screen('game_screen')
        game_screen.conversation_manager.show_conversation('first_steps_intro', on_conversation_complete)
    
    def show_first_blood_conversation(self, quest):
        """
        Show First Blood Conversation Method
        ===================================
        
        This method displays the first blood conversation when the player
        starts the "First Blood" quest.
        
        Parameters:
        - quest: The quest data for First Blood
        """
        print("🎭 Showing first blood conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ First blood conversation was skipped")
            else:
                print("✅ First blood conversation completed")
            
            # After conversation, proceed with the quest
            print("🎮 Proceeding with First Blood quest...")
            self.proceed_with_quest(quest)
        
        # Get the conversation manager from the game screen
        game_screen = self.manager.get_screen('game_screen')
        game_screen.conversation_manager.show_conversation('first_blood_intro', on_conversation_complete)
    
    def show_goblin_king_intro_conversation(self, quest):
        """
        Show Goblin King Intro Conversation Method
        =========================================
        
        This method displays the goblin king intro conversation when the player
        starts the "Goblin King" quest for the first time.
        
        Parameters:
        - quest: The quest data for Goblin King
        """
        print("🎭 Showing goblin king intro conversation...")
        
        def on_conversation_complete(conversation_id, skipped):
            """
            Callback function that runs when the conversation is completed
            
            Parameters:
            - conversation_id: The ID of the completed conversation
            - skipped: Whether the conversation was skipped
            """
            if skipped:
                print("⏭️ Goblin king intro conversation was skipped")
            else:
                print("✅ Goblin king intro conversation completed")
            
            # Mark that we've shown the conversation
            self.player.goblin_king_intro_shown = True
            
            # After conversation, proceed with the quest
            print("🎮 Proceeding with Goblin King quest...")
            self.proceed_with_quest(quest)
        
        # Get the conversation manager from the game screen
        game_screen = self.manager.get_screen('game_screen')
        game_screen.conversation_manager.show_conversation('goblin_king_intro', on_conversation_complete)
    
    def proceed_with_quest(self, quest):
        """
        Proceed With Quest Method
        =========================
        
        This method handles the actual quest execution after any conversations.
        
        Parameters:
        - quest: The quest data to execute
        """
        # Deduct energy
        self.player.current_energy -= quest['energy_cost']
        
        # Set active quest
        self.quest_system.set_active_quest(quest)
        
        # Check if quest requires combat
        if self.quest_system.quest_requires_combat(quest['id']):
            # Switch to combat screen for combat quests
            combat_screen = self.manager.get_screen('combat_screen')
            combat_screen.set_player(self.player)
            combat_screen.set_quest(quest)
            self.manager.current = 'combat_screen'
        else:
            # Complete non-combat quests immediately
            self.quest_system.complete_quest(quest['id'], self.player)
            print(f"✅ Completed non-combat quest: {quest['name']}")
            # Return to game screen
            self.manager.current = 'game_screen'
    
    def go_back(self, instance):
        """Return to the game screen"""
        if self.game_screen:
            # Update the game screen's quest display
            self.game_screen.update_quest_display()
        self.manager.current = 'game_screen'


class ColoredBoxLayout(BoxLayout):
    """A BoxLayout with a colored background"""
    
    def __init__(self, background_color=(1, 1, 1, 1), **kwargs):
        super().__init__(**kwargs)
        self.background_color = background_color
        self.bind(size=self._update_rect, pos=self._update_rect)
    
    def _update_rect(self, instance, value):
        """Update the background rectangle when size or position changes"""
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.background_color)
            Rectangle(pos=self.pos, size=self.size)




class InventoryScreen(Screen):
    """
    Inventory Screen Class
    =====================
    
    This class represents the inventory screen where players can view and manage their items.
    It displays all items in the player's inventory with options to use, drop, or view details.
    """
    
    def __init__(self, **kwargs):
        """
        Inventory Screen Constructor
        ===========================
        
        This method initializes the inventory screen with its UI elements.
        """
        
        # Call the parent class constructor first
        super().__init__(**kwargs)
        
        # Initialize player reference
        self.player = None
        
        # Create the main layout
        self.create_inventory_layout()
    
    def create_inventory_layout(self):
        """
        Create Inventory Layout Method
        =============================
        
        This method creates the main layout for the inventory screen.
        """
        
        # Create main vertical layout
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Create header section
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=0.15)
        
        # Title label
        title_label = Label(
            text='[INVENTORY]',
            font_size='24sp',
            size_hint_x=0.7
        )
        
        # Back button
        back_button = Button(
            text='[BACK]',
            size_hint_x=0.3,
            on_press=self.go_back
        )
        
        header_layout.add_widget(title_label)
        header_layout.add_widget(back_button)
        
        # Create inventory info section
        info_layout = BoxLayout(orientation='horizontal', size_hint_y=0.1)
        
        # Inventory space info
        self.space_label = Label(
            text='Slots: 0/20',
            font_size='14sp',
            size_hint_x=0.5
        )
        
        # Gold display
        self.gold_label = Label(
            text='Gold: 0',
            font_size='14sp',
            size_hint_x=0.5
        )
        
        info_layout.add_widget(self.space_label)
        info_layout.add_widget(self.gold_label)
        
        # Create combat items section
        combat_layout = BoxLayout(orientation='vertical', size_hint_y=0.15)
        
        # Combat items title
        combat_title = Label(
            text='Combat Items (0/3)',
            font_size='16sp',
            size_hint_y=0.4
        )
        self.combat_title = combat_title
        
        # Combat items display
        combat_items_layout = BoxLayout(orientation='horizontal', size_hint_y=0.6)
        self.combat_items_layout = combat_items_layout
        
        combat_layout.add_widget(combat_title)
        combat_layout.add_widget(combat_items_layout)
        
        # Create scrollable inventory area
        scroll_layout = ScrollView(size_hint_y=0.55)
        
        # Create grid layout for items
        self.items_grid = GridLayout(
            cols=2,
            spacing=5,
            size_hint_y=None
        )
        self.items_grid.bind(minimum_height=self.items_grid.setter('height'))
        
        scroll_layout.add_widget(self.items_grid)
        
        # Create action buttons section
        action_layout = BoxLayout(orientation='horizontal', size_hint_y=0.1)
        
        # Use item button
        use_button = Button(
            text='[USE ITEM]',
            size_hint_x=0.33,
            on_press=self.use_selected_item
        )
        
        # Add to combat button
        self.add_to_combat_button = Button(
            text='[ADD TO COMBAT]',
            size_hint_x=0.33,
            on_press=self.add_to_combat
        )
        
        # Drop item button
        drop_button = Button(
            text='[DROP ITEM]',
            size_hint_x=0.33,
            on_press=self.drop_selected_item
        )
        
        action_layout.add_widget(use_button)
        action_layout.add_widget(self.add_to_combat_button)
        action_layout.add_widget(drop_button)
        
        # Add all sections to main layout
        main_layout.add_widget(header_layout)
        main_layout.add_widget(info_layout)
        main_layout.add_widget(combat_layout)
        main_layout.add_widget(scroll_layout)
        main_layout.add_widget(action_layout)
        
        # Set the main layout as the screen's widget
        self.add_widget(main_layout)
    
    def set_player(self, player):
        """
        Set Player Method
        ================
        
        This method sets the player reference and updates the display.
        
        Parameters:
        - player: The player object
        """
        
        self.player = player
        self.update_inventory_display()
    
    def update_inventory_display(self):
        """
        Update Inventory Display Method
        ===============================
        
        This method updates the inventory display with current player data.
        """
        
        if not self.player:
            return
        
        # Update space and gold info
        space_info = self.player.inventory.get_inventory_space()
        self.space_label.text = f'Slots: {space_info["used_slots"]}/{space_info["total_slots"]}'
        self.gold_label.text = f'Gold: {self.player.gold}'
        
        # Clear existing items
        self.items_grid.clear_widgets()
        
        # Add items to grid
        for item in self.player.inventory.items:
            self.create_item_widget(item)
        
        # Add empty slots if inventory is not full
        empty_slots = space_info["available_slots"]
        for _ in range(empty_slots):
            self.create_empty_slot()
        
        # Update combat items display
        self.update_combat_items_display()
    
    def create_item_widget(self, item):
        """
        Create Item Widget Method
        =========================
        
        This method creates a widget for displaying an individual item.
        
        Parameters:
        - item: The Item object to display
        """
        
        # Create item container
        item_container = BoxLayout(orientation='vertical', size_hint_y=None, height=120)
        
        # Item name and quantity
        if item.stackable and item.quantity > 1:
            name_text = f'{item.name} (x{item.quantity})'
        else:
            name_text = item.name
        
        name_label = Label(
            text=name_text,
            font_size='12sp',
            size_hint_y=0.4,
            text_size=(None, None),
            halign='center',
            valign='middle'
        )
        name_label.bind(size=lambda s, w: setattr(name_label, 'text_size', w))
        
        # Item description (truncated)
        desc_text = item.description[:30] + '...' if len(item.description) > 30 else item.description
        desc_label = Label(
            text=desc_text,
            font_size='10sp',
            size_hint_y=0.3,
            text_size=(None, None),
            halign='center',
            valign='middle'
        )
        desc_label.bind(size=lambda s, w: setattr(desc_label, 'text_size', w))
        
        # Item type and value
        type_text = f'{item.type.title()} - Value: {item.value}'
        type_label = Label(
            text=type_text,
            font_size='9sp',
            size_hint_y=0.2,
            text_size=(None, None),
            halign='center',
            valign='middle'
        )
        type_label.bind(size=lambda s, w: setattr(type_label, 'text_size', w))
        
        # Use button
        use_button = Button(
            text='[USE]',
            font_size='10sp',
            size_hint_y=0.1,
            on_press=lambda x: self.use_item(item)
        )
        
        # Add to combat button
        add_to_combat_button = Button(
            text='[ADD TO COMBAT]',
            font_size='8sp',
            size_hint_y=0.1,
            on_press=lambda x: self.add_item_to_combat(item)
        )
        
        # Add all elements to container
        item_container.add_widget(name_label)
        item_container.add_widget(desc_label)
        item_container.add_widget(type_label)
        item_container.add_widget(use_button)
        item_container.add_widget(add_to_combat_button)
        
        # Add container to grid
        self.items_grid.add_widget(item_container)
    
    def create_empty_slot(self):
        """
        Create Empty Slot Method
        ========================
        
        This method creates an empty slot widget for the inventory grid.
        """
        
        # Create empty slot container
        empty_container = BoxLayout(orientation='vertical', size_hint_y=None, height=120)
        
        # Empty slot label
        empty_label = Label(
            text='[EMPTY]',
            font_size='12sp',
            size_hint_y=1.0,
            color=(0.5, 0.5, 0.5, 1.0)  # Gray color
        )
        
        empty_container.add_widget(empty_label)
        
        # Add to grid
        self.items_grid.add_widget(empty_container)
    
    def use_item(self, item):
        """
        Use Item Method
        ===============
        
        This method uses an item from the inventory.
        
        Parameters:
        - item: The Item object to use
        """
        
        if not self.player:
            return
        
        # Use the item
        result = self.player.use_item(item.item_id)
        
        # Show result message
        if result["success"]:
            print(f"✅ {result['message']}")  # Success message
        else:
            print(f"❌ {result['message']}")  # Error message
        
        # Update display
        self.update_inventory_display()
    
    def use_selected_item(self, instance):
        """
        Use Selected Item Method
        ========================
        
        This method handles the use selected item button press.
        For now, it's a placeholder for future selection functionality.
        
        Parameters:
        - instance: The button instance
        """
        
        print("🔧 Use selected item functionality not yet implemented")
    
    def drop_selected_item(self, instance):
        """
        Drop Selected Item Method
        =========================
        
        This method handles the drop selected item button press.
        For now, it's a placeholder for future selection functionality.
        
        Parameters:
        - instance: The button instance
        """
        
        print("🔧 Drop selected item functionality not yet implemented")
    
    def add_item_to_combat(self, item):
        """
        Add Item To Combat Method
        =========================
        
        This method adds an item to the player's combat items.
        
        Parameters:
        - item: The Item object to add to combat
        """
        
        if not self.player:
            return
        
        # Add to combat items
        if self.player.add_combat_item(item.item_id):
            # Update displays
            self.update_combat_items_display()
            self.update_inventory_display()
    
    def add_to_combat(self, instance):
        """
        Add To Combat Method
        ====================
        
        This method adds the currently selected item to combat items.
        For now, it's a placeholder for future selection functionality.
        
        Parameters:
        - instance: The button instance
        """
        
        print("🔧 Add to combat functionality not yet implemented")
    
    def update_combat_items_display(self):
        """
        Update Combat Items Display Method
        ==================================
        
        This method updates the combat items display section.
        """
        
        if not self.player:
            return
        
        # Clear existing combat items display
        self.combat_items_layout.clear_widgets()
        
        # Get current combat items
        combat_items = self.player.get_combat_items()
        
        # Update title
        self.combat_title.text = f'Combat Items ({len(combat_items)}/3)'
        
        # Display combat items
        for item_id in combat_items:
            # Find the item in inventory to get its name
            item_name = item_id  # Default to item_id if not found
            for item in self.player.inventory.items:
                if item.item_id == item_id:
                    item_name = item.name
                    break
            
            # Create combat item widget
            item_widget = BoxLayout(orientation='vertical', size_hint_x=0.33)
            
            # Item name
            name_label = Label(
                text=item_name,
                font_size='10sp',
                size_hint_y=0.7
            )
            
            # Remove button
            remove_button = Button(
                text='[REMOVE]',
                font_size='8sp',
                size_hint_y=0.3,
                on_press=lambda x, item=item_id: self.remove_from_combat(item)
            )
            
            item_widget.add_widget(name_label)
            item_widget.add_widget(remove_button)
            self.combat_items_layout.add_widget(item_widget)
        
        # Add empty slots if less than 3 items
        empty_slots = 3 - len(combat_items)
        for _ in range(empty_slots):
            empty_widget = Label(
                text='[EMPTY]',
                font_size='10sp',
                color=(0.5, 0.5, 0.5, 1.0)
            )
            self.combat_items_layout.add_widget(empty_widget)
    
    def remove_from_combat(self, item_id):
        """
        Remove From Combat Method
        =========================
        
        This method removes an item from combat items.
        
        Parameters:
        - item_id: ID of the item to remove from combat
        """
        
        if not self.player:
            return
        
        # Remove from combat items
        if self.player.remove_combat_item(item_id):
            # Update displays
            self.update_combat_items_display()
            self.update_inventory_display()
    
    def go_back(self, instance):
        """
        Go Back Method
        ==============
        
        This method returns to the game screen.
        
        Parameters:
        - instance: The button instance
        """
        
        # Switch to the game screen
        self.manager.current = 'game_screen'


class HelpScreen(Screen):
    """
    Help Screen Class
    =================
    
    This class represents the help screen that provides tutorial information
    about the Evolution Grid and Combat Abilities.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(HelpScreen, self).__init__(**kwargs)
        
        # Create the main layout
        self.create_help_layout()
    
    def create_help_layout(self):
        """Create the help screen layout with tutorial information"""
        # Main vertical layout
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10))
        
        # Title section
        title_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60))
        
        # Help title
        title_label = Label(
            text='❓ HELP & TUTORIAL',
            font_size='28sp',
            size_hint_x=0.7
        )
        
        # Back button
        back_button = Button(
            text='← Back',
            size_hint_x=0.3,
            background_color=(0.8, 0.2, 0.2, 1.0)
        )
        back_button.bind(on_press=self.go_back)
        
        title_layout.add_widget(title_label)
        title_layout.add_widget(back_button)
        main_layout.add_widget(title_layout)
        
        # Create scrollable content
        scroll_view = ScrollView(size_hint=(1, 1))
        content_layout = BoxLayout(orientation='vertical', spacing=dp(15), size_hint_y=None)
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Getting Started Section
        getting_started_section = self.create_getting_started_section()
        content_layout.add_widget(getting_started_section)
        
        # Evolution Grid Section
        evolution_section = self.create_evolution_help_section()
        content_layout.add_widget(evolution_section)
        
        # Combat Abilities Section
        combat_section = self.create_combat_help_section()
        content_layout.add_widget(combat_section)
        
        # General Gameplay Section
        gameplay_section = self.create_gameplay_help_section()
        content_layout.add_widget(gameplay_section)
        
        # Troubleshooting Section
        troubleshooting_section = self.create_troubleshooting_section()
        content_layout.add_widget(troubleshooting_section)
        
        scroll_view.add_widget(content_layout)
        main_layout.add_widget(scroll_view)
        
        self.add_widget(main_layout)
    
    def create_evolution_help_section(self):
        """Create the Evolution Grid help section"""
        section = ColoredBoxLayout(
            orientation='vertical',
            background_color=(0.2, 0.3, 0.5, 0.8),
            padding=dp(15),
            spacing=dp(10)
        )
        
        # Section title
        title = Label(
            text='🧬 EVOLUTION GRID',
            font_size='20sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        section.add_widget(title)
        
        # Evolution Grid explanation
        content = Label(
            text=(
                'The Evolution Grid is your path to power!\n\n'
                '• Unlock tiles using Evolution Points\n'
                '• Each tile grants abilities or stat bonuses\n'
                '• Connected tiles unlock new possibilities\n'
                '• Plan your path carefully - respec costs points\n\n'
                'How to use:\n'
                '1. Go to Character Page → Evolution Grid\n'
                '2. Click on available tiles to unlock\n'
                '3. Equip abilities from unlocked tiles\n'
                '4. Use abilities in combat for special effects\n\n'
                'Tips:\n'
                '• Focus on one path for powerful abilities\n'
                '• Some tiles require specific prerequisites\n'
                '• Abilities can be toggled on/off in Character Page'
            ),
            font_size='14sp',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(300),
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        section.add_widget(content)
        
        return section
    
    def create_combat_help_section(self):
        """Create the Combat Abilities help section"""
        section = ColoredBoxLayout(
            orientation='vertical',
            background_color=(0.5, 0.2, 0.3, 0.8),
            padding=dp(15),
            spacing=dp(10)
        )
        
        # Section title
        title = Label(
            text='⚔️ COMBAT ABILITIES',
            font_size='20sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        section.add_widget(title)
        
        # Combat explanation
        content = Label(
            text=(
                'Master the art of demonic combat!\n\n'
                'Basic Actions:\n'
                '• Attack: Deal damage to enemies\n'
                '• Defend: Reduce incoming damage\n'
                '• Use Items: Consume items for effects\n\n'
                'Special Abilities:\n'
                '• Unlock from Evolution Grid\n'
                '• Cost mana to use\n'
                '• Have cooldown periods\n'
                '• Can target single or multiple enemies\n\n'
                'Combat Tips:\n'
                '• Target weak enemies first\n'
                '• Use abilities strategically\n'
                '• Keep health potions ready\n'
                '• Minions can help in battle\n\n'
                'Status Effects:\n'
                '• Items can apply various status effects\n'
                '• Some abilities have special effects\n'
                '• Watch for enemy status effects'
            ),
            font_size='14sp',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(350),
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        section.add_widget(content)
        
        return section
    
    def create_getting_started_section(self):
        """Create the getting started help section"""
        section = ColoredBoxLayout(
            orientation='vertical',
            background_color=(0.5, 0.3, 0.5, 0.8),
            padding=dp(15),
            spacing=dp(10)
        )
        
        # Section title
        title = Label(
            text='🚀 GETTING STARTED',
            font_size='20sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        section.add_widget(title)
        
        # Getting started guide
        content = Label(
            text=(
                'Welcome to Demonling RPG! Here\'s how to begin:\n\n'
                '1. 🎯 Complete the Tutorial:\n'
                '   • Start with "New Game" from the main menu\n'
                '   • Follow the 3-part tutorial to learn basics\n'
                '   • Tutorial quests are free and give good rewards\n\n'
                '2. 🏃‍♂️ Your First Steps:\n'
                '   • Try "Forest Critters" quests (easy difficulty)\n'
                '   • Manage your energy - it regenerates over time\n'
                '   • Save your progress regularly\n\n'
                '3. 🎮 Key Screens:\n'
                '   • Quest Board: Access available quests\n'
                '   • Character Page: View stats and manage abilities\n'
                '   • Inventory: Manage items and combat loadout\n'
                '   • Shop: Purchase items with gold\n\n'
                '4. ⚔️ Combat Basics:\n'
                '   • Use "Attack" for basic damage\n'
                '   • Equip abilities in Character Page\n'
                '   • Use items for special effects\n'
                '   • Target specific enemies in multi-enemy battles\n\n'
                '5. 🧬 Evolution System:\n'
                '   • Spend evolution points to unlock abilities\n'
                '   • Plan your path - respec costs points\n'
                '   • Focus on one path for powerful abilities'
            ),
            font_size='14sp',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(450),
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        section.add_widget(content)
        
        return section

    def create_troubleshooting_section(self):
        """Create the troubleshooting help section"""
        section = ColoredBoxLayout(
            orientation='vertical',
            background_color=(0.5, 0.2, 0.2, 0.8),
            padding=dp(15),
            spacing=dp(10)
        )
        
        # Section title
        title = Label(
            text='🔧 TROUBLESHOOTING',
            font_size='20sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        section.add_widget(title)
        
        # Troubleshooting guide
        content = Label(
            text=(
                'Common Issues and Solutions:\n\n'
                '❓ Can\'t start quests?\n'
                '• Check your energy level\n'
                '• Make sure you have enough energy for the quest\n'
                '• Energy regenerates over time\n\n'
                '❓ Abilities not working?\n'
                '• Check if you have enough mana\n'
                '• Make sure abilities are equipped in Character Page\n'
                '• Some abilities have cooldowns\n\n'
                '❓ Game not saving?\n'
                '• Use the "Manual Save" button\n'
                '• Check if the data folder exists\n'
                '• Restart the game and try again\n\n'
                '❓ Combat issues?\n'
                '• Make sure to target enemies in multi-enemy battles\n'
                '• Check if your minions are equipped\n'
                '• Use items for status effects\n\n'
                '❓ Performance problems?\n'
                '• Close other applications\n'
                '• Restart the game\n'
                '• Check your system requirements\n\n'
                'For more help, check the BETA_TESTING_GUIDE.md file!'
            ),
            font_size='14sp',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(400),
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        section.add_widget(content)
        
        return section

    def create_gameplay_help_section(self):
        """Create the general gameplay help section"""
        section = ColoredBoxLayout(
            orientation='vertical',
            background_color=(0.3, 0.5, 0.2, 0.8),
            padding=dp(15),
            spacing=dp(10)
        )
        
        # Section title
        title = Label(
            text='🎮 GENERAL GAMEPLAY',
            font_size='20sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        section.add_widget(title)
        
        # Gameplay explanation
        content = Label(
            text=(
                'Your journey to become a Demon Queen!\n\n'
                'Core Systems:\n'
                '• Energy: Required for quests (regenerates over time)\n'
                '• Experience: Gain levels and evolution points\n'
                '• Gold: Buy items and equipment\n'
                '• Soul Shards: Special currency for powerful items\n\n'
                'Progression:\n'
                '• Complete quests to gain experience\n'
                '• Unlock new quest chains as you level up\n'
                '• Collect items and equipment\n'
                '• Recruit minions to aid in battle\n\n'
                'Tips for Success:\n'
                '• Start with tutorial quests\n'
                '• Manage your energy wisely\n'
                '• Save frequently\n'
                '• Experiment with different builds\n'
                '• Don\'t forget to use items in combat!'
            ),
            font_size='14sp',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(300),
            text_size=(None, None),
            halign='left',
            valign='top'
        )
        section.add_widget(content)
        
        return section
    
    def go_back(self, instance):
        """Return to the main game screen"""
        self.manager.current = 'game_screen'


class DemonlingApp(App):
    """
    Demonling App Class
    ===================
    
    This is the main application class that inherits from Kivy's App class.
    It serves as the entry point for our game and manages the overall application.
    """
    
    def build(self):
        """
        Build Method
        ============
        
        This method is called by Kivy when the application starts.
        It should return the root widget of the application.
        In our case, it returns a ScreenManager that handles different screens.
        
        Returns:
        - ScreenManager: The root widget containing all game screens
        """
        
        # Set the window title that appears in the title bar
        self.title = 'Demonling RPG'
        
        # Set the window size for desktop testing (will be fullscreen on mobile)
        # This is useful for development and testing on desktop
        Window.size = (400, 600)  # Width: 400px, Height: 600px
        
        # Create a ScreenManager to handle different screens
        # ScreenManager allows us to switch between different screens (menu, game, etc.)
        screen_manager = ScreenManager()
        
        # Create the main menu screen
        # This is the first screen players will see
        main_menu = MainMenuScreen(name='main_menu')
        
        # Create the game screen
        # This is where the actual gameplay will happen
        game_screen = GameScreen(name='game_screen')
        
        # Create the combat screen
        # This will be used for combat encounters
        combat_screen = CombatScreen(name='combat_screen')

        # Create the evolution grid screen
        evolution_grid_screen = EvolutionGridScreen(name='evolution_grid_screen')
        
        # Create the character page screen
        character_page_screen = CharacterPageScreen(name='character_page_screen')
        
        # Create the quest screen
        quest_screen = QuestScreen(name='quest_screen')
        
        # Create the inventory screen
        inventory_screen = InventoryScreen(name='inventory_screen')
        
        # Create the shop screen
        shop_screen = ShopScreen(name='shop_screen')
        
        # Create the minion screen
        minion_screen = MinionScreen(name='minion_screen')
        
        # Create the help screen
        help_screen = HelpScreen(name='help_screen')
        
        # Add all screens to the screen manager
        # The first screen added becomes the default/starting screen
        screen_manager.add_widget(main_menu)
        screen_manager.add_widget(game_screen)
        screen_manager.add_widget(combat_screen)
        screen_manager.add_widget(evolution_grid_screen)
        screen_manager.add_widget(character_page_screen)
        screen_manager.add_widget(quest_screen)
        screen_manager.add_widget(inventory_screen)
        screen_manager.add_widget(shop_screen)
        screen_manager.add_widget(minion_screen)
        screen_manager.add_widget(help_screen)
        
        return screen_manager
    
    def on_start(self):
        """
        On Start Method
        ===============
        
        This method is called when the application starts.
        It's a good place to initialize game data, load resources, etc.
        """
        print("Demonling RPG Game Started!")  # Debug print to console
        print("Welcome to the world of Demonling!")  # Welcome message
    
    def on_stop(self):
        """
        On Stop Method
        ==============
        
        This method is called when the application is about to stop.
        It's a good place to save game data, clean up resources, etc.
        """
        print("Saving game data...")  # Debug print to console
        print("Thank you for playing Demonling!")  # Goodbye message


class MinionScreen(Screen):
    """
    Minion Screen Class
    ===================
    
    This class represents the minion management screen where players can view,
    equip, and manage their recruited minions.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(MinionScreen, self).__init__(**kwargs)
        
        # Store reference to the player
        self.player = None
        
        # Create the main layout
        self.create_minion_layout()
    
    def create_minion_layout(self):
        """
        Create Minion Layout Method
        ===========================
        
        This method creates the main layout for the minion management screen.
        """
        
        # Create main vertical layout
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Create title section
        title_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=60)
        
        # Minion title
        title_label = Label(
            text='👥 MINION MANAGEMENT',
            font_size='28sp',
            size_hint_x=0.7
        )
        
        # Back button
        back_button = Button(
            text='← Back',
            size_hint_x=0.3,
            background_color=(0.8, 0.2, 0.2, 1.0)
        )
        back_button.bind(on_press=self.go_back)
        
        title_layout.add_widget(title_label)
        title_layout.add_widget(back_button)
        
        # Create minion slots info
        self.slots_label = Label(
            text='⚔️ Equipped: 0/2 | 🛡️ Available: 0',
            font_size='18sp',
            size_hint_y=None,
            height=40
        )
        
        # Create equipped minions section
        equipped_label = Label(
            text='⚔️ EQUIPPED MINIONS:',
            font_size='20sp',
            size_hint_y=None,
            height=40,
            color=(0.2, 0.8, 0.2, 1.0)
        )
        
        # Create equipped minions container
        self.equipped_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=120,
            spacing=10
        )
        
        # Create available minions section
        available_label = Label(
            text='🛡️ AVAILABLE MINIONS:',
            font_size='20sp',
            size_hint_y=None,
            height=40,
            color=(0.8, 0.8, 0.2, 1.0)
        )
        
        # Create scrollable available minions container
        self.available_container = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None
        )
        self.available_container.bind(minimum_height=self.available_container.setter('height'))
        
        # Create scroll view for available minions
        scroll_view = ScrollView(size_hint=(1, 1))
        scroll_view.add_widget(self.available_container)
        
        # Add all widgets to main layout
        main_layout.add_widget(title_layout)
        main_layout.add_widget(self.slots_label)
        main_layout.add_widget(equipped_label)
        main_layout.add_widget(self.equipped_container)
        main_layout.add_widget(available_label)
        main_layout.add_widget(scroll_view)
        
        # Set the main layout as the screen's widget
        self.add_widget(main_layout)
    
    def set_player(self, player):
        """
        Set Player Method
        =================
        
        This method sets the player reference and updates the display.
        
        Parameters:
        - player: The player object
        """
        self.player = player
        self.update_minion_display()
    
    def update_minion_display(self):
        """
        Update Minion Display Method
        ============================
        
        This method updates the minion display with current player data.
        """
        if not self.player:
            return
        
        # Clear existing widgets
        self.equipped_container.clear_widgets()
        self.available_container.clear_widgets()
        
        # Get minion data
        all_minions = self.player.get_all_minions()
        equipped_minions = self.player.get_equipped_minions()
        
        # Update slots info
        equipped_count = len(equipped_minions)
        total_count = len(all_minions)
        self.slots_label.text = f'⚔️ Equipped: {equipped_count}/{self.player.max_minion_slots} | 🛡️ Available: {total_count}'
        
        # Display equipped minions
        for minion in equipped_minions:
            minion_widget = self.create_minion_widget(minion, is_equipped=True)
            self.equipped_container.add_widget(minion_widget)
        
        # Add empty slots for unequipped minions
        empty_slots = self.player.max_minion_slots - len(equipped_minions)
        for i in range(empty_slots):
            empty_widget = self.create_empty_slot()
            self.equipped_container.add_widget(empty_widget)
        
        # Display available minions
        for minion in all_minions:
            if not minion["is_equipped"]:
                minion_widget = self.create_minion_widget(minion, is_equipped=False)
                self.available_container.add_widget(minion_widget)
        
        # Add message if no minions
        if not all_minions:
            no_minions_label = Label(
                text='No minions recruited yet.\nComplete quests to recruit minions!',
                font_size='16sp',
                size_hint_y=None,
                height=80,
                color=(0.6, 0.6, 0.6, 1.0)
            )
            self.available_container.add_widget(no_minions_label)
    
    def create_minion_widget(self, minion, is_equipped=False):
        """
        Create Minion Widget Method
        ===========================
        
        This method creates a widget for displaying a minion.
        
        Parameters:
        - minion: The minion data dictionary
        - is_equipped: Whether the minion is currently equipped
        
        Returns:
        - Widget: The minion widget
        """
        # Set background color based on status
        if not minion["is_alive"]:
            bg_color = (0.3, 0.1, 0.1, 0.8)  # Dark red for dead
        elif is_equipped:
            bg_color = (0.1, 0.4, 0.1, 0.8)  # Dark green for equipped
        else:
            bg_color = (0.4, 0.4, 0.1, 0.8)  # Dark yellow for available
        
        # Create main container using ColoredBoxLayout for proper background handling
        container = ColoredBoxLayout(
            orientation='vertical', 
            size_hint_y=None, 
            height=140,  # Increased height for more information
            padding=5,
            background_color=bg_color
        )
        
        # Minion name and status - make the name more prominent
        status_icon = "🟢" if minion["is_alive"] else "🔴"
        name_text = f'{status_icon} {minion["name"]} (Lv.{minion["level"]})'
        
        name_label = Label(
            text=name_text,
            font_size='18sp',  # Increased font size for better visibility
            size_hint_y=0.3,
            bold=True,
            color=(1, 1, 1, 1)  # White text for better contrast
        )
        
        # Minion stats
        stats_text = f'HP: {minion["current_hp"]}/{minion["max_hp"]} | ATK: {minion["attack"]} | DEF: {minion["defense"]}'
        stats_label = Label(
            text=stats_text,
            font_size='14sp',
            size_hint_y=0.25,
            color=(1, 1, 1, 1)  # White text for better contrast
        )
        
        # Experience and combat info
        xp_percentage = (minion["experience"] / minion["experience_to_next"]) * 100
        combat_info_text = f'XP: {minion["experience"]}/{minion["experience_to_next"]} ({xp_percentage:.0f}%)'
        if minion.get("combats_participated", 0) > 0:
            combat_info_text += f' | Battles: {minion["combats_participated"]}'
        if minion.get("enemies_defeated", 0) > 0:
            combat_info_text += f' | Kills: {minion["enemies_defeated"]}'
        
        combat_info_label = Label(
            text=combat_info_text,
            font_size='12sp',
            size_hint_y=0.2,
            color=(0.9, 0.9, 0.9, 1)  # Light gray text
        )
        
        # Abilities info and selection
        abilities_text = ""
        if minion.get("abilities") and len(minion["abilities"]) > 0:
            current_ability = minion.get("combat_ability", "None")
            abilities_text = f'Abilities: {", ".join(minion["abilities"])}\nCombat Ability: {current_ability}'
        else:
            abilities_text = "No special abilities"
        
        abilities_label = Label(
            text=abilities_text,
            font_size='11sp',
            size_hint_y=0.2,
            color=(0.8, 0.8, 1, 1)  # Light blue text for abilities
        )
        
        # Action button
        if is_equipped:
            button_text = "🛡️ Unequip"
            button_color = (0.8, 0.2, 0.2, 1.0)  # Red
            action = lambda x, m=minion: self.unequip_minion(m["id"])
        else:
            button_text = "⚔️ Equip"
            button_color = (0.2, 0.8, 0.2, 1.0)  # Green
            action = lambda x, m=minion: self.equip_minion(m["id"])
        
        action_button = Button(
            text=button_text,
            size_hint_y=0.1,
            background_color=button_color
        )
        action_button.bind(on_press=action)
        
        # Add widgets to container
        container.add_widget(name_label)
        container.add_widget(stats_label)
        container.add_widget(combat_info_label)
        container.add_widget(abilities_label)
        
        # Add ability selection buttons if minion has abilities
        if minion.get("abilities") and len(minion["abilities"]) > 0:
            ability_layout = BoxLayout(
                orientation='horizontal',
                size_hint_y=0.15,
                spacing=2
            )
            
            # Add "None" option
            none_button = Button(
                text="None",
                size_hint_x=0.25,
                background_color=(0.5, 0.5, 0.5, 1)
            )
            none_button.bind(on_press=lambda x, m=minion: self.select_minion_ability(m["id"], None))
            ability_layout.add_widget(none_button)
            
            # Add ability buttons
            for ability in minion["abilities"]:
                is_selected = minion.get("combat_ability") == ability
                button_color = (0.2, 0.8, 0.2, 1) if is_selected else (0.6, 0.6, 0.6, 1)
                
                ability_button = Button(
                    text=ability,
                    size_hint_x=0.25,
                    background_color=button_color
                )
                ability_button.bind(on_press=lambda x, m=minion, a=ability: self.select_minion_ability(m["id"], a))
                ability_layout.add_widget(ability_button)
            
            container.add_widget(ability_layout)
        
        container.add_widget(action_button)
        
        return container
    
    def create_empty_slot(self):
        """
        Create Empty Slot Method
        ========================
        
        This method creates an empty slot widget for unequipped minion slots.
        
        Returns:
        - Widget: The empty slot widget
        """
        # Create main container using ColoredBoxLayout for proper background handling
        container = ColoredBoxLayout(
            orientation='vertical', 
            size_hint_y=None, 
            height=100, 
            padding=5,
            background_color=(0.3, 0.3, 0.3, 0.3)  # Gray
        )
        
        # Empty slot label
        empty_label = Label(
            text='[EMPTY SLOT]',
            font_size='16sp',
            color=(0.6, 0.6, 0.6, 1.0)
        )
        
        container.add_widget(empty_label)
        return container
    
    def _update_rect(self, instance, value):
        """
        Update Rectangle Method
        =======================
        
        This method updates the background rectangle when the widget size changes.
        """
        instance.canvas.clear()
        with instance.canvas:
            Color(0.2, 0.8, 0.2, 0.3)
            Rectangle(pos=instance.pos, size=instance.size)
    
    def equip_minion(self, minion_id):
        """
        Equip Minion Method
        ===================
        
        This method equips a minion for combat.
        
        Parameters:
        - minion_id: The ID of the minion to equip
        """
        if self.player.equip_minion(minion_id):
            self.update_minion_display()
    
    def unequip_minion(self, minion_id):
        """
        Unequip Minion Method
        =====================
        
        This method unequips a minion from combat.
        
        Parameters:
        - minion_id: The ID of the minion to unequip
        """
        if self.player.unequip_minion(minion_id):
            self.update_minion_display()
    
    def go_back(self, instance):
        """
        Go Back Method
        ==============
        
        This method returns to the game screen.
        
        Parameters:
        - instance: The button instance that triggered this method
        """
        # Switch to the game screen
        self.manager.current = 'game_screen'
    
    def select_minion_ability(self, minion_id, ability_name):
        """
        Select Minion Ability Method
        ===========================
        
        This method sets which ability a minion will use in combat.
        
        Parameters:
        - minion_id: The ID of the minion
        - ability_name: The name of the ability (or None for no ability)
        """
        if self.player:
            if ability_name is None:
                # Clear the combat ability
                minion = self.player.get_minion_by_id(minion_id)
                if minion:
                    minion["combat_ability"] = None
                    print(f"🎯 Minion {minion['name']} will use basic attacks in combat!")
            else:
                # Set the combat ability
                success = self.player.set_minion_combat_ability(minion_id, ability_name)
                if success:
                    # Update the display to show the change
                    self.update_minion_display()


class ShopScreen(Screen):
    """
    Shop Screen Class
    ================
    
    This class represents the item shop screen where players can purchase
    consumable items and other goods using their gold.
    """
    
    def __init__(self, **kwargs):
        # Call the parent class constructor first
        super(ShopScreen, self).__init__(**kwargs)
        
        # Store reference to the player
        self.player = None
        
        # Create the main layout
        self.create_shop_layout()
    
    def create_shop_layout(self):
        """
        Create Shop Layout Method
        =========================
        
        This method creates the main layout for the shop screen.
        """
        
        # Create main vertical layout
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Create title section
        title_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=60)
        
        # Shop title
        title_label = Label(
            text='🏪 ITEM SHOP',
            font_size='32sp',
            size_hint_x=0.7
        )
        
        # Back button
        back_button = Button(
            text='← Back',
            size_hint_x=0.3,
            background_color=(0.8, 0.2, 0.2, 1.0)
        )
        back_button.bind(on_press=self.go_back)
        
        title_layout.add_widget(title_label)
        title_layout.add_widget(back_button)
        
        # Create player gold display
        self.gold_label = Label(
            text='💰 Gold: 0',
            font_size='20sp',
            size_hint_y=None,
            height=40
        )
        
        # Create shop items section
        items_label = Label(
            text='Available Items:',
            font_size='24sp',
            size_hint_y=None,
            height=40
        )
        
        # Create scrollable items container
        self.items_container = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None
        )
        self.items_container.bind(minimum_height=self.items_container.setter('height'))
        
        # Create scroll view for items
        scroll_view = ScrollView(size_hint=(1, 1))
        scroll_view.add_widget(self.items_container)
        
        # Add all widgets to main layout
        main_layout.add_widget(title_layout)
        main_layout.add_widget(self.gold_label)
        main_layout.add_widget(items_label)
        main_layout.add_widget(scroll_view)
        
        # Set the main layout as the screen's widget
        self.add_widget(main_layout)
    
    def set_player(self, player):
        """
        Set Player Method
        =================
        
        This method sets the player reference and updates the display.
        
        Parameters:
        - player: The player object
        """
        
        self.player = player
        self.update_shop_display()
    
    def update_shop_display(self):
        """
        Update Shop Display Method
        ==========================
        
        This method updates the shop display with current player gold and available items.
        """
        
        if not self.player:
            return
        
        # Update gold display
        self.gold_label.text = f'💰 Gold: {self.player.gold}'
        
        # Clear existing items
        self.items_container.clear_widgets()
        
        # Load item configurations
        try:
            config_path = os.path.join(os.path.dirname(__file__), "data", "game_config.json")
            with open(config_path, 'r', encoding='utf-8') as file:
                config = json.load(file)
            
            items_config = config.get("items", {})
            
            # Create shop items (only show consumable items for now)
            for item_id, item_data in items_config.items():
                if item_data.get("type") == "consumable":
                    item_widget = self.create_shop_item_widget(item_id, item_data)
                    self.items_container.add_widget(item_widget)
        
        except Exception as e:
            print(f"❌ Error loading shop items: {e}")
    
    def create_shop_item_widget(self, item_id, item_data):
        """
        Create Shop Item Widget Method
        ===============================
        
        This method creates a widget for a shop item.
        
        Parameters:
        - item_id: The item's ID
        - item_data: The item's configuration data
        
        Returns:
        - BoxLayout: The item widget
        """
        
        # Create item container
        item_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=80,
            padding=10
        )
        
        # Add colored background
        with item_layout.canvas.before:
            Color(0.2, 0.2, 0.2, 1.0)
            item_rect = Rectangle(pos=item_layout.pos, size=item_layout.size)
        
        # Bind the rect update to this specific item
        def update_rect(instance, value):
            item_rect.pos = instance.pos
            item_rect.size = instance.size
        
        item_layout.bind(pos=update_rect, size=update_rect)
        
        # Item info section
        info_layout = BoxLayout(orientation='vertical', size_hint_x=0.7)
        
        # Item name
        name_label = Label(
            text=item_data["name"],
            font_size='18sp',
            size_hint_y=None,
            height=30
        )
        
        # Item description
        desc_label = Label(
            text=item_data["description"],
            font_size='14sp',
            size_hint_y=None,
            height=25
        )
        
        # Item price
        price_label = Label(
            text=f'💰 {item_data["price"]} Gold',
            font_size='16sp',
            size_hint_y=None,
            height=25
        )
        
        info_layout.add_widget(name_label)
        info_layout.add_widget(desc_label)
        info_layout.add_widget(price_label)
        
        # Buy button section
        button_layout = BoxLayout(orientation='vertical', size_hint_x=0.3)
        
        # Buy button
        buy_button = Button(
            text='Buy',
            size_hint_y=None,
            height=60,
            background_color=(0.2, 0.8, 0.2, 1.0)
        )
        buy_button.bind(on_press=lambda instance: self.buy_item(item_id, item_data))
        
        button_layout.add_widget(buy_button)
        
        # Add layouts to item container
        item_layout.add_widget(info_layout)
        item_layout.add_widget(button_layout)
        
        return item_layout
    
    def buy_item(self, item_id, item_data):
        """
        Buy Item Method
        ===============
        
        This method handles purchasing an item from the shop.
        
        Parameters:
        - item_id: The item's ID
        - item_data: The item's configuration data
        """
        
        if not self.player:
            return
        
        price = item_data["price"]
        
        # Check if player has enough gold
        if self.player.gold < price:
            print(f"❌ Not enough gold! Need {price}, have {self.player.gold}")
            return
        
        # Check if inventory has space
        inventory_space = self.player.inventory.get_inventory_space()
        if inventory_space["available_slots"] <= 0:
            print("❌ Inventory is full!")
            return
        
        # Purchase the item
        self.player.gold -= price
        success = self.player.inventory.add_item(item_id, 1)
        
        if success:
            print(f"✅ Purchased {item_data['name']} for {price} gold!")
            print(f"💰 Remaining gold: {self.player.gold}")
            
            # Update the display
            self.update_shop_display()
        else:
            # Refund the gold if adding to inventory failed
            self.player.gold += price
            print(f"❌ Failed to add {item_data['name']} to inventory!")
    
    def go_back(self, instance):
        """
        Go Back Method
        ==============
        
        This method returns to the main game screen.
        
        Parameters:
        - instance: The button instance
        """
        
        # Switch to the main game screen
        self.manager.current = 'game_screen'


# Main execution block
# This code only runs if this file is executed directly (not imported)
if __name__ == '__main__':
    """
    Main Execution Block
    ===================
    
    This block contains the code that runs when the script is executed directly.
    It creates and runs the DemonlingApp.
    """
    
    print("Initializing Demonling RPG Game...")  # Debug print to console
    
    # Create an instance of our game application
    app = DemonlingApp()
    
    # Start the application
    # This will call the build() method and start the game loop
    app.run() 