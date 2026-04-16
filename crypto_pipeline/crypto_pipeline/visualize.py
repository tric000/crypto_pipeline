import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.dates as mdates
from matplotlib.widgets import Button
from fetch import fetch_ohlc
from indicators import calculate_ma_ohlc, get_summary_ohlc
from config import MA_COLORS, COIN_COLORS, CANDLE_UP, CANDLE_DOWN, TIMEFRAMES, DEFAULT_TIMEFRAME


def get_coin_color(coin_id):
    return COIN_COLORS.get(coin_id, "#ffffff")


def draw_candles(ax, candles):
    if not candles:
        return
    timestamps = [c["timestamp"] for c in candles]
    if len(timestamps) > 1:
        delta = (timestamps[1] - timestamps[0]).total_seconds() / 86400
        width = delta * 0.6
    else:
        width = 0.02

    for c in candles:
        t = mdates.date2num(c["timestamp"])
        o, h, l, cl = c["open"], c["high"], c["low"], c["close"]
        color = CANDLE_UP if cl >= o else CANDLE_DOWN
        ax.plot([t, t], [l, h], color=color, linewidth=0.8, zorder=2)
        body_bottom = min(o, cl)
        body_height = abs(cl - o) if abs(cl - o) > 0 else (h - l) * 0.01
        rect = mpatches.FancyBboxPatch(
            (t - width / 2, body_bottom), width, body_height,
            boxstyle="square,pad=0",
            facecolor=color, edgecolor=color,
            linewidth=0.5, zorder=3
        )
        ax.add_patch(rect)


def build_chart(coin: dict, coin_id: str):
    state = {"timeframe": DEFAULT_TIMEFRAME, "candles": []}

    fig = plt.figure(figsize=(14, 7), facecolor="#0d0d0d")
    fig.suptitle(f"Crypto Tick Chart — {coin['name']} ({coin['symbol']})",
                 color="white", fontsize=13, fontweight="bold")

    ax = fig.add_axes([0.06, 0.18, 0.92, 0.72])

    btn_axes = {}
    btn_objects = {}
    positions = {"1H": 0.06, "1D": 0.14}
    for tf, xpos in positions.items():
        bax = fig.add_axes([xpos, 0.04, 0.06, 0.06])
        btn = Button(bax, tf, color="#1a1a1a", hovercolor="#333333")
        btn.label.set_color("white")
        btn.label.set_fontsize(9)
        btn_axes[tf] = bax
        btn_objects[tf] = btn

    btn_objects["1H"].on_clicked(lambda e: load_data("1H"))
    btn_objects["1D"].on_clicked(lambda e: load_data("1D"))

    def style_ax():
        ax.set_facecolor("#1a1a1a")
        ax.tick_params(colors="gray", labelsize=8)
        ax.grid(True, color="#2a2a2a", linewidth=0.5, zorder=0)
        for spine in ax.spines.values():
            spine.set_color("#444")

    def load_data(tf):
        candles = fetch_ohlc(coin_id, tf)
        state["candles"] = candles
        state["timeframe"] = tf
        redraw()

    def redraw():
        ax.cla()
        style_ax()
        candles = state["candles"]
        tf = state["timeframe"]

        if not candles:
            ax.set_title("No data", color="gray", fontsize=10, loc="left")
            fig.canvas.draw_idle()
            return

        draw_candles(ax, candles)
        df = calculate_ma_ohlc(candles)
        summary = get_summary_ohlc(candles)
        timestamps = [c["timestamp"] for c in candles]

        ax.plot(timestamps, df["ma_7"],  color=MA_COLORS["ma_short"],  linewidth=0.9, linestyle="--", alpha=0.85, label="MA7")
        ax.plot(timestamps, df["ma_25"], color=MA_COLORS["ma_medium"], linewidth=0.9, linestyle="--", alpha=0.85, label="MA25")
        ax.plot(timestamps, df["ma_99"], color=MA_COLORS["ma_long"],   linewidth=0.9, linestyle="--", alpha=0.7,  label="MA99")

        title = (f"{coin['symbol']}   ${summary['close']:,.2f}   "
                 f"H: ${summary['high']:,.2f}   L: ${summary['low']:,.2f}   "
                 f"Candles: {summary['count']}   [{TIMEFRAMES[tf]['label']}]")
        ax.set_title(title, color="white", fontsize=9, loc="left", pad=6)

        change_color = "#00ff88" if summary["change_pct"] >= 0 else "#ff4444"
        change_sign = "+" if summary["change_pct"] >= 0 else ""
        ax.annotate(f"{change_sign}{summary['change_pct']}%",
                    xy=(1, 1), xycoords="axes fraction", fontsize=10,
                    color=change_color, ha="right", va="top",
                    xytext=(-8, -8), textcoords="offset points", fontweight="bold")

        ax.legend(loc="lower left", fontsize=7, facecolor="#1a1a1a",
                  edgecolor="#333", labelcolor="white", framealpha=0.8)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.2f}"))
        ax.xaxis.set_major_formatter(mdates.DateFormatter(TIMEFRAMES[tf]["date_fmt"]))
        ax.xaxis_date()
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=20, ha="right", color="gray", fontsize=7)

        for t, bax in btn_axes.items():
            bax.set_facecolor("#F7931A" if t == tf else "#1a1a1a")
            btn_objects[t].label.set_color("black" if t == tf else "white")

        fig.canvas.draw_idle()

    style_ax()
    load_data(DEFAULT_TIMEFRAME)
    plt.show()