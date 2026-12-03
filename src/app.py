from flask import Flask, jsonify, request

from src.calculator import add, div, mul


def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/add")
    def add_endpoint():
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
        return jsonify(result=add(a, b))

    @app.get("/mul")
    def mul_endpoint():
        a = float(request.args.get("a", 1))
        b = float(request.args.get("b", 1))
        return jsonify(result=mul(a, b))

    @app.get("/div")
    def div_endpoint():
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 1))
        try:
            return jsonify(result=div(a, b))
        except ValueError as exc:
            return jsonify(error=str(exc)), 400

    return app


app = create_app()
