from flask import Blueprint, jsonify, render_template, request
from core.assistant import clear_history, generate_reply

web_bp = Blueprint("web", __name__)


@web_bp.route("/")
def index():
    """Serves the main chat page."""
    return render_template("index.html")


@web_bp.route("/api/chat", methods=["POST"])
def chat():
    """To receive a message from the UI and return the assistant's reply."""
    payload = request.get_json(silent=True) or {}
    message = payload.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400

    try:
        reply = generate_reply(message)
        return jsonify({"reply": reply})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@web_bp.route("/api/reset", methods=["POST"])
def reset():
    """Wipe the current conversation history."""
    clear_history()
    return jsonify({"status": "reset"})

