from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

import buy

app = Flask(__name__)
CORS(app)

def create_db():
    conn = sqlite3.connect("trading.db")
    cursor = conn.cursor()

     # WatchList table  
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS watchlist (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            name TEXT,
            price REAL,
            change REAL,
            change_percent REAL,
            volume REAL,
            market_cap REAL
        )
    """)

    # Buy table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS buy (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            name TEXT,
            qty INTEGER,
            price REAL,
            change REAL,
            change_percent REAL,
            volume REAL,
            market_cap REAL
        )
    """)

    # Sell table

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sell (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            name TEXT,
            qty INTEGER,
            price REAL,
            change REAL,
            change_percent REAL,
            volume REAL,
            market_cap REAL,
            sell_qty INTEGER
            
           
        )
    """)

    conn.commit()
    conn.close()

create_db()


@app.route("/buy", methods=["GET"])
def get_buy():

    conn = sqlite3.connect("trading.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM buy")
    rows = cursor.fetchall()

    conn.close()

    buy = []

    for row in rows:
        buy.append({
    "id": row[0],
    "symbol": row[1],
    "name": row[2],
    "qty": row[3],
    "price": row[4],
    "change": row[5],
    "change_percent": row[6],
    "volume": row[7],
    "market_cap": row[8],
     
})

    return jsonify(buy)

@app.route("/")
def home():
    return "Flask API is running!"

@app.route("/buy", methods=["POST"])
def add_buy():
   try:
        data = request.get_json()
        print("Received:", data)

        conn = sqlite3.connect("trading.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO buy
            (symbol, name, qty,  price, change, change_percent, volume, market_cap)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["symbol"],
                data["name"],
                data["qty"],
                data["price"],
                data["change"],
                data["change_percent"],
                data["volume"],
                data["market_cap"]
            )
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Stocks bought"}), 201
   
   except Exception as e:
        print("BUY ERROR:", e)
        return jsonify({"error": str(e)}), 500
    
@app.route("/watchlist", methods=["GET"])
def get_watchlist():

    conn = sqlite3.connect("trading.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM watchlist")
    rows = cursor.fetchall()

    conn.close()

    watchlist = []

    for row in rows:
        watchlist.append({
    "id": row[0],
    "symbol": row[1],
    "name": row[2],
    "price": row[3],
    "change": row[4],
    "change_percent": row[5],
    "volume": row[6],
    "market_cap": row[7],
     
})

    return jsonify(watchlist)

@app.route("/watchlist", methods=["POST"])
def add_to_watchlist():
   try:
        data = request.get_json()
        print("Received:", data)

        conn = sqlite3.connect("trading.db")
        cursor = conn.cursor()

        cursor.execute(
         """
        INSERT INTO watchlist
    (symbol, name, price, change, change_percent, volume, market_cap)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        data["symbol"],
        data["name"],
        data["price"],
        data["change"],
        data["change_percent"],
        data["volume"],
        data["market_cap"]
    )
)

        conn.commit()
        conn.close()

        return jsonify({"message": "Stock added to watchlist"}), 201
   
   except Exception as e:
        print("WATCHLIST ERROR:", e)
        return jsonify({"error": str(e)}), 500


@app.route("/sell", methods=["GET"])
def get_sell():

    conn = sqlite3.connect("trading.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM sell")
    rows = cursor.fetchall()

    conn.close()

    sell = []

    for row in rows:
        sell.append({
    "id": row[0],
    "symbol": row[1],
    "name": row[2],
    "qty": row[3],
    "price": row[4],
    
    "change": row[5],
    "change_percent": row[6],
    "volume": row[7],
    "market_cap": row[8],
    "sell_qty": row[9]
})

    return jsonify(sell)


@app.route("/sell", methods=["POST"])
def sell():
    try:
        data = request.get_json()
        print("Received:", data)

        

        conn = sqlite3.connect("trading.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO sell
            (symbol, name, qty, price,change, change_percent, volume, market_cap, sell_qty)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["symbol"],
                data["name"],
                data["qty"],
                data["price"],
                data["change"],
                data["change_percent"],
                data["volume"],
                data["market_cap"],
                data["sell_qty"]
            )
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Stocks sold"}), 201
    

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500
    
if __name__ == "__main__":
    app.run(debug=True)