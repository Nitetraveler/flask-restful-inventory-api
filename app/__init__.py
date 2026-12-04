from flask import Flask


def create_app(config_object="config.Config"):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_object)

    from .routes import api_bp
    app.register_blueprint(api_bp)

    return app
