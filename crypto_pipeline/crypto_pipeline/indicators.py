import pandas as pd
from config import MA_SHORT, MA_MEDIUM, MA_LONG


def calculate_ma_ohlc(candles: list) -> pd.DataFrame:
    closes = [c["close"] for c in candles]
    df = pd.DataFrame({"close": closes})
    df["ma_7"]  = df["close"].rolling(window=MA_SHORT,  min_periods=1).mean()
    df["ma_25"] = df["close"].rolling(window=MA_MEDIUM, min_periods=1).mean()
    df["ma_99"] = df["close"].rolling(window=MA_LONG,   min_periods=1).mean()
    return df


def get_summary_ohlc(candles: list) -> dict:
    if not candles:
        return {}
    first_open = candles[0]["open"]
    last_close = candles[-1]["close"]
    high = max(c["high"] for c in candles)
    low  = min(c["low"]  for c in candles)
    change_pct = ((last_close - first_open) / first_open) * 100
    return {
        "close":      last_close,
        "high":       high,
        "low":        low,
        "change_pct": round(change_pct, 2),
        "count":      len(candles)
    }