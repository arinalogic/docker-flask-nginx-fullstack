import datetime
import os
import platform

from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/")
def home() -> tuple[dict, int]:
    """Главная страница — приветственное сообщение и информация о контейнере."""
    return jsonify(
        {
            "message": "Добро пожаловать в Flask VibeCode App!",
            "timestamp": datetime.datetime.now().isoformat(),
            "python_version": platform.python_version(),
            "platform": platform.platform(),
            "container_id": os.environ.get("HOSTNAME", "unknown"),
            "environment": dict(os.environ),
        }
    ), 200


@app.route("/info")
def info() -> tuple[dict, int]:
    """Расширенная информация о системе и технологиях."""
    return jsonify(
        {
            "technologies": [
                {"name": "Flask", "description": "Лёгкий веб-фреймворк для Python"},
                {"name": "Docker", "description": "Платформа для контейнеризации приложений"},
            ],
            "system": {
                "python_version": platform.python_version(),
                "platform": platform.platform(),
                "architecture": platform.machine(),
                "processor": platform.processor() or "N/A",
                "working_directory": os.getcwd(),
                "user": os.environ.get("USER", os.environ.get("USERNAME", "unknown")),
            },
        }
    ), 200


@app.route("/calc/<int:a>/<int:b>")
def calc(a: int, b: int) -> tuple[dict, int]:
    """Сложение двух чисел из URL."""
    return jsonify({"a": a, "b": b, "sum": a + b}), 200


@app.route("/multiply/<int:a>/<int:b>")
def multiply(a: int, b: int) -> tuple[dict, int]:
    """Умножение двух чисел из URL."""
    return jsonify({"a": a, "b": b, "result": a * b}), 200


@app.route("/divide/<int:a>/<int:b>")
def divide(a: int, b: int) -> tuple[dict, int]:
    """Деление двух чисел из URL с проверкой деления на ноль."""
    if b == 0:
        return jsonify({"error": "Деление на ноль невозможно"}), 400
    return jsonify({"a": a, "b": b, "result": a / b}), 200


@app.route("/health")
def health() -> tuple[dict, int]:
    """Эндпоинт для проверки работоспособности приложения."""
    return jsonify(
        {
            "status": "healthy",
            "timestamp": datetime.datetime.now().isoformat(),
        }
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
