from flask import Flask, jsonify, send_from_directory
from config import IP_SOURCE
from services import resolve_ip
import webbrowser
import threading
import time
import os


app = Flask(
    __name__,
    static_folder="../frontend",
    static_url_path=""
)


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/ip", methods=["GET"])
def get_ip():
    try:
        ip = resolve_ip(IP_SOURCE)
        return jsonify({"myIP": ip})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def open_browser():
    time.sleep(1)
    webbrowser.open("http://localhost:5000")


if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        threading.Thread(target=open_browser, daemon=True).start()

    app.run(host="0.0.0.0", port=5000, debug=True)