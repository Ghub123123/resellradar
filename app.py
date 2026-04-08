import hashlib
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

VERIFICATION_TOKEN = os.environ.get('EBAY_VERIFICATION_TOKEN', '')
EXPECTED_ENDPOINT_URL = os.environ.get('EBAY_ENDPOINT_URL', '')


def build_challenge_response(challenge_code: str, verification_token: str, endpoint_url: str) -> str:
    data = f"{challenge_code}{verification_token}{endpoint_url}".encode("utf-8")
    return hashlib.sha256(data).hexdigest()


@app.get('/ebay/deletion')
def verify_endpoint():
    challenge_code = request.args.get('challenge_code', '')
    if not challenge_code:
        return jsonify({"error": "Missing challenge_code query parameter"}), 400
    if not VERIFICATION_TOKEN:
        return jsonify({"error": "Server missing EBAY_VERIFICATION_TOKEN"}), 500
    if not EXPECTED_ENDPOINT_URL:
        return jsonify({"error": "Server missing EBAY_ENDPOINT_URL"}), 500

    response_hash = build_challenge_response(
        challenge_code=challenge_code,
        verification_token=VERIFICATION_TOKEN,
        endpoint_url=EXPECTED_ENDPOINT_URL,
    )
    return jsonify({"challengeResponse": response_hash}), 200


@app.post('/ebay/deletion')
def receive_notification():
    # Acknowledge deletion notifications. In a fuller implementation you would
    # inspect the payload and remove any stored eBay-derived user data.
    payload = request.get_json(silent=True) or {}
    app.logger.info('Received eBay deletion notification: %s', payload)
    return '', 204


@app.get('/')
def healthcheck():
    return jsonify({"ok": True, "service": "ebay-deletion-endpoint"}), 200


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '10000'))
    app.run(host='0.0.0.0', port=port)
