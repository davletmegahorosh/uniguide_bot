import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
ADMIN_ID = int(os.getenv("ADMIN_ID", 1154757842))
DB_PATH = "data/uniguide.db"
FAQ_PATH = "data/faq.json"

