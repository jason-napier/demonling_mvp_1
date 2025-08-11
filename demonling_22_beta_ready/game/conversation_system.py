# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Conversation System
========================================

This module handles animated conversation screens for quest introductions,
story moments, and character interactions.

Author: Beginner Developer
Date: 2025
"""

from kivy.uix.modalview import ModalView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle
from kivy.clock import Clock
from kivy.properties import StringProperty, NumericProperty
from kivy.animation import Animation

import json
import os


class ConversationOverlay(ModalView):
    """
    Conversation Overlay Class
    =========================
    
    This class creates animated conversation overlays for story moments
    and character introductions.
    """
    
    def __init__(self, conversation_data, **kwargs):
        super(ConversationOverlay, self).__init__(**kwargs)
        self.conversation_data = conversation_data
        self.background_color = [0, 0, 0, 0.9]  # Dark background
        self.size_hint = (0.95, 0.9)
        self.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
        
        # Animation properties
        self.current_message_index = 0
        self.current_char_index = 0
        self.is_typing = False
        self.typing_speed = 0.05  # seconds per character
        
        self.create_conversation_content()
        self.start_conversation()
    
    def create_conversation_content(self):
        """Create the conversation content layout"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10))
        
        # Character section (top)
        character_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(250))
        
        # Character image (center)
        self.character_image_widget = Image(
            source="",
            size_hint=(None, None),
            size=(dp(200), dp(200)),
            pos_hint={'center_x': 0.5},
            opacity=0  # Start transparent
        )
        character_layout.add_widget(self.character_image_widget)
        
        # Character name and title (below image)
        character_info_layout = BoxLayout(orientation='vertical', spacing=dp(5))
        
        self.character_name_label = Label(
            text="",
            font_size='24sp',
            bold=True,
            color=[1, 1, 1, 1],
            size_hint_y=None,
            height=dp(40)
        )
        character_info_layout.add_widget(self.character_name_label)
        
        self.character_title_label = Label(
            text="",
            font_size='16sp',
            color=[0.8, 0.8, 0.8, 1],
            size_hint_y=None,
            height=dp(30)
        )
        character_info_layout.add_widget(self.character_title_label)
        
        character_layout.add_widget(character_info_layout)
        main_layout.add_widget(character_layout)
        
        # Dialogue section (middle)
        dialogue_layout = BoxLayout(orientation='vertical', spacing=dp(10))
        
        # Dialogue box
        self.dialogue_label = Label(
            text="",
            font_size='18sp',
            color=[1, 1, 1, 1],
            text_size=(self.width - dp(40), None),
            size_hint_y=None,
            height=dp(200),  # Increased height for more text
            halign='left',
            valign='top',
            padding=[dp(15), dp(15)]
        )
        self.dialogue_label.bind(width=lambda *x: self.dialogue_label.setter('text_size')(self.dialogue_label, (self.dialogue_label.width - dp(30), None)))
        
        # Add background to dialogue box
        with self.dialogue_label.canvas.before:
            Color(0.1, 0.1, 0.2, 0.8)  # Dark blue background
            self.dialogue_bg = Rectangle(pos=self.dialogue_label.pos, size=self.dialogue_label.size)
        
        self.dialogue_label.bind(pos=self._update_dialogue_bg, size=self._update_dialogue_bg)
        
        dialogue_layout.add_widget(self.dialogue_label)
        main_layout.add_widget(dialogue_layout)
        
        # Button section (bottom)
        button_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50), spacing=dp(10))
        
        # Skip button
        self.skip_button = Button(
            text="Skip",
            size_hint_x=0.3,
            background_color=[0.5, 0.5, 0.5, 1],
            on_press=self.skip_conversation
        )
        button_layout.add_widget(self.skip_button)
        
        # Continue button
        self.continue_button = Button(
            text="Continue",
            size_hint_x=0.7,
            background_color=[0.2, 0.8, 0.2, 1],
            on_press=self.continue_conversation
        )
        button_layout.add_widget(self.continue_button)
        
        main_layout.add_widget(button_layout)
        
        self.add_widget(main_layout)
    
    def _update_dialogue_bg(self, instance, value):
        """Update dialogue background position and size"""
        self.dialogue_bg.pos = instance.pos
        self.dialogue_bg.size = instance.size
    
    def start_conversation(self):
        """Start the conversation animation"""
        if self.conversation_data['messages']:
            self.show_current_message()
    
    def show_current_message(self):
        """Show the current message with typing animation"""
        if self.current_message_index >= len(self.conversation_data['messages']):
            self.finish_conversation()
            return
        
        message_data = self.conversation_data['messages'][self.current_message_index]
        
        # Update character info
        self.character_name_label.text = message_data.get('speaker', 'Unknown')
        self.character_title_label.text = message_data.get('title', '')
        
        # Update character image with simplified logic
        self.update_character_image(message_data)
        
        # Start typing animation
        self.current_char_index = 0
        self.is_typing = True
        self.dialogue_label.text = ""
        self.continue_button.disabled = True
        
        # Schedule typing animation
        Clock.schedule_once(self.type_next_character, self.typing_speed)
    
    def update_character_image(self, message_data):
        """
        Update Character Image Method
        =============================
        
        Simplified image loading logic with proper error handling.
        
        Parameters:
        - message_data: The current message data containing image information
        """
        # Get the character image path from the message
        character_image_path = message_data.get('character_image', '')
        
        # Handle empty/blank images (for narrator)
        if not character_image_path or character_image_path == "":
            self.character_image_widget.source = ""
            self.character_image_widget.opacity = 0  # Make transparent
            return
        
        # Check if the specific image exists
        if os.path.exists(character_image_path):
            self.character_image_widget.source = character_image_path
            self.character_image_widget.opacity = 1  # Make visible
            return
        
        # If specific image doesn't exist, try character mapping
        speaker = message_data.get('speaker', '')
        character_images = self.conversation_data.get('character_images', {})
        
        if speaker in character_images:
            mapped_image = character_images[speaker]
            
            # Handle blank images for narrator
            if not mapped_image or mapped_image == "":
                self.character_image_widget.source = ""
                self.character_image_widget.opacity = 0  # Make transparent
                return
            
            # Check if mapped image exists
            if os.path.exists(mapped_image):
                self.character_image_widget.source = mapped_image
                self.character_image_widget.opacity = 1  # Make visible
                return
        
        # Fallback: hide image if none found
        print(f"⚠️ Warning: Character image not found for speaker '{speaker}'")
        self.character_image_widget.source = ""
        self.character_image_widget.opacity = 0  # Make transparent
    
    def type_next_character(self, dt):
        """Type the next character in the current message"""
        if not self.is_typing:
            return
        
        message_data = self.conversation_data['messages'][self.current_message_index]
        message_text = message_data.get('text', '')
        
        if self.current_char_index < len(message_text):
            # Add next character
            self.dialogue_label.text = message_text[:self.current_char_index + 1]
            self.current_char_index += 1
            
            # Schedule next character
            Clock.schedule_once(self.type_next_character, self.typing_speed)
        else:
            # Finished typing this message
            self.is_typing = False
            self.continue_button.disabled = False
    
    def continue_conversation(self, instance):
        """Continue to the next message"""
        if self.is_typing:
            # Complete the current message immediately
            message_data = self.conversation_data['messages'][self.current_message_index]
            self.dialogue_label.text = message_data.get('text', '')
            self.is_typing = False
            self.continue_button.disabled = False
        else:
            # Move to next message
            self.current_message_index += 1
            self.show_current_message()
    
    def skip_conversation(self, instance):
        """Skip the entire conversation"""
        self.dismiss()
        if hasattr(self, 'on_conversation_complete'):
            self.on_conversation_complete(skip=True)
    
    def finish_conversation(self):
        """Finish the conversation"""
        self.dismiss()
        if hasattr(self, 'on_conversation_complete'):
            self.on_conversation_complete(skip=False)


