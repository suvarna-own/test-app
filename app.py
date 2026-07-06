# correct file
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

@app.route("/users", methods=["GET"])
def get_users():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    users = []

    for row in rows:
        users.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "age": row[3]
        })

    conn.close()
    return jsonify(users)


@app.route("/users", methods=["POST"])
def add_user():
    data = request.json

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users(name,email,age) VALUES (?,?,?)",
        (data["name"], data["email"], data["age"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "User added"})


if __name__ == "__main__":
    app.run(debug=True)