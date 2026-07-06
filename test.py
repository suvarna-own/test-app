from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
import random
from datetime import datetime
from flask import jsonify
import uvicorn

app = FastAPI(title="Stock Data WebSocket API", version="1.0.0")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dummy company data
COMPANIES = [
    {"id":1, "symbol": "TECH1", "name": "TechCorp Inc", "base_price": 150.00},
    {"id":2, "symbol": "TECH2", "name": "InnovateLabs", "base_price": 200.50},
    {"id":3, "symbol": "FIN1", "name": "FinanceHub Ltd", "base_price": 95.75},
    {"id":4, "symbol": "FIN2", "name": "TradeMaster Corp", "base_price": 120.25},
    {"id":5, "symbol": "RETAIL1", "name": "ShopHub Inc", "base_price": 45.50},
    {"id":6, "symbol": "RETAIL2", "name": "E-Commerce Plus", "base_price": 75.00},
    {"id":7, "symbol": "ENERGY1", "name": "PowerGen Energy", "base_price": 300.00},
    {"id":8, "symbol": "ENERGY2", "name": "GreenFuel Tech", "base_price": 85.25},
    {"id":9, "symbol": "HEALTH1", "name": "HealthCare Solutions", "base_price": 180.75},
    {"id":10, "symbol": "HEALTH2", "name": "MedTech Innovations", "base_price": 210.50},
    {"id":11, "symbol": "TECH3", "name": "TechCorp Inc", "base_price": 150.00},
    {"id":12, "symbol": "TECH4", "name": "InnovateLabs", "base_price": 200.50},
    {"id":13, "symbol": "FIN3", "name": "FinanceHub Ltd", "base_price": 95.75},
    {"id":14, "symbol": "FIN4", "name": "TradeMaster Corp", "base_price": 120.25},
    {"id":15, "symbol": "RETAIL3", "name": "ShopHub Inc", "base_price": 45.50},
    {"id":16, "symbol": "RETAIL4", "name": "E-Commerce Plus", "base_price": 75.00},
    {"id":17, "symbol": "ENERGY3", "name": "PowerGen Energy-2", "base_price": 300.00},
    {"id":18, "symbol": "ENERGY4", "name": "GreenFuel Tech-2", "base_price": 85.25},
    {"id":19, "symbol": "HEALTH3", "name": "HealthCare Solutions-HC", "base_price": 180.75},
    {"id":20, "symbol": "HEALTH4", "name": "MedTech Innovations-MD", "base_price": 210.50}
];

# Store current prices for each company
stock_prices = {company["symbol"]: company["base_price"] for company in COMPANIES}


def generate_stock_data():
    """Generate updated stock data for all companies"""
    stocks = []
    
    for company in COMPANIES:
        symbol = company["symbol"]
        current_price = stock_prices[symbol]
        
        # Generate random price change between -3% and +3%
        price_change_percent = random.uniform(-3, 3)
        new_price = current_price * (1 + price_change_percent / 100)
        
        # Update stored price
        stock_prices[symbol] = new_price
        
        # Generate random volume (in millions)
        volume = random.randint(100, 5000)
        
        # Calculate change from base price
        base_price = company["base_price"]
        total_change = new_price - base_price
        total_change_percent = (total_change / base_price) * 100
        
        stock_data = {
            "symbol": symbol,
            "name": company["name"],
            "price": round(new_price, 2),
            "change": round(price_change_percent, 2),
            "change_percent": round(total_change_percent, 2),
            "volume": volume,
            "timestamp": datetime.utcnow().isoformat(),
            "market_cap": round((new_price * random.randint(100, 500)) / 1000, 2),  # in billions
        }
        stocks.append(stock_data)
    
    return stocks


@app.websocket("/ws/stocks")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for streaming stock data"""
    await websocket.accept()
    print(f"Client connected")
    
    try:
        while True:
            # Generate new stock data every 2 seconds
            await asyncio.sleep(2)
            stock_data = generate_stock_data()
            
            # Send data to client
            await websocket.send_json({
                "type": "stock_update",
                "data": stock_data,
                "timestamp": datetime.utcnow().isoformat()
            })
            
    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"Error: {e}")
        await websocket.close()


@app.get("/api/stocks")
async def get_stocks():
    """REST endpoint to get current stock data"""
    return {
        "success": True,
        "data": generate_stock_data(),
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/api/stocks/{symbol}")
async def get_stock_by_symbol(symbol: str):
    """REST endpoint to get specific stock data by symbol"""
    stock_data = generate_stock_data()
    stock = next((s for s in stock_data if s["symbol"] == symbol), None)
    
    if not stock:
        return {
            "success": False,
            "error": f"Stock symbol {symbol} not found",
            "available_symbols": [company["symbol"] for company in COMPANIES]
        }
    
    return {
        "success": True,
        "data": stock
    }


@app.get("/api/companies")
async def get_companies():
    """REST endpoint to get list of available companies"""
    return {
        "success": True,
        "data": COMPANIES,
        "total": len(COMPANIES)
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "companies_count": len(COMPANIES)
    }


# @app.get("/api/watchlist")
# def get_watchlist():
#      return {
#         "success": True,
#         "data": watchlist,
#         "total": len(watchlist)
#     }

# @app.delete("/watchlist/{id}/{symbol}")
# def delete_stock(id: int, symbol: str):
    global watchlist

    watchlist = [
        stock
        for stock in watchlist
        if not (
            stock["id"] == id
            and stock["symbol"] == symbol
        )
    ]
    return {
        "message": "Deleted successfully"
    }

@app.route("/nifty-candles")
def nifty_candles():

    data = [
        {
            "date":"2026-06-18",
            "open":24850,
            "high":25020,
            "low":24760,
            "close":24980
        },
        {
            "date":"2026-06-19",
            "open":24980,
            "high":25140,
            "low":24920,
            "close":25060
        },
        {
            "date":"2026-06-20",
            "open":25060,
            "high":25250,
            "low":24990,
            "close":25180
        },
        {
            "date":"2026-06-23",
            "open":25180,
            "high":25340,
            "low":25120,
            "close":25290
        },
        {
            "date":"2026-06-24",
            "open":25290,
            "high":25450,
            "low":25210,
            "close":25340
        },
        {
            "date":"2026-06-25",
            "open":25340,
            "high":25490,
            "low":25280,
            "close":25410
        },
        {
            "date":"2026-06-26",
            "open":25410,
            "high":25510,
            "low":25350,
            "close":25480
        },
        {
            "date":"2026-06-27",
            "open":25480,
            "high":25580,
            "low":25390,
            "close":25520
        },
        {
            "date":"2026-06-30",
            "open":25520,
            "high":25640,
            "low":25460,
            "close":25590
        },
        {
            "date":"2026-07-01",
            "open":25590,
            "high":25720,
            "low":25510,
            "close":25680
        }
    ]

    return jsonify(data)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
