from flask import Blueprint, render_template, jsonify, request

from app.game.question_generator import QuestionGenerator


game = Blueprint("game", __name__)


@game.route("/configuration")
def configuration():

    return render_template(
        "configuration.html"
    )


@game.route("/game")
def start_game():

    operation = request.args.get(
        "operation",
        "addition"
    )

    level = request.args.get(
        "level",
        "easy"
    )

    duration = request.args.get(
        "duration",
        "150"
    )

    sound = request.args.get(
        "sound",
        "mute"
    )

    # Get player's name
    player_name = request.args.get(
        "player_name",
        "Player"
    ).strip()

    # If no name was provided, use Player
    if not player_name:

        player_name = "Player"




    print("================================")
    print("GAME STARTED")
    print("Player:", player_name)
    print("Operation:", operation)
    print("Level:", level)
    print("Duration:", duration)
    print("Sound:", sound)
    print("================================")


    return render_template(
        "game.html",

        operation=operation,

        level=level,

        duration=duration,

        sound=sound,

        player_name=player_name
    )


@game.route("/api/question")
def get_question():

    operation = request.args.get(
        "operation",
        "addition"
    )

    level = request.args.get(
        "level",
        "easy"
    )

    generator = QuestionGenerator(
        operation,
        level
    )

    question = generator.generate()

    return jsonify(question)