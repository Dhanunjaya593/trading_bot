import os
from dotenv import load_dotenv

load_dotenv()
print("API Key loaded:", bool(os.getenv("BINANCE_API_KEY")))
print("Secret loaded:", bool(os.getenv("BINANCE_API_SECRET")))
