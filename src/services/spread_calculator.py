def parse_number(value: str | float) -> float:
    normalized_value = str(value).strip().replace(",", ".")

    try:
        return float(normalized_value)
    except ValueError as exc:
        raise ValueError(f"Invalid number: {value}") from exc


def calculate_spread(
    buy_price: str | float,
    sell_price: str | float,
    amount: str | float,
) -> dict[str, float]:
    buy_price_value = parse_number(buy_price)
    sell_price_value = parse_number(sell_price)
    amount_value = parse_number(amount)

    if buy_price_value <= 0 or sell_price_value <= 0 or amount_value <= 0:
        raise ValueError("Buy price, sell price, and amount must be greater than zero.")

    if sell_price_value <= buy_price_value:
        sell_price_value, buy_price_value = buy_price_value, sell_price_value

    buy_cost = buy_price_value * amount_value
    sell_revenue = sell_price_value * amount_value
    profit = sell_revenue - buy_cost
    spread_percent = (profit / buy_cost) * 100

    return {
        "profit": round(profit, 2),
        "spread_percent": round(spread_percent, 2),
    }
