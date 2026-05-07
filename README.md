# Text Adventure Game (Python)

A terminal-based **text adventure RPG** built in Python. Explore interconnected rooms, fight monsters, collect items, interact with NPCs, unlock doors, and survive in a dynamic world that evolves as you play.

---

## 🎮 Features

* 🗺️ Multi-room world with directional navigation
* ⚔️ Turn-based combat with monsters
* 🎒 Inventory system (weapons, armor, items)
* 🧙 NPC interactions (shopkeeper, quest-like interactions, puzzles)
* 🔐 Locked rooms and keypad/password mechanics
* 💾 Save / Load game system using `pickle`
* 🧪 Randomized monster/item spawning
* ❤️ Regeneration room (healing zone)
* 🧩 Puzzle elements (scroll hints, lockbox, key system)

---

## 🚀 How to Run

### 1. Install dependencies

Make sure you have Python 3.10+ installed.

Install required packages:

```bash
pip install colorama
```

---

### 2. Run the game

```bash
python main.py
```

---

## 💾 Save / Load System

The game supports a single save slot:

* Saves:

  * Player state
  * World layout

### Save file:

```
save_state_1
```

### Notes:

* Items in rooms and monster positions may not fully persist
* World structure is preserved, but some dynamic elements reset

---

## 🎮 Gameplay Commands

### Movement

```
go <direction>
wait
```

### Combat

```
attack <monster>
```

### Items

```
pickup <item>
drop <item>
inspect <item>
equip <item>
unequip <item>
```

### Inventory & Stats

```
inventory
me
```

### Interaction

```
talkto <npc>
unlock
open <item>
```

### Survival

```
heal
sleep
```

### System

```
save
help
exit
```

---

## 🧠 Game World Design

The world is built using interconnected `Room` objects:

* Blue Room
* Gray Room
* Gold Room
* Black Room
* Store (NPC shop)
* Locked rooms (key + keypad puzzles)
* Regeneration room (healing zone)
* Intro/start room

### Special Mechanics:

* Rooms can randomly spawn monsters
* Items are distributed randomly at startup
* NPCs appear in random locations

---

## 🧩 Core Systems

### ⚔️ Combat

* Player vs monster turn-based system
* Attack options handled via `Player.attack_options()`

### 🎒 Inventory

* Weapons and armor affect stats
* Items can be equipped/unequipped dynamically

### 🧙 NPC System

NPC types include:

* Store clerk (shop system)
* Old man (coin/event system)
* Talking head (puzzle/door logic)

---

## 💾 Save System Design

Uses Python’s `pickle` module:

```python
SaveVars = [player, world]
pickle.dump(SaveVars, save_file)
```

Restores:

* Player object
* World layout

---

## 🧪 Randomization Features

* Monsters spawn dynamically in rooms
* NPC placement is randomized at game start
* Items are distributed randomly
* Some encounters vary per playthrough

---

## 🛠️ Project Structure

```
.
├── main.py
├── room.py
├── player.py
├── item.py
├── monster.py
├── npcs.py
├── updater.py
├── save_state_1
```

---

## ⚠️ Known Limitations

* Save system does not fully persist item/monster states
* Random world generation is partially implemented (commented out)
* Some command parsing is strict (case-sensitive spacing issues possible)
* Single save slot only

---

## 🧭 Future Improvements

* Procedural world generation
* Multiple save slots
* Improved combat animations
* Better NPC dialogue system
* Quest system
* UI improvements (colored menus, HUD-style display)
* Inventory filtering and sorting

---

## 📌 Author Notes

This project is designed as a **learning-focused RPG engine prototype**, showcasing:

* OOP design in Python
* State management
* CLI game design
* Basic persistence systems

---

## 📜 License

This project is for educational use.
