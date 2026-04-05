def calculate_spread(buy_price: float, sell_price: float, amount: float) -> dict[str, float]:
    if buy_price <= 0 or sell_price <= 0 or amount <= 0:
        raise ValueError("Buy price, sell price, and amount must be greater than zero.")
    
    if sell_price <= buy_price:
        sell_price, buy_price = buy_price, sell_price

    buy_cost = buy_price * amount
    sell_revenue = sell_price * amount
    profit = sell_revenue - buy_cost
    spread_percent = (profit / buy_cost) * 100

    return {
        "profit": round(profit, 2),
        "spread_percent": round(spread_percent, 2),
    }
