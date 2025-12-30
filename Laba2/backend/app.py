from flask import Flask, jsonify
import os
from services import resolve_ip

app = Flask(__name__)

@app.route("/api/ip")
def get_ip():
    try:
        ip_source = os.getenv("IP_SOURCE", "jsonip")
        ip = resolve_ip(ip_source)
        return jsonify({"myIP": ip})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health")
def health():
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
