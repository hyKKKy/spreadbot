from dataclasses import dataclass

@dataclass
class SpreadData:
    buyPrice: float
    sellPrice: float
    amount: float