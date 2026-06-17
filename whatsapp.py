import os
import requests
import logging

logger = logging.getLogger(__name__)

ACCESS_TOKEN    = os.getenv("EAASbvAm2qZAsBRjJLxH4jfxreAuCx83BrNN5aRZCSOY7QwTYonbDrKmK22a8s9GRgakpCN1hDIZCfJdpRQGp09XhLxcffRuSe7gZBUuGdSLPHXZCN2Ia2nflc3pekziZATPQNuMcqLEUZARhlUfZBKbFWcZBbCOJSzpZCNl8wF1gs4kiZBUSTzW8467CaOw365coZBTdEA4SXZA46MMkyUHfKmOsZBE7WRnpSPsd57fZAYZBKMZCobtpi9yCqWizxWGoZAjbwat5CXqlHw6rKGZALRZB9Noo5nDMDxMN", "")
PHONE_NUMBER_ID = os.getenv("1195522406967813", "")
API_URL         = f"https://graph.facebook.com/v19.0/{1195522406967813}/messages"


def send_message(to: str, text: str) -> bool:
    """
    Send a WhatsApp text message to a phone number.
    Returns True on success, False on failure.
    """
    # Reload token in case .env was updated
    access_token = os.getenv("ACCESS_TOKEN", ACCESS_TOKEN)

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type":  "application/json",
    }
    payload = {
        "messaging_product": "whatsapp",
        "recipient_type":    "individual",
        "to":                to,
        "type":              "text",
        "text": {
            "preview_url": False,
            "body":        text
        },
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=10)

        logger.info(f"📨 Meta API response: {response.status_code} — {response.text}")
        if response.status_code == 200:
            logger.info(f"✅ Message sent to {to}")
            return True
        else:
            logger.error(f"❌ Failed to send to {to}: {response.status_code} — {response.text}")
            return False

    except requests.exceptions.RequestException as e:
        logger.error(f"🔴 Network error sending to {to}: {e}")
        return False