# ── state.py ─────────────────────────────────────────────────────────────
# Tracks each user's current position in the menu flow.
# Uses an in-memory dict — fast and simple for development.
# For production, swap this out with Redis or a SQLite DB.

user_states = {}  # { phone_number: "main" | "support" | "new" }


def get_state(phone_number: str) -> str:
    """Return the current state for a user. Defaults to 'new' on first contact."""
    return user_states.get(phone_number, "new")


def set_state(phone_number: str, state: str):
    """Save the new state for a user."""
    user_states[phone_number] = state


def reset_state(phone_number: str):
    """Reset a user back to the beginning (useful for testing)."""
    user_states[phone_number] = "new"