from flask import Flask, jsonify
from database import get_connection

app = Flask(__name__)


@app.route("/")
def home():
    return "Smart Home Monitoring System Running"


@app.route("/status")
def status():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM sensor_data
        ORDER BY id DESC
        LIMIT 1
    """)

    data = cursor.fetchone()

    cursor.close()
    con.close()

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)