# Status Conditions System Guide

## Overview

The Status Conditions system adds strategic depth to combat by providing various effects like damage over time, stat modifications, and control effects. This system makes combat more interesting and gives players more tactical options.

## How Status Conditions Work

### Basic Concepts

- **Duration**: How many turns the status lasts
- **Intensity**: The strength of the effect (can stack for some status types)
- **Source**: What caused the status condition (for tracking purposes)
- **Immunity**: Some characters may be immune to certain status types

### Status Condition Types

#### Damage Over Time Effects
- **☠️ Poison**: Deals 2 damage per turn × intensity
- **🩸 Bleeding**: Deals 3 damage per turn × intensity (can stack)
- **🔥 Burning**: Deals 4 damage per turn × intensity, reduces healing

#### Stat Modification Effects
- **💪 Weakened**: Reduces attack power by 2 × intensity
- **🛡️ Vulnerable**: Reduces defense by 2 × intensity
- **⚡ Energized**: Increases attack power by 2 × intensity
- **🛡️ Protected**: Increases defense by 2 × intensity

#### Control Effects
- **💫 Stunned**: Cannot act for duration
- **🤐 Silenced**: Cannot use abilities

#### Healing Effects
- **💚 Regenerating**: Heals 5 HP per turn × intensity
- **🛡️ Shielded**: Absorbs damage up to 10 × intensity

#### Special Effects
- **🎯 Marked**: Takes extra damage from specific sources
- **😤 Enraged**: Increased damage but takes more damage

## New Abilities

### Poison Strike
- **Cost**: 6 Mana
- **Cooldown**: 3 rounds
- **Effect**: Deals normal attack damage + applies poison (3 turns, intensity 1)
- **Strategy**: Great for sustained damage over time

### Stun Strike
- **Cost**: 8 Mana
- **Cooldown**: 4 rounds
- **Effect**: Deals 80% attack damage + applies stun (1 turn, intensity 1)
- **Strategy**: Powerful control ability, prevents enemy actions

### Weaken Strike
- **Cost**: 5 Mana
- **Cooldown**: 2 rounds
- **Effect**: Deals normal attack damage + applies weakened (3 turns, intensity 1)
- **Strategy**: Reduces enemy damage output

### Vulnerable Strike
- **Cost**: 5 Mana
- **Cooldown**: 2 rounds
- **Effect**: Deals normal attack damage + applies vulnerable (3 turns, intensity 1)
- **Strategy**: Makes enemies easier to damage

### Regeneration Aura
- **Cost**: 7 Mana
- **Cooldown**: 5 rounds
- **Effect**: Applies regeneration to self (3 turns, intensity 1)
- **Strategy**: Self-healing over time

## How to Use Status Conditions

### In Combat

1. **Equip Status Abilities**: Go to Character Page and equip status condition abilities
2. **Use in Combat**: Select the ability and target an enemy (or self for buffs)
3. **Watch Effects**: Status conditions will process at the beginning of each turn
4. **Stack Strategically**: Some status conditions can stack for increased effects

### Status Condition Management

- **Duration Tracking**: Status conditions automatically expire after their duration
- **Stacking**: Some status conditions (poison, bleeding, regeneration, shielded) can stack
- **Immunity**: Some enemies are immune to certain status types
- **Removal**: Status conditions can be removed by certain abilities or items

## Strategic Tips

### Offensive Strategy
- Use **Poison Strike** early in combat for sustained damage
- Apply **Weaken Strike** to reduce enemy damage output
- Use **Vulnerable Strike** to make enemies easier to damage
- **Stun Strike** is powerful but expensive - use strategically

### Defensive Strategy
- **Regeneration Aura** provides healing over time
- **Protected** status can prevent negative effects
- Use status conditions to control enemy actions

### Combination Strategies
- Poison + Weaken = Reduce enemy damage while dealing sustained damage
- Stun + Vulnerable = Prevent enemy actions while making them easier to damage
- Regeneration + Protected = Sustain yourself while preventing negative effects

## Technical Details

### Status Condition Application
```python
# Create a status condition
poison = create_poison(duration=3, intensity=1, source="Poison Strike")

# Apply to target
result = target.apply_status_condition(poison, combat_round)
```

### Status Effect Processing
```python
# Process status effects at the beginning of a turn
effects = character.process_status_effects(combat_round)

# Check for specific status conditions
if character.is_stunned():
    # Cannot act this turn
    pass
```

### Status Condition Checking
```python
# Check if character has a specific status
has_poison = character.has_status_condition(StatusType.POISON)

# Get all active status conditions
active_statuses = character.get_active_status_conditions()
```

## Integration with Existing Systems

### Evolution Grid
- Status condition abilities can be unlocked through the evolution grid
- Some evolution tiles may provide status condition bonuses

### Minion System
- Minions can potentially use status condition abilities
- Status conditions can affect minion combat performance

### Quest System
- Some quests may require specific status condition strategies
- Boss enemies may have status condition immunities

## Future Enhancements

### Planned Features
- **Status Condition Items**: Items that apply or remove status conditions
- **Status Condition Resistance**: Characters can build resistance to status conditions
- **Advanced Status Conditions**: More complex status effects with multiple components
- **Status Condition Synergies**: Combinations of status conditions that create new effects

### Potential Abilities
- **Mass Status**: Apply status conditions to all enemies
- **Status Transfer**: Move status conditions between targets
- **Status Amplification**: Increase the intensity of existing status conditions
- **Status Immunity**: Temporary immunity to status conditions

## Testing

Run the test file to verify the status condition system is working:
```bash
python test_status_conditions.py
```

This will test:
- Status condition creation
- Status manager functionality
- Player and enemy integration
- Status condition abilities

## Conclusion

The Status Conditions system adds a new layer of strategy to combat in Demonling. Players can now use tactical abilities to control the battlefield, deal sustained damage, and create powerful combinations. This system encourages thoughtful combat planning and makes each battle unique and engaging. 