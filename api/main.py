from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf

app = FastAPI()

# Allow React frontend to access FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with your frontend URL
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Crypto Price Prediction System is Running!"}

@app.get("/btc-latest")
def get_btc_latest():
    # Fetch the last 1 day of data at 1-minute intervals
    btc = yf.Ticker("BTC-USD")
    hist = btc.history(period="1d", interval="1m")
    latest_price = hist['Close'][-1]  # most recent closing price
    return {"symbol": "BTC-USD", "latest_price": float(latest_price)}