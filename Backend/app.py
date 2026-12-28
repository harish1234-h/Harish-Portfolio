from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
from database import create_table, save_message

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "Frontend"

app = Flask(__name__, static_folder=None)

create_table()


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.route("/api/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message:
        return jsonify({
            "message": "Please fill in all fields."
        }), 400

    if "@" not in email or "." not in email.split("@")[-1]:
        return jsonify({
            "message": "Please enter a valid email address."
        }), 400

    try:
        save_message(name, email, message)

        return jsonify({
            "message": "Your message was saved successfully!"
        }), 201

    except Exception:
        app.logger.exception("Unable to save contact message")

        return jsonify({
            "message": "Unable to save your message. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
