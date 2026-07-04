"""Lightweight mock API server for local test runs.

Run this during local development to provide a predictable endpoint
for `tests/api/tests/test_api.py`.
"""
from datetime import datetime, timedelta
from flask import Flask, request, jsonify

app = Flask(__name__)


def make_response_body(text: str):
    now = datetime.utcnow()
    return {
        "account_id": "acct-12345",
        "account_email": "user@example.com",
        "start_date": (now - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "end_date": (now + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "locale": "en-US",
        "text": text,
        "suggestion_list": "agile methodology,agile testing",
        "completed": True,
    }


@app.route("/api/submit", methods=["POST"])
def submit():
    payload = request.get_json(silent=True) or {}
    text = payload.get("text", "")
    # Simple validation: reject 'invalid option'
    if text == "invalid option":
        return jsonify({"error": "invalid input"}), 400
    return jsonify(make_response_body(text)), 200


if __name__ == "__main__":
    # Listen on localhost:8000 to match test expectations
    app.run(host="127.0.0.1", port=8000)
