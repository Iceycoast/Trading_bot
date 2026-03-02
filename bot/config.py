import os 
from dotenv import load_dotenv

load_dotenv()

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")
BASE_URL = os.getenv("BASE_URL", "https://testnet.binancefuture.com")

if not BINANCE_API_KEY or not BINANCE_SECRET_KEY:
    raise ValueError("Binance API credentials not found in enviornment variables.")

