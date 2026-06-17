BUSINESS_NAME = "FRANK Developes"

GREETINGS = {"hi", "hello", "hey", "start", "menu", "hii", "helo", "howdy", "good morning", "good afternoon", "good evening"}

# ── Main Menu ────────────────────────────────────────────────────────────
MAIN_MENU = f"""👋 Welcome onboard to *{BUSINESS_NAME}*!

We're glad you're here. Please choose an option:

1️⃣  Pricing
2️⃣  Customer Support
3️⃣  Business Hours
4️⃣  Contact Us
5️⃣  About Us

Reply with a number *(1–5)*."""


# ── Menu Replies ─────────────────────────────────────────────────────────
REPLY_PRICING = """💰 *Pricing Plans*

Here's what we offer:

🔹 *Starter Plan* — KES 1500/month
   Ideal for individuals & small projects

🔸 *Business Plan* — KES 3,000/month
   Best for growing teams & businesses

🏢 *Enterprise Plan* — Contact Sales
   Custom solutions for large organizations

To get a custom quote or upgrade, reply:
👉 *2* for Customer Support
👉 *4* for our contact details

Reply *0* to return to the main menu."""

REPLY_SUPPORT = """🛠️ *Customer Support*

We're here to help! Choose an option:

👨‍💼 *A* — Talk to a Human Agent
📧 *B* — Send us an Email
🔁 *0* — Back to Main Menu

How would you like to proceed?"""

REPLY_SUPPORT_AGENT = """👨‍💼 *Connecting you to a human agent...*

Our support team has been notified and will reach out to you shortly on this number.

⏱️ Expected response time: *Within 2 hours*

For urgent issues:
📞 Call us: +254 700 000 000
📧 Email: support@tcoondevops.com

Reply *0* to return to the main menu."""

REPLY_SUPPORT_EMAIL = """📧 *Email Support*

Send your issue or inquiry to:
✉️  *support@tcoondevops.com*

Please include:
• Your name
• A description of the issue
• Any screenshots (if applicable)

We typically respond within *24 hours*.

Reply *0* to return to the main menu."""

REPLY_HOURS = """🕐 *Business Hours*

Here's when we're available:

📅 Monday – Friday:  *8:00 AM – 6:00 PM*
📅 Saturday:         *9:00 AM – 1:00 PM*
📅 Sunday:           *Closed*

🌍 All times are in *East Africa Time (EAT)*

For urgent matters outside business hours:
📧 support@tcoondevops.com

Reply *0* to return to the main menu."""

REPLY_CONTACT = """📍 *Contact Us*

We'd love to hear from you!

📞 *Phone:*    +254 700 000 000
📧 *Email:*    info@tcoondevops.com
🌐 *Website:*  www.tcoondevops.com
📌 *Location:* Nairobi, Kenya

🔗 Follow us:
• LinkedIn: linkedin.com/company/tcoondevops
• Twitter:  @tcoondevops

Reply *0* to return to the main menu."""

REPLY_ABOUT = f"""ℹ️ *About {BUSINESS_NAME}*

We are a leading technology company based in *Nairobi, Kenya*, delivering world-class DevOps and software solutions.

🚀 *Our Services:*
✅ DevOps & CI/CD Automation
✅ Cloud Infrastructure (AWS, GCP, Azure)
✅ Software Development
✅ System Monitoring & Maintenance
✅ IT Consulting & Support

🎯 *Our Mission:*
To empower businesses through reliable, scalable, and innovative technology solutions.

🌍 Serving clients across East Africa and beyond.

Reply *0* to return to the main menu."""

INVALID_INPUT = """❓ *I didn't quite get that.*

Please reply with a number from the menu below:

""" + MAIN_MENU


# ── State Machine ─────────────────────────────────────────────────────────
# States: "main", "support"

def get_response(user_text: str, state: str, from_number: str):
    """
    Returns (reply_text, next_state)
    """
    text = user_text.strip().lower()

    # ── Always go back to main menu on "0" ──
    if text == "0":
        return MAIN_MENU, "main"

    # ── Greeting → show main menu ──
    if text in GREETINGS or state == "new":
        return MAIN_MENU, "main"

    # ── Support sub-menu ──
    if state == "support":
        if text == "a":
            return REPLY_SUPPORT_AGENT, "main"
        elif text == "b":
            return REPLY_SUPPORT_EMAIL, "main"
        else:
            return "Please reply *A* to talk to an agent, *B* for email, or *0* to go back.", "support"

    # ── Main menu selections ──
    if state == "main":
        if text == "1":
            return REPLY_PRICING, "main"
        elif text == "2":
            return REPLY_SUPPORT, "support"
        elif text == "3":
            return REPLY_HOURS, "main"
        elif text == "4":
            return REPLY_CONTACT, "main"
        elif text == "5":
            return REPLY_ABOUT, "main"
        else:
            return INVALID_INPUT, "main"

    # ── Fallback ──
    return MAIN_MENU, "main"