import pandas as pd

class Portfolio:
    def __init__(self, name):
        self.name = name
        self.positions = []
    def add_position(self, position):
        self.positions.append(position)
    def total_value(self):
        return sum(position.value() for position in self.positions)
    def summary(self):
        summary = (f"Portfolio: {self.name}\n")
        summary += "------------------------\n"
        for position in self.positions:
            summary += (f"{position.stock.ticker}: {position.shares} shares, Current Price: ${position.stock.price:.2f}, Total Value: ${position.value():.2f}\n")
        summary += "------------------------\n"
        summary += (f"Total Portfolio Value: ${self.total_value():.2f}\n")
        return summary
    def weights(self):
        total_value = self.total_value()
        if total_value == 0:
            return {position.stock.ticker: 0 for position in self.positions}
        return {position.stock.ticker: 
            position.value() / total_value 
            for position in self.positions}
    def portfolio_daily_returns(self):
        if not self.positions:
            raise ValueError("No positions in the portfolio")
        weights = self.weights()
        returns = pd.DataFrame({
            p.stock.ticker: p.stock.daily_returns() for p in self.positions
        })
        return (returns * pd.Series(weights)).sum(axis=1)
    
    def historical_value(self):
        historical_portfolio = pd.DataFrame({

            })
        if not self.positions:
            raise ValueError("No positions in the portfolio")
        
        for s in self.positions:
            historical_portfolio[s.stock.ticker] = s.stock.history["Close"] * s.shares

        historical_portfolio["Total Value"] = historical_portfolio.sum(axis=1)

        historical_portfolio["Daily Returns"] = historical_portfolio["Total Value"].pct_change()

        historical_portfolio["Compound Returns"] = (historical_portfolio["Daily Returns"] + 1).cumprod() - 1 

        return historical_portfolio

    
    def contribution(self):
        historical = self.historical_value()
        contributions = {

        }
        for t in self.positions:
            contribution = (historical[t.stock.ticker].iloc[-1] - historical[t.stock.ticker].iloc[0])  / historical["Total Value"].iloc[0]
            contributions.update({t.stock.ticker : contribution})

        return contributions

        
