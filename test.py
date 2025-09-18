# @ 7:05
_max = 115409.88
upper = [115451.99, 115451.99]
lower = [115273.11, 115273.11]
close = 115355.49

M = max(close, close + (upper[0] - upper[1]) - (max(lower[1] - lower[0], 0)) * 0.5)
print(M)
