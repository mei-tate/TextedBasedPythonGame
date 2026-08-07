# Text Based Adventure Game

A Python text-based adventure game that has been adapted to run through a web interface using Flask.

The original game was designed to run in the terminal. The Flask version provides a browser-based interface where players can explore rooms, interact with NPCs, collect items, fight monsters, and manage their character.

## Requirements

You need:

* Python 3
* `pip`
* Flask
* A web browser

The project uses a Python virtual environment so that its dependencies are isolated from your system Python installation.

## Setup

### 1. Open a terminal in the project directory

For example:

```bash
cd TextedBasedPythonGame
```

### 2. Create a virtual environment

If you have not already created one:

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

On Linux or macOS:

```bash
source venv/bin/activate
```

You should see `(venv)` at the beginning of your terminal prompt.

For example:

```text
(venv) user@computer:~/Games/TextedBasedPythonGame$
```

On Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 4. Install the dependencies

With the virtual environment activated:

```bash
pip install -r requirements.txt
```

If `requirements.txt` does not contain Flask yet, you can install it with:

```bash
pip install Flask
```

You can then update the requirements file:

```bash
pip freeze > requirements.txt
```

## Running the Game

Make sure the virtual environment is activated:

```bash
source venv/bin/activate
```

Then start Flask:

```bash
python app.py
```

The terminal should display something similar to:

```text
* Serving Flask app 'app'
* Debug mode: on
* Running on http://127.0.0.1:5000
```

Open the following address in a web browser:

```text
http://127.0.0.1:5000
```

The game should now be accessible through the web interface.

## Playing the Game

The web interface provides:

* Current room description
* Available exits
* Items in the room
* NPCs
* Monsters
* Player health and statistics
* Inventory
* Equipped items
* Combat controls
* A command input box

Commands can be entered using the text field.

Examples include:

```text
go north
inventory
pickup rock
inspect rock
me
help
```

During combat, buttons are available for:

* Attack
* Use Potion
* Flee

## Starting a New Game

Click the **New Game** button in the player information panel.

This creates a new `Game` instance and resets the current game.

You can also visit:

```text
http://127.0.0.1:5000/new-game
```

## Stopping the Server

To stop Flask, return to the terminal where the server is running and press:

```text
Ctrl+C
```

To deactivate the virtual environment afterward:

```bash
deactivate
```

## Development Mode

The application currently runs Flask in debug mode:

```python
app.run(debug=True)
```

Debug mode automatically reloads the application when Python files are changed.

**Debug mode should only be used during development.** It should not be used when deploying the game publicly.


## Architecture

The web version separates the game logic from the web interface.

```text
Browser
   │
   │ HTTP request
   ▼
app.py
   │
   ▼
game.py
   │
   ├── Player
   ├── Room
   ├── Monster
   ├── NPC
   └── Item
   │
   ▼
Game state
   │
   ▼
game.html
   │
   ▼
Browser
```

`app.py` handles Flask routes and HTTP requests.

`game.py` acts as the interface between Flask and the original adventure-game classes. It processes commands without relying on terminal `input()` calls.

`game.html` displays the current game state and provides controls for the player.

The original game modules contain the underlying adventure-game mechanics.


## Running the Game in Terminal Only

### 1. Install dependencies

Make sure you have Python 3.10+ installed.

Install required packages:

```bash
pip install colorama
```

### 2. Run the game

```bash
cd src
python main.py
```

## Notes

This version is intended primarily for local development. The current Flask implementation keeps the active game in server memory, so it is not yet designed for multiple simultaneous players or persistent saved games.

A future version could add user sessions, persistent saves, a database, or a more interactive graphical interface.

#### ⚠️ Known Limitations
* Save system does not fully persist item/monster states
* Random world generation is partially implemented (commented out)
* Some command parsing is strict (case-sensitive spacing issues possible)
* Single save slot only

####  🧭 Future Improvements

* Procedural world generation
* Multiple save slots
* Improved combat animations
* Better NPC dialogue system
* Quest system
* UI improvements (colored menus, HUD-style display)
* Inventory filtering and sorting