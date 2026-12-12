import pandas as pd
import numpy as np

class Benchmark:
    def __init__ (self, portfolio, benchmark):
        self.portfolio = portfolio
        self.benchmark = benchmark

    def returns(self):
        portfolio_returns = self.portfolio.historical_value()["Total Value"].pct_change()
        portfolio_returns.index = pd.to_datetime(portfolio_returns.index.date)

        benchmark_returns = self.benchmark.history["Close"].pct_change()
        benchmark_returns.index = pd.to_datetime(benchmark_returns.index.date)
        
        historical_returns = pd.concat ([
            portfolio_returns.rename("Portfolio"),
            benchmark_returns.rename(self.benchmark.ticker)
        ],
        axis = 1,
        join = "inner"
        )

        return historical_returns.dropna()
    
    def cumulative_returns(self):
        cumulative_returns = (1 + self.returns()).cumprod() - 1

        return cumulative_returns

    def calculate_volatility(self):
        returns = self.returns()
        portfolio_volatility = returns["Portfolio"].std()
        benchmark_volatility = returns[self.benchmark.ticker].std()
        a_portfolio_volatility = portfolio_volatility * (252 ** 0.5)
        a_benchmark_volatility = benchmark_volatility * (252 ** 0.5)

        return portfolio_volatility, benchmark_volatility, a_portfolio_volatility, a_benchmark_volatility

    def calculate_beta(self):
        returns = self.returns()
        beta = returns["Portfolio"].cov(returns[self.benchmark.ticker])  / returns[self.benchmark.ticker].var()

        return beta
    
    def calculate_sharpe(self):
        returns = self.returns()
        daily_rf = (1.04 ** (1/252)) - 1

        excess_returns = returns["Portfolio"] - daily_rf
        avg_excess_returns = excess_returns.mean()
        sd_excess_returns = excess_returns.std()

        sharpe_ratio = avg_excess_returns / sd_excess_returns

        annual_sharpe_ratio = sharpe_ratio * (252 ** 0.5)

        return sharpe_ratio, annual_sharpe_ratio

    def calculate_mdd(self):
        mdd = (self.portfolio.historical_value()["Total Value"] / self.portfolio.historical_value()["Total Value"].cummax()) - 1 

        mdd_df = pd.concat([
            mdd.rename("Maximum Drawdown")
        ], axis = 1, join="inner"
        )

        max_dd = mdd.min()

        return mdd_df, max_dd