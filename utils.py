import requests
import pandas as pd
from pandas import DataFrame
from themes import Theme
from datetime import date, timedelta
from lightweight_charts import Chart

API_KEY = "5AiNUTDqKJFICcqgAMNSBh9vpy2oKdDg"

def daysAgo(days: int):
    return (date.today() - timedelta(days=days)).isoformat()

def fetchStockData(ticker: str, startDate: str, endDate: str, interval: str = "5m"):
    intervalKey = {
        "m": "minute",
        "h": "hour",
        "d": "day",
        "mo": "month",
        "y": "year"
    }

    match = re.match(r"(\d+)([a-zA-Z]+)", interval)

    url = f"https://api.polygon.io/v2/aggs/ticker/{ticker}/range/{match.group(1)}/{intervalKey[match.group(2)]}/{startDate}/{endDate}"
    params = {
        "apiKey": API_KEY,
        "adjusted": "true",  # get adjusted aggregates
        "sort": "asc",
        "limit": 50000       # max per page for aggregates
    }

    rows = []
    next_url = url

    with requests.Session() as s:
        while next_url:
            # For the first request, send full params; for pagination, next_url
            # from Polygon may contain a cursor and other params, so only add apiKey
            if next_url == url:
                r = s.get(next_url, params=params, timeout=60)
            else:
                r = s.get(next_url, params={"apiKey": API_KEY}, timeout=60)

            try:
                r.raise_for_status()
            except requests.HTTPError:
                if r.status_code == 429:
                    # print("Rate limit exceeded")
                    break
                # Helpful error dump if something goes wrong
                print("Status:", r.status_code)
                try:
                    print("Body:", r.json())
                except Exception:
                    print("Body (text):", r.text[:1000])
                raise

            data = r.json()
            rows.extend(data.get("results", []))
            next_url = data.get("next_url")  # may be None when done

    df = pd.DataFrame(rows)
    stockData = None
    if not df.empty:
        df["ts"] = pd.to_datetime(df["t"], unit="ms", utc=True, dayfirst=True).dt.strftime("%d-%m-%Y %H:%M:%S")
        stockData = df.rename(columns={"ts": "date", "o":"open","h":"high","l":"low","c":"close","v":"volume"})[
            ["date", "open", "high", "low", "close", "volume"]
        ]
        # stockData["ts"] = stockData["ts"].dt.tz_convert("America/New_York")
        # stockData.set_index("ts", inplace=True)
    # else:
    #     print("No results returned.")

    return stockData

def theme(chart: Chart, theme: Theme):
    chart.layout(background_color=theme.bgColour, text_color=theme.textColour, font_size=theme.fontSize)
    chart.grid(vert_enabled=True, horz_enabled=True, color=theme.gridColour, style="dotted")

    chart.candle_style(
        up_color=theme.upColour,
        down_color=theme.downColour,
        border_up_color=theme.upBorderColour,
        border_down_color=theme.downBorderColour,
        wick_up_color=theme.upWickColour,
        wick_down_color=theme.downWickColour
    )

    # chart.crosshair

    chart.volume_config(
        scale_margin_top=0.9,
        scale_margin_bottom=0.0,
        up_color = theme.upColour,
        down_color = theme.downColour
    )

    chart.legend(visible = True, ohlc = True, percent = True, color = theme.textColour)

def formatDf(df: DataFrame):
    df["time"] = pd.to_datetime(df["openTime"], unit="ms", utc=True)
    df = df[["time","open","high","low","close","volume"]].astype({"open":float,"high":float,"low":float,"close":float,"volume":float})
    return df

def Binance(symbol="BTCUSDT", interval="5m", start=None, end=None, limit=1000):
    BASE = "https://data-api.binance.vision/api/v3/klines"

    params = {"symbol": symbol, "interval": interval, "limit": limit}
    if start: params["startTime"] = int(start.timestamp() * 1000)  # ms
    if end:   params["endTime"]   = int(end.timestamp() * 1000)

    r = requests.get(BASE, params=params, timeout=30)
    r.raise_for_status()
    cols = ["openTime","open","high","low","close","volume","closeTime","qav","trades","tbbav","tbqav","ignore"]
    df = DataFrame(r.json(), columns=cols)
    return formatDf(df)
