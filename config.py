import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID", "123456789")  
# CHANNEL_ID = os.getenv("CHANNEL_ID", "@your_channel")  