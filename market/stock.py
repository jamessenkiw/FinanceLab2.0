import datetime


class Stock:
    def __init__(self, ticker, market):
        self.last_updated = None
        self.ticker = ticker
        self.market = market
        self.price = None
        self.history = None

    def refresh(self):
        price = self.market.get_price(self.ticker)
        history = self.market.get_history(self.ticker,"1y")

        if price is None:
            raise ValueError(f"No current price available for {self.ticker}")
        
        if history is None or history.empty:
            raise ValueError(f"No historical data available for {self.ticker}")

        self.price = price
        self.history = history
        self.last_updated = datetime.datetime.now()

    def value_of(self, shares: int) -> float:

        if self.price is None:
            raise ValueError("Stock price has not been loaded, Run refresh() to update the stock price.")

        return self.price * shares
    def daily_returns(self):
        if self.history is None:
            raise ValueError("Stock history has not been loaded")
        return self.history['Close'].pct_change().dropna()
    def annualized_volatility(self):
        if self.history is None:
            raise ValueError("Stock history has not been loaded")
        daily_returns = self.daily_returns()
        return daily_returns.std() * (252 ** 0.5)  # Annualize the volatility
    def total_returns(self):
        if self.history is None:
            raise ValueError("Stock history has not been loaded")
        return (self.history['Close'].iloc[-1] / self.history['Close'].iloc[0]) - 1   #end/start - 1
    def sharpe_ratio(self, risk_free_rate=0.04):
        if self.history is None:
            raise ValueError("Stock history has not been loaded")
        return ((self.total_returns() - risk_free_rate) / self.annualized_volatility())
    def info(self):

        return {
            "Ticker": self.ticker,
            "Price": self.price,
            "Updated": self.last_updated
        }






