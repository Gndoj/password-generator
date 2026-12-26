from flask import Flask, jsonify, render_template, request

from PasswordGenerator_BLL import generate
from PasswordGenerator_Common import DEFAULT_LENGTH, MAX_LENGTH, MIN_LENGTH, ValidationError


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return render_template("index.html", low=MIN_LENGTH, high=MAX_LENGTH, default=DEFAULT_LENGTH)

    @app.post("/api/generate")
    def api_generate():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Kërkesë e pavlefshme."), 400
        try:
            password, level = generate(data.get("length"), data.get("types"))
        except ValidationError as error:
            return jsonify(error=str(error)), 400
        return jsonify(password=password, strength=level)

    @app.after_request
    def no_store(response):
        response.headers["Cache-Control"] = "no-store"
        return response

    return app
