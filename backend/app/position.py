from decimal import Decimal


class Position:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.quantity = 0
        self.average_cost = Decimal("0")

    def buy(self, quantity: int, price: Decimal) -> None:
        if quantity <= 0:
            raise ValueError("Buy quantity must be greater than 0")
        if price <= 0:
            raise ValueError("Buy price of the share must be greater than 0")
        
        total_cost = self.quantity * self.average_cost + quantity * price
        self.average_cost = total_cost / (self.quantity + quantity)
        self.quantity += quantity

    def sell(self, quantity: int, price: Decimal) -> Decimal:
        if quantity <= 0:
            raise ValueError("Sell quantity must be greater than 0")
        if price <= 0:
            raise ValueError("Sell price must be greater than 0")
        if quantity > self.quantity:
            raise ValueError(f"Cannot sell {quantity} shares of {self.symbol}: only {self.quantity} held")

        realized_pnl = (price - self.average_cost) * quantity
        self.quantity -= quantity

        # resetting average cost in case the user has sold all shares of this stock
        if self.quantity == 0:
            self.average_cost = Decimal("0")

        return realized_pnl