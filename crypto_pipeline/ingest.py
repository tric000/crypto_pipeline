import requests
import psycopg2
from datetime import datetime

# --- CONFIG ---
DB_CONFIG = {
    "host": "localhost",
    "database": "crypto_db",
    "user": "postgres",
    "password": "your_password",
    "port": 5432
}

COINS = ["bitcoin", "ethereum", "solana", "binancecoin"]  # add more if you want

# --- FETCH FROM COINGECKO ---
def fetch_prices(coins: list) -> list:
    ids = ",".join(coins)
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": ids,
        "vs_currencies": "usd",
        "include_24hr_change": "true",
        "include_24hr_vol