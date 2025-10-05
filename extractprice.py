import yfinance as yf

doge = yf.Ticker("DOGE-USD")
print(doge.info["regularMarketPrice"])
print(doge.info["marketCap"])
