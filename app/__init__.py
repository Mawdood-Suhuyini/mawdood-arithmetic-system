from flask import Flask


def create_app():

    app = Flask(__name__)


    # IMPORT BLUEPRINTS

    from app.routes.home import home
    from app.routes.game import game
    from app.routes.results import results
    from app.routes.history import history


    # REGISTER BLUEPRINTS

    app.register_blueprint(home)

    app.register_blueprint(game)

    app.register_blueprint(results)

    app.register_blueprint(history)


    return app