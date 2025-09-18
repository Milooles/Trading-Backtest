rr = input.float(18.0, 'RR', minval = 1, group = STRATEGY)
useTP = input.bool(false, "Use TP", group = STRATEGY)
useTSL = input.bool(false, "Use Trailing SL", group = STRATEGY)
tslLookback = input.int(10, 'Trailing SL Lookback', minval = 1, group = STRATEGY)
tslAtrLen = input.int(14, 'Trailing SL ATR Length', minval = 1, group = STRATEGY)
tslAtrMul = input.float(2.0, 'Trailing SL ATR Multi.', group = STRATEGY)

lengthInput             = input.int(    20,         'Length',           minval = 1, group = INDICATOR)
reactivityInput         = input.float(  50,         'Expansion %',      minval = 0, maxval = 100, group = INDICATOR) / 100
sourceInput             = input.source( close,      'Source', group = INDICATOR)

var float max           = sourceInput
var float min           = sourceInput
var int trend           = 0

//! UPPER AND LOWER DONCHIAN
float upper = ta.highest(sourceInput, lengthInput)
float lower = ta.lowest(sourceInput, lengthInput)

max     := math.max(sourceInput, max + nz(upper - upper[1]) - nz(math.max(lower[1] - lower, 0)) * reactivityInput)
min     := math.min(sourceInput, min + nz(lower - lower[1]) + nz(math.max(upper - upper[1], 0)) * reactivityInput)
trend   := min != lower and min[1] == lower[1] ? 1 : max != upper and max[1] == upper[1] ? -1 : trend

float expansionSource = trend == 1 ? upper : lower

plot_max1 = plot(upper, 'Upper', color = RED)//, display = display.none, editable = false)
plot_min1 = plot(lower, 'Lower', color = GREEN)//, display = display.none, editable = false)
plot_max2 = plot(max, 'Upper Expansion', color = RED, display = display.none)
plot_min2 = plot(min, 'Lower Expansion', color = GREEN, display = display.none)

plot(expansionSource, 'Expansion Source',
  color = trend != trend[1] ? na : trend == 1 ? color.new(GREEN, 50) : color.new(RED, 50),
  style = plot.style_cross
  )

pivots = trend > trend[1] ? 1 : trend < trend[1] ? -1 : na

plot(pivots == 1 ? lower : pivots == -1 ? upper : na, 'Trend Dot', trend == 1 ? GREEN : RED, 2, style = plot.style_circles) //   offset = -1

ATR = ta.atr(tslAtrLen)

var float TP = na
var float trailingStopLoss = na
float longTSL = ta.highest(low, tslLookback) - (tslAtrMul * ATR)
float shortTSL = ta.lowest(high, tslLookback) + (tslAtrMul * ATR)

bool longCond = pivots == 1 and lower[1] >= low[1]//, low[2])//, low[3])
bool shortCond = pivots == -1 and upper[1] <= high[1]//, high[2])//, high[3])

if longCond
    ENTRY = close
    SL = low
    UNIT = ENTRY - SL
    TP := ENTRY + UNIT * rr

    strategy.entry('Long', strategy.long)
    strategy.exit('Long Exit', 'Long', stop = SL, limit = useTP ? TP : na)

else if shortCond
    ENTRY = close
    SL = high
    UNIT = ENTRY - SL
    TP := ENTRY + UNIT * rr

    strategy.entry('Short', strategy.short)
    strategy.exit('Short Exit', 'Short', stop = SL, limit = useTP ? TP : na)

if useTSL
    if strategy.position_size > 0 // long
        if na(trailingStopLoss) or longTSL > trailingStopLoss
            trailingStopLoss := longTSL

        strategy.exit('Long Exit', 'Long', stop = trailingStopLoss, limit = useTP ? TP : na)

    else if strategy.position_size < 0 // short
        if na(trailingStopLoss) or shortTSL < trailingStopLoss
            trailingStopLoss := shortTSL

        strategy.exit('Short Exit', 'Short', stop = trailingStopLoss, limit = useTP ? TP : na)

    else if strategy.position_size == 0
        trailingStopLoss := na


plot(useTSL ? trailingStopLoss : na, title = "Trailing Stop loss", color = RED, style = plot.style_linebr)

// Area fills
fill(plot_max1, plot_max2, upper, max, color.new(RED, 70), color.new(RED, 50), title = 'Bearish Cloud Gradient')
fill(plot_min1, plot_min2, min, lower, color.new(GREEN, 50), color.new(GREEN, 70), title = 'Bullish Cloud Gradient')
