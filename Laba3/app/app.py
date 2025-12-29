from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.route("/")
def hello():
    return "Application is Running in Kubernetes!"

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "hostname": socket.gethostname()
    }), 200

@app.route("/ready")
def ready():
    return jsonify({"status": "ready"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)