import utils, themes
from lightweight_charts import Chart
from pandas import DataFrame
from numpy import maximum, minimum


def mathMax(a, b):
    return a if a > b else b
def mathMin(a, b):
    return a if a < b else b

class Source:
    close = "close"
    open = "open"
    high = "high"
    low = "low"

TICKER = "BTCUSD"

CloudLength : int = 10
CloudReactivity : float = 0.5
CloudSource : str = Source.close

def nz(source, replacement = 0):
    return source if source is not None else replacement

def plot(chart: Chart, func: tuple[DataFrame, str], colour: str = "#0000ff", width: int = 2):
    data = func[0]
    name = func[1]
    series = chart.create_line(name=name, color=colour, width=width)
    series.set(data)

upper : DataFrame
lower : DataFrame
max : DataFrame
min : DataFrame

def Upper(data: DataFrame):
    global upper
    upper = DataFrame({
        "time": data.time,
        "Upper": data[CloudSource].rolling(CloudLength).max()
    })
    return (upper, "Upper")

def Lower(data: DataFrame):
    global lower
    lower = DataFrame({
        "time": data.time,
        "Lower": data[CloudSource].rolling(CloudLength).min()
    })
    return (lower, "Lower")

def Max(data: DataFrame):
    # @ 7:05
    # max = 115409.88
    # upper = 115451.99 upper[1] = 115451.99
    # lower 115273.11 lower[1] = 115273.11

    global max
    max = DataFrame({
        "time": data.time,
        "Max": data[CloudSource] +
            maximum(
                data[CloudSource] + nz(upper.Upper - upper.Upper.shift(-1)) - nz(maximum(lower.Lower.shift(-1) - lower.Lower, 0)) * CloudReactivity,
                0.0
            )
    })
    return (max, "Max")

if __name__ == '__main__':
    chart = Chart(title=TICKER, width=1200, height=700, toolbox=True)
    utils.theme(chart, themes.Light)

    chartData = utils.Binance()
    chart.set(chartData)

    plot(chart=chart, func=Upper(chartData), colour="#F23645", width=2)
    plot(chart=chart, func=Lower(chartData), colour="#089981", width=2)
    # plot(chart=chart, func=Max(chartData), colour="#0000ff", width=2)

    print(upper)

    chart.show(block=True)
