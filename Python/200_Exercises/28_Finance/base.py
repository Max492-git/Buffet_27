#Run "pip install yfinance" in a terminal

import yfinance as yf
setlist = ["AMZN","GOOG","TSLA","NVDA","DIS","COST","AAPL","V","WMT","KO"]
for x in range (0,10):
    stock = yf.Ticker(setlist[x])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print("GOOGL Current Price:", current_price)
