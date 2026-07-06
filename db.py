import sqlite3

# Create/connect to database
conn = sqlite3.connect("stocks.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS fund (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    balance TEXT NOT NULL
)
""")

# username = "suvarna"
# balance = 1000

# cursor.execute(
#     "INSERT INTO fund (username, balance) VALUES (?, ?)",
#     (username, balance)
# )
# Show data
cursor.execute("SELECT * FROM fund")

rows = cursor.fetchall()

for row in rows:
    print(row)

# cursor.execute(
#     "UPDATE fund SET username=? WHERE balance=?",
#     ("Suvarna",1000)
# )

conn.commit()
conn.close()

# print("Data updated successfully!")