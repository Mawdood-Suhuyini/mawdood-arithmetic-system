from flask import Blueprint, render_template, request

from app.config.database import get_db_connection


results = Blueprint("results", __name__)


@results.route("/results")
def show_results():

    score = int(
        request.args.get("score", 0)
    )

    questions = int(
        request.args.get("questions", 0)
    )

    correct = int(
        request.args.get("correct", 0)
    )

    wrong = int(
        request.args.get("wrong", 0)
    )

    operation = request.args.get(
        "operation",
        "addition"
    )

    level = request.args.get(
        "level",
        "easy"
    )

    duration = int(
        request.args.get("duration", 0)
    )

    player_name = request.args.get(
        "player_name",
        "Player"
    ).strip()

    if not player_name:
        player_name = "Player"


    # CALCULATE ACCURACY

    accuracy = 0

    if questions > 0:

        accuracy = round(
            (correct / questions) * 100,
            2
        )


    # SAVE RESULT TO MYSQL

    connection = get_db_connection()

    if connection:

        try:

            cursor = connection.cursor()

            sql = """
                INSERT INTO scores (
                    player_name,
                    operation,
                    level,
                    total_questions,
                    correct_answers,
                    wrong_answers,
                    score,
                    accuracy,
                    duration
                )

                VALUES (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
            """

            values = (
                player_name,
                operation,
                level,
                questions,
                correct,
                wrong,
                score,
                accuracy,
                duration
            )

            cursor.execute(
                sql,
                values
            )

            connection.commit()

            cursor.close()

            connection.close()

            print(
                f"Competition result saved for {player_name}."
            )

        except Exception as error:

            print(
                f"Error saving result: {error}"
            )


    # DISPLAY RESULTS

    return render_template(

        "results.html",

        score=score,

        questions=questions,

        correct=correct,

        wrong=wrong,

        accuracy=accuracy,

        operation=operation,

        level=level,

        player_name=player_name

    )