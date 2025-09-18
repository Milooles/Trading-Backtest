import math
import utils
from datetime import datetime, timedelta
import pandas as pd
import requests
import json
import time

ticker = "X:BTCUSD"
days = 30*6
startDate = datetime.now() - timedelta(days=days)

DATA = None

# data = pd.read_csv("BTCUSD copy.csv")
# dt = pd.to_datetime(data['date'], dayfirst=True, errors='raise')
# data['date'] = dt.dt.strftime('%Y-%m-%d %H:%M:%S')
# data.to_csv("BTCUSD copy.csv", index=False)

for i in range(math.floor(days / 60)):
    data = None
    while data is None:
        print(f'Collecting from Day {60 * i} to {60 * (i + 1)}')
        data = utils.fetchStockData(ticker, startDate=(startDate + timedelta(days=60 * i)).strftime("%Y-%m-%d"), endDate=(startDate + timedelta(days=60 * (i + 1))).strftime("%Y-%m-%d"), interval="5m")
        if data is None:
            time.sleep(20)

    dt = pd.to_datetime(data['date'], dayfirst=True, errors='raise')
    data['date'] = dt.dt.strftime('%Y-%m-%d %H:%M:%S')
    DATA = pd.concat([DATA, data], ignore_index=True)

    print(f'Collected from Day {60 * i} to {60 * (i + 1)}')

DATA.to_csv(f"{ticker}.csv", index=False)

tickerData = requests.get("https://api.polygon.io/v3/reference/tickers?market=crypto&active=true&order=asc&limit=100&sort=ticker&apiKey=XlY5yx20Jr0sNEsuYpLQjWSyplPLdap6").json()['results']
for ticker in tickerData:
    if 'BTC' in ticker['ticker']:
        print(ticker['ticker'])
