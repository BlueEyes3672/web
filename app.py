"""Flask application factory for LaptopExpertSystem."""

from flask import Flask

import config
from controllers.api_controller import api_bp
from controllers.comparison_controller import comparison_bp
from controllers.recommendation_controller import recommendation_bp


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = config.SECRET_KEY
    app.config["DEBUG"] = config.DEBUG

    app.register_blueprint(recommendation_bp)
    app.register_blueprint(comparison_bp)
    app.register_blueprint(api_bp)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=config.DEBUG)

