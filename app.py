"""Flask application for multi-stage pipeline demo."""

import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    """Root endpoint returning application info."""
    return jsonify({
        "application": "Multi-Stage Pipeline Demo",
        "version": os.environ.get("APP_VERSION", "1.0.0"),
        "environment": os.environ.get("DEPLOY_ENV", "development"),
    })


@app.route("/health")
def health():
    """Health check endpoint for load balancer."""
    return jsonify({"status": "healthy"}), 200


@app.route("/api/status")
def api_status():
    """API status endpoint for integration testing."""
    return jsonify({
        "api": "operational",
        "version": os.environ.get("APP_VERSION", "1.0.0"),
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
