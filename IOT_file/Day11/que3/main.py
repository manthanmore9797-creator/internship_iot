
from flask import Flask, request, jsonify

from smart_home import (
    update_home_status,
    get_home_status
)

app = Flask(__name__)


# ROOT ROUTE
@app.route('/', methods=['GET'])
def home():

    return jsonify({
        "message": "Welcome to Smart Home Monitoring System",
        "routes": [
            "POST /update",
            "GET /status"
        ]
    })


# UPDATE - Accept and store sensor data
@app.route('/update', methods=['POST'])
def update():

    data = request.get_json()

    if not data or not all(
        key in data for key in ['light_status', 'fan_status', 'temperature']
    ):
        return jsonify({
            "error": "All fields are required"
        }), 400

    light_status = str(data['light_status']).upper()
    fan_status = str(data['fan_status']).upper()

    if light_status not in ['ON', 'OFF'] or fan_status not in ['ON', 'OFF']:
        return jsonify({
            "error": "Light and fan status must be ON or OFF"
        }), 400

    try:
        temperature = float(data['temperature'])
    except (ValueError, TypeError):
        return jsonify({
            "error": "Temperature must be a number"
        }), 400

    update_home_status(
        light_status,
        fan_status,
        temperature
    )

    return jsonify({
        "message": "Smart home data updated successfully",
        "light_status": light_status,
        "fan_status": fan_status,
        "temperature": temperature
    }), 201


# STATUS - Display current smart home status
@app.route('/status', methods=['GET'])
def status():

    record = get_home_status()

    if record is None:
        return jsonify({
            "message": "No smart home data available"
        }), 404

    return jsonify({
        "light_status": record['light_status'],
        "fan_status": record['fan_status'],
        "current_temperature": record['temperature'],
        "updated_at": record['updated_at'].strftime("%Y-%m-%d %H:%M:%S")
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=4000, debug=True)
  