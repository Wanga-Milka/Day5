import os
import time
import mysql.connector
from flask import Flask

app = Flask(__name__)


def get_db_connection(retries=10, delay=2):
    host = os.environ.get("DB_HOST", "db")
    user = os.environ.get("DB_USER", "root")
    password = os.environ.get("DB_PASSWORD", "")
    database = os.environ.get("DB_NAME", "app_db")

    last_err = None
    for _ in range(retries):
        try:
            return mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database,
            )
        except mysql.connector.Error as err:
            last_err = err
            time.sleep(delay)
    raise last_err


@app.route("/")
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DATABASE(), VERSION()")
    db_name, version = cursor.fetchone()
    cursor.close()
    conn.close()
    return (
        "<h1>🐍 Python + Docker + MySQL</h1>"
        "<p>Connected to MySQL successfully!</p>"
        f"<p>Database: <strong>{db_name}</strong> | MySQL Version: <strong>{version}</strong></p>"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

