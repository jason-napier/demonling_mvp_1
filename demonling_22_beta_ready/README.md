# Demonling RPG Game - Beta Release

A mobile RPG (Role-Playing Game) built entirely in Python using the Kivy framework. Experience the journey of a demonling rising from nothing to become a powerful force in the underworld.

## 🎮 About the Game

Demonling is an engaging RPG adventure where you start as a level 0 demonling with minimal stats and must rise through the ranks by completing quests, battling enemies, and evolving your character. The game features turn-based combat, an evolution grid system, minion management, and a comprehensive quest system.

## ✨ Current Features

### 🎯 Core Gameplay
- **Character Progression**: Start at level 0 and rise through 10+ levels with unique titles
- **Turn-Based Combat**: Strategic battles with multiple enemies and abilities
- **Evolution Grid**: Unlock new abilities and traits through an evolution point system
- **Minion System**: Recruit and manage goblin minions to fight alongside you
- **Quest Chains**: Multiple quest chains with increasing difficulty and rewards

### 🛡️ Combat System
- **Multiple Abilities**: Equip up to 3 combat abilities with cooldowns and mana costs
- **Status Conditions**: Use items to apply effects like poison, burning, stun, and more
- **Targeting System**: Choose specific enemies in multi-enemy battles
- **Minion Participation**: Minions fight automatically and gain experience

### 📦 Inventory & Items
- **Combat Items**: Select items to use during battles
- **Consumables**: Health potions, mana potions, and status effect items
- **Shop System**: Purchase items with earned gold
- **Item Management**: Organize your inventory and combat loadout

### 🏆 Progression Systems
- **Experience & Leveling**: Gain XP from quests and combat
- **Evolution Points**: Earn points to unlock new abilities and traits
- **Gold & Soul Shards**: Multiple currencies for different purposes
- **Energy System**: Manage energy to participate in quests

## 🚀 Installation and Setup

### Prerequisites

- **Python 3.8 or higher**
- **pip** (Python package installer)
- **Windows, macOS, or Linux** (cross-platform compatible)

### Step 1: Download and Install

```bash
# Clone or download the game files
# Navigate to the game directory
cd demonling

# Install all required packages
pip install -r requirements.txt
```

### Step 2: Run the Game

```bash
# Start the game
python main.py
```

### Step 3: First Launch

1. **Main Menu**: Choose "New Game" to start your adventure
2. **Tutorial**: Complete the 3-part tutorial to learn the basics
3. **Quest Board**: Access available quests from the main game screen
4. **Character Page**: View stats and manage abilities
5. **Evolution Grid**: Spend evolution points to unlock new abilities

## 🎯 How to Play

### Getting Started
1. **Complete the Tutorial**: Learn basic controls and game mechanics
2. **Start with Forest Critters**: Easy quests to build your character
3. **Manage Energy**: Energy regenerates over time and is required for quests
4. **Level Up**: Gain experience to unlock new abilities and evolution points

### Combat Tips
- **Use Abilities Wisely**: Each ability has mana costs and cooldowns
- **Target Weak Enemies**: Focus on eliminating threats quickly
- **Manage Minions**: Equip minions to fight alongside you
- **Use Combat Items**: Apply status effects to gain advantages

### Progression Strategy
- **Complete Quest Chains**: Each chain unlocks new content
- **Invest in Evolution Grid**: Unlock powerful abilities and traits
- **Manage Resources**: Balance gold spending between items and evolution
- **Level Up Minions**: Participating minions gain experience and become stronger

## 📁 Project Structure

```
demonling/
├── main.py                 # Main game entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── assets/                # Game resources
│   └── images/
│       ├── creatures/     # Enemy sprites
│       └── demongirl/     # Character sprites
├── game/                  # Game logic modules
│   ├── __init__.py
│   ├── player.py          # Player character class
│   ├── enemy.py           # Enemy class and combat
│   ├── evolution_grid.py  # Evolution system
│   ├── inventory.py       # Inventory management
│   ├── quest_system.py    # Quest management
│   ├── status_conditions.py # Status effect system
│   └── tutorial_system.py # Tutorial system
├── ui/                    # User interface components
│   ├── __init__.py
│   ├── screens/           # Different game screens
│   └── widgets/           # Custom UI widgets
└── data/                  # Game data files
    ├── game_config.json   # Game configuration
    ├── save_data.json     # Save game data
    └── enemy_assets.json  # Enemy sprite mappings
```

## 🎮 Game Controls

### Main Menu
- **New Game**: Start a fresh adventure
- **Load Game**: Continue from a saved game
- **Settings**: Game configuration (coming soon)
- **Exit**: Close the game

### Game Screen
- **Quest Board**: Access available quests
- **Character Page**: View stats and manage abilities
- **Inventory**: Manage items and combat loadout
- **Shop**: Purchase items with gold
- **Minion Management**: Equip and manage minions
- **Manual Save**: Save your progress
- **Help**: Access tutorial and game guide

### Combat Screen
- **Attack**: Basic attack (auto-targets if single enemy)
- **Defend**: Reduce incoming damage
- **Abilities**: Use equipped special abilities
- **Items**: Use selected combat items
- **Target Selection**: Click enemies to target them

## 🔧 Technical Details

### Dependencies
- **Kivy 2.2.0+**: Cross-platform GUI framework
- **Pillow 9.0.0+**: Image processing
- **NumPy 1.21.0+**: Mathematical operations

### Save System
- **Automatic Saving**: Progress is saved automatically
- **Manual Save**: Use the save button for backup saves
- **Save Location**: `data/save_data.json`

### Performance
- **Optimized for Mobile**: Designed to run smoothly on mobile devices
- **Cross-Platform**: Works on Windows, macOS, Linux, Android, and iOS
- **Memory Efficient**: Minimal resource usage

## 🐛 Known Issues (Beta)

- Some enemy sprites may not display correctly
- Occasional UI layout issues on certain screen sizes
- Save file compatibility with future versions may require migration

## 🚧 Future Features

- **More Quest Chains**: Additional storylines and challenges
- **Enhanced Combat**: More abilities and status effects
- **Minion Evolution**: Minions can evolve and gain new abilities
- **Multiplayer Features**: Cooperative and competitive modes
- **Sound Effects**: Audio feedback and background music
- **Achievement System**: Unlockable achievements and rewards

## 🤝 Contributing

This is a learning project designed to demonstrate Python game development with Kivy. Feel free to:

- **Experiment**: Modify the code to understand how everything works
- **Report Bugs**: Help identify and fix issues
- **Suggest Features**: Propose new gameplay elements
- **Improve Documentation**: Enhance guides and tutorials

## 📝 Development Notes

- **Commented Code**: All code includes detailed comments explaining logic flow
- **Modular Design**: Clean separation between game logic and UI
- **Configurable**: Game settings easily modified in JSON files
- **Extensible**: Easy to add new features and content

## 📄 License

This project is for educational purposes. Feel free to use, modify, and learn from the code!

---

**Enjoy your journey as a demonling! Rise from nothing and become a legend of the underworld!** 🐉 