class ConversationManager:
    """
    Conversation Manager Class
    =========================
    
    This class manages conversation data and displays appropriate
    conversation overlays for different story moments.
    """
    
    def __init__(self):
        self.conversation_data = self.load_conversation_data()
    
    def load_conversation_data(self):
        """
        Load Conversation Data Method
        =============================
        
        Loads conversation data from the external configuration file.
        Includes proper error handling and fallback mechanisms.
        
        Returns:
        - dict: Conversation data with character images and messages
        """
        config_path = "data/conversation_config.json"
        
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    config_data = json.load(f)
                
                # Extract character images and conversations
                character_images = config_data.get('character_images', {})
                conversations = config_data.get('conversations', {})
                
                # Add character_images to each conversation for easy access
                for conversation_id, conversation_data in conversations.items():
                    conversation_data['character_images'] = character_images
                
                print(f"✅ Loaded {len(conversations)} conversations from configuration")
                return conversations
                
            except json.JSONDecodeError as e:
                print(f"❌ Error parsing conversation config JSON: {e}")
                print("📝 Falling back to built-in conversation data...")
            except Exception as e:
                print(f"❌ Error loading conversation config: {e}")
                print("📝 Falling back to built-in conversation data...")
        else:
            print(f"⚠️ Conversation config file not found: {config_path}")
            print("📝 Falling back to built-in conversation data...")
        
        # Fallback to minimal built-in data (only if config fails)
        return self.get_fallback_conversation_data()
    
    def get_fallback_conversation_data(self):
        """
        Get Fallback Conversation Data Method
        =====================================
        
        Provides minimal fallback conversation data if the config file
        cannot be loaded. This ensures the game can still function.
        
        Returns:
        - dict: Minimal conversation data for basic functionality
        """
        character_images = {
            "Demonling": "assets/images/demongirl/demongirl_happy.png",
            "Narrator": ""
        }
        
        return {
            "welcome_to_underworld": {
                "title": "Welcome to the Underworld",
                "character_images": character_images,
                "messages": [
                    {
                        "speaker": "Demonling",
                        "title": "Future Demon Queen",
                        "text": "Welcome to Demonling RPG! Let's begin your adventure!",
                        "character_image": "assets/images/demongirl/demongirl_happy.png"
                    },
                    {
                        "speaker": "Narrator",
                        "title": "Disembodied Voice",
                        "text": "Start your journey by completing quests and gaining experience.",
                        "character_image": ""
                    }
                ]
            }
        }
    
    def show_conversation(self, conversation_id, callback=None):
        """
        Show Conversation Method
        ========================
        
        Displays a specific conversation overlay.
        
        Parameters:
        - conversation_id: The ID of the conversation to display
        - callback: Optional callback function to call when conversation completes
        
        Returns:
        - ConversationOverlay: The conversation overlay instance, or None if not found
        """
        if conversation_id not in self.conversation_data:
            print(f"⚠️ Conversation '{conversation_id}' not found!")
            print(f"📝 Available conversations: {list(self.conversation_data.keys())}")
            return None
        
        try:
            # Create conversation overlay
            conversation_data = self.conversation_data[conversation_id]
            overlay = ConversationOverlay(conversation_data)
            
            # Set up completion callback
            def on_complete(skip=False):
                if callback:
                    callback(conversation_id, skip)
            
            overlay.on_conversation_complete = on_complete
            
            # Show the overlay
            overlay.open()
            return overlay
            
        except Exception as e:
            print(f"❌ Error showing conversation '{conversation_id}': {e}")
            return None
    
    def get_available_conversations(self):
        """
        Get Available Conversations Method
        ==================================
        
        Returns a list of all available conversation IDs.
        
        Returns:
        - list: List of conversation IDs
        """
        return list(self.conversation_data.keys())
    
    def validate_conversation_data(self):
        """
        Validate Conversation Data Method
        =================================
        
        Validates that all referenced images exist and conversation data is properly formatted.
        Useful for debugging and ensuring data integrity.
        
        Returns:
        - dict: Validation results with any issues found
        """
        validation_results = {
            "valid": True,
            "issues": [],
            "missing_images": [],
            "invalid_conversations": []
        }
        
        for conversation_id, conversation_data in self.conversation_data.items():
            try:
                # Check if conversation has required fields
                if 'messages' not in conversation_data:
                    validation_results["invalid_conversations"].append(f"{conversation_id}: Missing 'messages' field")
                    validation_results["valid"] = False
                    continue
                
                # Check each message
                for i, message in enumerate(conversation_data['messages']):
                    # Check for required message fields
                    if 'speaker' not in message or 'text' not in message:
                        validation_results["invalid_conversations"].append(f"{conversation_id}: Message {i} missing required fields")
                        validation_results["valid"] = False
                        continue
                    
                    # Check if character image exists
                    character_image = message.get('character_image', '')
                    if character_image and not os.path.exists(character_image):
                        validation_results["missing_images"].append(f"{conversation_id}: Message {i} - {character_image}")
                        validation_results["valid"] = False
                
            except Exception as e:
                validation_results["issues"].append(f"{conversation_id}: {str(e)}")
                validation_results["valid"] = False
        
        return validation_results 