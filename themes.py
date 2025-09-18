class Theme:
    def __init__(self, upColour: str, downColour: str, upBorderColour: str, downBorderColour: str, upWickColour: str, downWickColour: str, bgColour: str, textColour: str, fontSize: int, gridColour: str):
        self.upColour = str(upColour)
        self.downColour = str(downColour)
        self.upBorderColour = str(upBorderColour)
        self.downBorderColour = str(downBorderColour)
        self.upWickColour = str(upWickColour)
        self.downWickColour = str(downWickColour)
        self.bgColour = str(bgColour)
        self.textColour = str(textColour)
        self.fontSize = str(fontSize)
        self.gridColour = str(gridColour)

Light = Theme(
    upColour = "#079981",
    downColour = "#000000",
    upBorderColour = "#079981",
    downBorderColour = "#000000",
    upWickColour = "#079981",
    downWickColour = "#000000",

    bgColour = "#ffffff",
    textColour = "#000000",
    fontSize = 12,
    gridColour = "#c5cbce80"
)

Nord = Theme(
    upColour = "#83c5be", downColour = "#064789",
    upBorderColour = "#83c5be", downBorderColour = "#064789",
    upWickColour = "#83c5be", downWickColour = "#064789",

    bgColour = "#ebf2fa",
    textColour = "#333",
    fontSize = 12,
    gridColour = "#c5cbce80"
)
