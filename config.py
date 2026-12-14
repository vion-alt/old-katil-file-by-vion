import os

# ---- Credentials (hardcoded as requested; env vars override if set) ----
OWNER_ID = int(os.getenv("OWNER_ID", "7078531417"))
BOT_TOKEN = os.getenv("BOT_TOKEN", "9115031998:AAHqupUNEyiOdSu7YxtEK9GYtechb-L8sVs")

# Log bot: a second bot that posts events/errors to the owner and to users with /access
LOG_BOT_TOKEN = os.getenv("LOG_BOT_TOKEN", "9070798553:AAFtbGUGm-ZoFpee3Hf2HHsLWbjznsy5fdU")

# Session bot: a third bot that sends each user their own saved Instagram session IDs (create it in BotFather)
SESSION_BOT_TOKEN = os.getenv("SESSION_BOT_TOKEN", "8425071096:AAGyPIIHZ0RlN2SgA0Lslgo3ILbFaDqT9pU")

# ---- Behaviour ----
AUTODELETE_SECS = 5      # command answers are deleted after this many seconds (not !menu / !ping / !status)
DEFAULT_DELAY = 0.1      # seconds between replies
POLL_INTERVAL = 0.2      # seconds between Instagram inbox checks
MIN_DELAY = 0.0
SEND_WORKERS = 3         # parallel senders for !swipe / !attack (higher = faster, riskier)

# Where state/session live. On Railway/Docker point this at a persistent volume.
DATA_DIR = os.getenv("DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
os.makedirs(DATA_DIR, exist_ok=True)
STATE_FILE = os.path.join(DATA_DIR, "state.json")
ACCOUNTS_DIR = os.path.join(DATA_DIR, "accounts")
os.makedirs(ACCOUNTS_DIR, exist_ok=True)

# Shown to users whose timed access expired, so they know who to ask. Without it the bot looks the owner up itself.
OWNER_USERNAME = os.getenv("OWNER_USERNAME", "k4t1l")
