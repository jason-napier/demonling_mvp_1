# -*- coding: utf-8 -*-
"""
Demonling RPG Game - Tutorial System
====================================

This module handles the tutorial system for new players, providing
step-by-step guidance through the early game mechanics.

Author: Beginner Developer
Date: 2025
"""

from kivy.uix.modalview import ModalView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle
from kivy.properties import StringProperty, NumericProperty
from kivy.clock import Clock

import json
import os


class TutorialOverlay(ModalView):
    """
    Tutorial Overlay Class
    =====================
    
    This class creates modal tutorial overlays that explain game mechanics
    as they are unlocked during the early game progression.
    """
    
    def __init__(self, tutorial_data, **kwargs):
        super(TutorialOverlay, self).__init__(**kwargs)
        self.tutorial_data = tutorial_data
        self.background_color = [0, 0, 0, 0.8]  # Semi-transparent black
        self.size_hint = (0.9, 0.8)
        self.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
        
        self.create_tutorial_content()
    
    def create_tutorial_content(self):
        """Create the tutorial content layout"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        # Title section
        title_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60))
        
        # Tutorial icon (if available)
        if 'icon' in self.tutorial_data:
            if os.path.exists(self.tutorial_data['icon']):
                # Use image file
                icon = Image(
                    source=self.tutorial_data['icon'],
                    size_hint=(None, None),
                    size=(dp(50), dp(50))
                )
                title_layout.add_widget(icon)
            else:
                # Use emoji as icon
                icon_label = Label(
                    text=self.tutorial_data['icon'],
                    font_size='32sp',
                    size_hint=(None, None),
                    size=(dp(50), dp(50))
                )
                title_layout.add_widget(icon_label)
        
        # Title
        title = Label(
            text=self.tutorial_data['title'],
            font_size='24sp',
            bold=True,
            color=[1, 1, 1, 1]
        )
        title_layout.add_widget(title)
        main_layout.add_widget(title_layout)
        
        # Content section
        content_layout = BoxLayout(orientation='vertical', spacing=dp(10))
        
        # Description
        description = Label(
            text=self.tutorial_data['description'],
            font_size='16sp',
            color=[0.9, 0.9, 0.9, 1],
            text_size=(self.width - dp(40), None),
            size_hint_y=None,
            height=dp(100),
            halign='left',
            valign='top'
        )
        description.bind(width=lambda *x: description.setter('text_size')(description, (description.width, None)))
        content_layout.add_widget(description)
        
        # Key points
        if 'key_points' in self.tutorial_data:
            for point in self.tutorial_data['key_points']:
                point_label = Label(
                    text=f"• {point}",
                    font_size='14sp',
                    color=[0.8, 0.8, 1, 1],
                    text_size=(self.width - dp(40), None),
                    size_hint_y=None,
                    height=dp(30),
                    halign='left',
                    valign='middle'
                )
                point_label.bind(width=lambda *x: point_label.setter('text_size')(point_label, (point_label.width, None)))
                content_layout.add_widget(point_label)
        
        # Tips
        if 'tips' in self.tutorial_data:
            tips_label = Label(
                text="💡 Tips:",
                font_size='16sp',
                bold=True,
                color=[1, 1, 0.5, 1],
                size_hint_y=None,
                height=dp(30)
            )
            content_layout.add_widget(tips_label)
            
            for tip in self.tutorial_data['tips']:
                tip_label = Label(
                    text=f"  {tip}",
                    font_size='14sp',
                    color=[1, 1, 0.8, 1],
                    text_size=(self.width - dp(40), None),
                    size_hint_y=None,
                    height=dp(30),
                    halign='left',
                    valign='middle'
                )
                tip_label.bind(width=lambda *x: tip_label.setter('text_size')(tip_label, (tip_label.width, None)))
                content_layout.add_widget(tip_label)
        
        # Scrollable content
        scroll_view = ScrollView(size_hint=(1, 1))
        scroll_view.add_widget(content_layout)
        main_layout.add_widget(scroll_view)
        
        # Button section
        button_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50), spacing=dp(10))
        
        # Skip button (if tutorial is skippable)
        if self.tutorial_data.get('skippable', True):
            skip_button = Button(
                text="Skip Tutorial",
                size_hint_x=0.3,
                background_color=[0.5, 0.5, 0.5, 1],
                on_press=self.skip_tutorial
            )
            button_layout.add_widget(skip_button)
        
        # Continue button
        continue_button = Button(
            text="Continue",
            size_hint_x=0.7,
            background_color=[0.2, 0.8, 0.2, 1],
            on_press=self.continue_tutorial
        )
        button_layout.add_widget(continue_button)
        
        main_layout.add_widget(button_layout)
        
        self.add_widget(main_layout)
    
    def skip_tutorial(self, instance):
        """Skip the current tutorial step"""
        self.dismiss()
        # Trigger tutorial completion callback
        if hasattr(self, 'on_tutorial_complete'):
            self.on_tutorial_complete(skip=True)
    
    def continue_tutorial(self, instance):
        """Continue to the next tutorial step"""
        self.dismiss()
        # Trigger tutorial completion callback
        if hasattr(self, 'on_tutorial_complete'):
            self.on_tutorial_complete(skip=False)


class TutorialManager:
    """
    Tutorial Manager Class
    =====================
    
    This class manages the tutorial progression and displays appropriate
    tutorial overlays based on player progress and unlocked features.
    """
    
    def __init__(self):
        self.tutorial_data = self.load_tutorial_data()
        self.completed_tutorials = set()
        self.current_tutorial = None
        self.tutorial_callbacks = {}
    
    def load_tutorial_data(self):
        """Load tutorial data from configuration"""
        tutorial_data = {
            # Level 1 Tutorials
            "welcome": {
                "title": "Welcome to Demonling!",
                "description": "You are a demonling, a creature born from the depths of the underworld. Start with nothing and rise to power through cunning, strength, and dark magic.",
                "key_points": [
                    "You start at Level 0 with minimal stats",
                    "Complete quests to gain experience and level up",
                    "Use energy to undertake quests and adventures",
                    "Collect soul shards to unlock powerful abilities"
                ],
                "tips": [
                    "Don't worry about starting weak - every demonling begins this way",
                    "Focus on completing quests to gain your first levels",
                    "Energy regenerates over time, so plan your adventures wisely"
                ],
                "icon": "🎮",
                "skippable": False
            },
            
            "experience_system": {
                "title": "Experience & Leveling",
                "description": "As you complete quests and defeat enemies, you'll gain experience points (XP). When you reach enough XP, you'll level up and become stronger!",
                "key_points": [
                    "XP is gained from completing quests and defeating enemies",
                    "Each level requires more XP than the previous one",
                    "Leveling up increases your health, attack, defense, and magic",
                    "Higher levels unlock new quests and abilities"
                ],
                "tips": [
                    "Early levels come quickly - focus on completing easy quests first",
                    "Watch your XP bar to see progress toward the next level",
                    "Some quests give more XP than others - choose wisely"
                ],
                "icon": "⭐",
                "skippable": True
            },
            
            "energy_system": {
                "title": "Energy System",
                "description": "Energy is your most precious resource. You need energy to undertake quests, and it regenerates slowly over time.",
                "key_points": [
                    "Each quest costs energy to undertake",
                    "Energy regenerates at 1 point per hour",
                    "You can restore energy instantly for a cost",
                    "Plan your adventures around your energy supply"
                ],
                "tips": [
                    "Don't waste energy on quests you can't complete",
                    "Save some energy for important quests",
                    "Consider using energy restoration when you're close to leveling up"
                ],
                "icon": "⚡",
                "skippable": True
            },
            
            # Level 2 Tutorials
            "soul_shards": {
                "title": "Soul Shards",
                "description": "Soul shards are fragments of dark power that you collect from defeated enemies. Use them to unlock powerful abilities in the Evolution Grid.",
                "key_points": [
                    "Soul shards are earned from completing quests",
                    "They're used to unlock abilities in the Evolution Grid",
                    "More powerful abilities require more soul shards",
                    "Plan your evolution path carefully"
                ],
                "tips": [
                    "Save soul shards for abilities that match your playstyle",
                    "Some abilities unlock new combat options",
                    "The Evolution Grid is where you customize your character"
                ],
                "icon": "💎",
                "skippable": True
            },
            
            "evolution_grid": {
                "title": "Evolution Grid",
                "description": "The Evolution Grid is where you spend soul shards to unlock new abilities and enhance your character. Choose your path wisely!",
                "key_points": [
                    "Click on locked tiles to unlock abilities",
                    "Some tiles require others to be unlocked first",
                    "Abilities can enhance stats or unlock new combat moves",
                    "You can respec your choices later for a cost"
                ],
                "tips": [
                    "Start with basic stat improvements",
                    "Combat abilities can change how you approach battles",
                    "Don't worry about making perfect choices - you can respec later"
                ],
                "icon": "🔮",
                "skippable": True
            },
            
            # Level 3 Tutorials
            "multi_enemy": {
                "title": "Multi-Enemy Combat",
                "description": "Some quests pit you against multiple enemies at once. This requires different tactics than single-enemy combat.",
                "key_points": [
                    "Multiple enemies can attack you each turn",
                    "Focus on defeating one enemy at a time",
                    "Some abilities can target multiple enemies",
                    "Use status effects to control the battlefield"
                ],
                "tips": [
                    "Target the weakest enemy first to reduce incoming damage",
                    "Status effects like poison can help with multiple enemies",
                    "Don't spread your damage too thin - focus fire works best"
                ],
                "icon": "⚔️",
                "skippable": True
            },
            
            "status_effects": {
                "title": "Status Effects",
                "description": "Status effects can turn the tide of battle. Some help you, others harm your enemies. Learn to use them strategically!",
                "key_points": [
                    "Beneficial status effects (green) help you",
                    "Harmful status effects (red) hurt enemies",
                    "Status effects have duration and intensity",
                    "You can apply status effects with items and abilities"
                ],
                "tips": [
                    "Use healing status effects before taking damage",
                    "Apply harmful status effects early in battle",
                    "Some enemies are immune to certain status effects",
                    "Status effects scale with your character's stats"
                ],
                "icon": "🧪",
                "skippable": True
            },
            
            # Level 4-5 Tutorials
            "boss_fight": {
                "title": "Boss Battle - The Goblin King",
                "description": "You're about to face your first boss! The Goblin King is stronger than regular enemies and will test all your skills.",
                "key_points": [
                    "Bosses have more health and deal more damage",
                    "They may have special abilities or immunities",
                    "Use all your resources - items, abilities, and status effects",
                    "Boss battles often reward unique items or minions"
                ],
                "tips": [
                    "Save your best items and abilities for the boss",
                    "Don't be afraid to use healing items during the fight",
                    "If you lose, you can try again - bosses don't disappear",
                    "Victory against the Goblin King unlocks minions!"
                ],
                "icon": "👑",
                "skippable": True
            },
            
            "minion_system": {
                "title": "Minion System",
                "description": "Congratulations! You've earned your first minion. Minions fight alongside you and can turn the tide of battle.",
                "key_points": [
                    "Minions fight automatically on their turn",
                    "They can use abilities and attack enemies",
                    "Minions gain experience and level up",
                    "You can equip multiple minions for battle"
                ],
                "tips": [
                    "Different minions have different abilities and stats",
                    "Minions can be equipped and unequipped as needed",
                    "Strong minions can make difficult quests much easier",
                    "Take care of your minions - they're valuable allies"
                ],
                "icon": "👥",
                "skippable": True
            }
        }
        
        return tutorial_data
    
    def check_tutorial_triggers(self, player, game_screen):
        """Check if any tutorial should be triggered based on player progress"""
        triggers = []
        
        # Level-based tutorials
        if player.level == 1 and "welcome" not in self.completed_tutorials:
            triggers.append("welcome")
        elif player.level == 2 and "experience_system" not in self.completed_tutorials:
            triggers.append("experience_system")
        elif player.level == 3 and "energy_system" not in self.completed_tutorials:
            triggers.append("energy_system")
        
        # Feature-based tutorials
        if player.soul_shards > 0 and "soul_shards" not in self.completed_tutorials:
            triggers.append("soul_shards")
        
        # Quest-based tutorials
        if hasattr(game_screen, 'current_quest'):
            quest_id = getattr(game_screen.current_quest, 'id', '')
            if 'goblin_2' in quest_id and "multi_enemy" not in self.completed_tutorials:
                triggers.append("multi_enemy")
            elif 'goblin_3' in quest_id and "boss_fight" not in self.completed_tutorials:
                triggers.append("boss_fight")
        
        # Minion-based tutorials
        if len(player.minions) > 0 and "minion_system" not in self.completed_tutorials:
            triggers.append("minion_system")
        
        return triggers
    
    def show_tutorial(self, tutorial_id, callback=None):
        """Show a specific tutorial overlay"""
        if tutorial_id not in self.tutorial_data:
            print(f"⚠️ Tutorial '{tutorial_id}' not found!")
            return
        
        if tutorial_id in self.completed_tutorials:
            return  # Tutorial already completed
        
        # Create tutorial overlay
        tutorial_data = self.tutorial_data[tutorial_id]
        overlay = TutorialOverlay(tutorial_data)
        
        # Set up completion callback
        def on_complete(skip=False):
            self.completed_tutorials.add(tutorial_id)
            if callback:
                callback(tutorial_id, skip)
        
        overlay.on_tutorial_complete = on_complete
        
        # Show the overlay
        overlay.open()
        self.current_tutorial = overlay
    
    def show_tutorial_sequence(self, tutorial_ids, callback=None):
        """Show a sequence of tutorials in order"""
        if not tutorial_ids:
            return
        
        current_index = [0]  # Use list to make it mutable in nested function
        
        def show_next():
            if current_index[0] < len(tutorial_ids):
                tutorial_id = tutorial_ids[current_index[0]]
                
                def on_tutorial_complete(tutorial_id, skip):
                    current_index[0] += 1
                    if skip or current_index[0] >= len(tutorial_ids):
                        if callback:
                            callback()
                    else:
                        show_next()
                
                self.show_tutorial(tutorial_id, on_tutorial_complete)
            else:
                if callback:
                    callback()
        
        show_next()
    
    def mark_tutorial_completed(self, tutorial_id):
        """Mark a tutorial as completed without showing it"""
        self.completed_tutorials.add(tutorial_id)
    
    def reset_tutorials(self):
        """Reset all tutorial progress (for testing)"""
        self.completed_tutorials.clear()
    
    def get_tutorial_progress(self):
        """Get tutorial completion progress"""
        total_tutorials = len(self.tutorial_data)
        completed_count = len(self.completed_tutorials)
        return {
            'completed': completed_count,
            'total': total_tutorials,
            'percentage': (completed_count / total_tutorials) * 100 if total_tutorials > 0 else 0
        } 