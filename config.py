from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

ADMIN_IDS = [123456789, ]

DATA_FOLDER = "data/"
UPLOAD_FOLDER = "uploads/"