from flask import Flask, render_template, request, redirect, url_for, session
from game import Game

app = Flask(__name__)

# Flask needs a secret key to use sessions.
app.secret_key = "text-adventure-game-secret-key"


@app.route("/", methods=["GET", "POST"])
def home():
    # Create a new game if this is the player's first visit.
    if "game" not in session:
        session["game"] = True

    # Store the actual Game object on the server.
    # For now, this is a simple single-player development setup.
    global game

    if "game_instance" not in globals():
        game = Game("Player")

    message = ""

    if request.method == "POST":
        command = request.form.get("command", "").strip()

        if command:
            result = game.process_command(command)
            message = result["message"]

    return render_template(
        "game.html",
        situation=game.get_situation(),
        player=game.get_player_stats(),
        inventory=game.get_inventory(),
        message=message,
        combat=game.get_combat_state()
    )


@app.route("/new-game")
def new_game():
    global game

    game = Game("Player")

    return redirect(url_for("home"))


if __name__ == "__main__":
    game = Game("Player")
    app.run(debug=True)

