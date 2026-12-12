class Position:
    def __init__(self, stock, shares):
        self.stock = stock
        self.shares = shares

    def value(self):
        return self.stock.value_of(self.shares)