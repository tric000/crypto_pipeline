import requests
from datetime import datetime
from config import VS_CURRENCY, API_URL, TIMEFRAMES


def search_coin(query: str) -> list:
    url = "https://api.coingecko.com/api/v3/search"
    try:
        response = requests.get(url, params={"query": query}, timeout=10)
        response.raise_for_status()
        results = response.json().get("coins", [])
        return [{"id": c["id"], "name": c["name"], "symbol": c["symbol"].upper()} for c in results[:5]]
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Search failed: {e}")
        return []


def fetch_ohlc(coin_id: str, timeframe: str) -> list:
    days = TIMEFRAMES[timeframe]["days"]
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/ohlc"
    params = {"vs_currency": VS_CURRENCY, "days": days}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        raw = response.json()
        candles = []
        for entry in raw:
            candles.append({
                "timestamp": datetime.fromtimestamp(entry[0] / 1000),
                "open":  entry[1],
                "high":  entry[2],
                "low":   entry[3],
                "close": entry[4]
            })
        print(f"[OHLC] Loaded {len(candles)} candles for {coin_id} ({timeframe})")
        return candles
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Failed to fetch OHLC: {e}")
        return []


def fetch_current_price(coin_id: str) -> dict:
    params = {"ids": coin_id, "vs_currencies": VS_CURRENCY}
    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        price = data[coin_id][VS_CURRENCY]
        timestamp = datetime.now()
        print(f"[{timestamp.strftime('%H:%M:%S')}] {coin_id}: ${price:,.2f}")
        return {"price": price, "timestamp": timestamp}
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Failed to fetch price: {e}")
        return None