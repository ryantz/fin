import pandas as pd
import numpy as np
import yfinance as yf

ticker_symbol = "BABA"
ticker = yf.Ticker(ticker_symbol)
historical_data = ticker.history(period="1y")
print("Historical data:")
print(historical_data)

financials = ticker.financials
print("\nFinancials:")
print(financials)

actions = ticker.actions
print("\nStock Actions:")
print(actions)