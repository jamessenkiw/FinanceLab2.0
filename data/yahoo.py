import yfinance as yf
import pandas as pd

class YahooFinance:
    def get_price(self, ticker: str) -> float | None:
        data = yf.Ticker(ticker)
        history = data.history(period="1d")
        if history.empty:
            return None
        return float(history['Close'].iloc[-1])
    def get_history(self, ticker: str, period: str) -> pd.DataFrame | None:
        data = yf.Ticker(ticker)
        history = data.history(period=period)
        if history.empty:
            return None
        return history



