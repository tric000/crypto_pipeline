VS_CURRENCY = "usd"
API_URL = "https://api.coingecko.com/api/v3/simple/price"
INTERVAL_SECONDS = 60

MA_SHORT = 7
MA_MEDIUM = 25
MA_LONG = 99

TIMEFRAMES = {
    "1H":  {"days": 1,  "label": "1 Hour",  "date_fmt": "%b %d %H:%M"},
    "1D":  {"days": 30, "label": "30 Days", "date_fmt": "%b %d"},
}

DEFAULT_TIMEFRAME = "1H"

COIN_COLORS = {
    "bitcoin":  "#F7931A",
    "ethereum": "#627EEA",
    "solana":   "#9945FF"
}

MA_COLORS = {
    "ma_short":  "#00BFFF",
    "ma_medium": "#FFD700",
    "ma_long":   "#FF6347"
}

CANDLE_UP   = "#00c87a"
CANDLE_DOWN = "#ff4444"