from flask import Blueprint, render_template

from app.config.database import get_db_connection


history = Blueprint("history", __name__)


@history.route("/history")
def show_history():

    connection = get_db_connection()

    scores = []

    if connection:

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            sql = """
                SELECT
                    id,
                    player_name,
                    operation,
                    level,
                    total_questions,
                    correct_answers,
                    wrong_answers,
                    score,
                    accuracy,
                    duration,
                    played_at
                FROM scores
                ORDER BY played_at DESC
            """

            cursor.execute(sql)

            scores = cursor.fetchall()

            cursor.close()

            connection.close()

            print(
                f"History loaded: {len(scores)} records."
            )

        except Exception as error:

            print(
                f"Error loading history: {error}"
            )

    return render_template(
        "history.html",
        scores=scores
    )