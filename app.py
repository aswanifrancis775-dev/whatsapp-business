import os
import logging
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from whatsapp import send_message
from responses import get_response
from state import get_state, set_state

load_dotenv()

app = Flask(__name__)

# ── Logging Setup ───────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),   # logs saved to bot.log
        logging.StreamHandler()           # also prints to terminal
    ]
)
logger = logging.getLogger(__name__)

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "mysecrettoken")


# ── Webhook Verification (Meta calls this once during setup) ────────────
@app.route("/webhook", methods=["GET"])
def verify_webhook():
    mode      = request.args.get("hub.mode")
    token     = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        logger.info("✅ Webhook verified successfully.")
        return challenge, 200

    logger.warning("❌ Webhook verification failed.")
    return "Forbidden", 403


# ── Receive Messages ─────────────────────────────────────────────────────
@app.route("/webhook", methods=["POST"])
def receive_message():
    data = request.get_json()

    try:
        changes = data["entry"][0]["changes"][0]["value"]

        # Ignore delivery/read status updates
        if "messages" not in changes:
            return jsonify({"status": "ok"}), 200

        message     = changes["messages"][0]
        from_number = message["from"]
        msg_type    = message["type"]

        if msg_type != "text":
            send_message(from_number, "Sorry, I can only handle text messages right now. 😊\n\nSend *Hi* to see the menu.")
            return jsonify({"status": "ok"}), 200

        user_text = message["text"]["body"].strip()
        logger.info(f"📩 Message from {from_number}: {user_text}")

        # Get current menu state for this user
        current_state = get_state(from_number)

        # Build reply and determine next state
        reply, next_state = get_response(user_text, current_state, from_number)

        # Save the new state
        set_state(from_number, next_state)

        # Send reply
        send_message(from_number, reply)
        logger.info(f"📤 Replied to {from_number} | state: {current_state} → {next_state}")

    except (KeyError, IndexError) as e:
        logger.error(f"⚠️  Error parsing incoming message: {e}")

    return jsonify({"status": "ok"}), 200


# ── Health Check ─────────────────────────────────────────────────────────
@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "TCOON DevOps WhatsApp Bot is running 🚀"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)