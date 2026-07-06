from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)


def create_db():
    conn = sqlite3.connect("buy.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS buy(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            name TEXT,
            price INTEGER,
            change INTEGER,
            change_percent INTEGER,
            volume INTEGER,
            market_cap INTEGER
        )
    """)

    conn.commit()
    conn.close()


create_db()


# conn = sqlite3.connect("buy.db")
# cursor = conn.cursor()
# cursor.execute(
#        "INSERT INTO buy (symbol,name, price,change,change_percent,volume,market_cap) VALUES (?,?,?,?,?,?,?)",
#             ("TCS","Tata",1000,200,78,2000,8900)
#              )
# conn.commit()
# conn.close()



@app.route("/buy", methods=["GET"])
def get_buy():

    conn = sqlite3.connect("buy.db")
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
    "price": row[3],
    "change": row[4],
    "change_percent": row[5],
    "volume": row[6],
    "market_cap": row[7]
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

        conn = sqlite3.connect("buy.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO buy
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

        return jsonify({"message": "Stocks bought"}), 201

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500
    
if __name__ == "__main__":
    app.run(debug=True)