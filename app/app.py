from flask import Flask, render_template, request
import mysql.connector
import os

app = Flask(__name__)

DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'rootpass')
DB_NAME = os.environ.get('DB_NAME', 'flaskdb')

# Configure MySQL connection
db_config = {
    'host': DB_HOST,         # container name for mysql (Docker networking will resolve this)
    'user': DB_USER,
    'password': DB_PASSWORD,
    'database': DB_NAME
}

@app.route("/", methods=["GET", "POST"])
def index():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form.get("name")
        cursor.execute("INSERT INTO users (name) VALUES (%s)", (name,))
        conn.commit()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", users=users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

