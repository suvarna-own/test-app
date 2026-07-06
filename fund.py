# correct file
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

conn = sqlite3.connect("fund.db")
cursor = conn.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS fund(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            price INTEGER
            
                   
        )
    """)

conn.commit()
conn.close()



@app.route("/fund", methods=["GET"])
def get_users():
    conn = sqlite3.connect("fund.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM fund")
    rows = cursor.fetchall()

    users = []

    for row in rows:
        users.append({
            "id": row[0],
            "username": row[1],
            "price": row[2],
        })

    conn.close()
    return jsonify(users)


@app.route("/fund", methods=["POST"])
def add_user():
    data = request.json

    conn = sqlite3.connect("fund.db")
    cursor = conn.cursor()

    # price=1000
    cursor.execute(
        "INSERT INTO fund(username,price) VALUES (?,?)",
          ("suvarna",1000,)
        # (data["username"],data["price"],)

    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Price added"})


if __name__ == "__main__":
    app.run(debug=True)