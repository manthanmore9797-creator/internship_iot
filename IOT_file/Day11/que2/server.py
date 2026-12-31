
from flask import Flask, request, jsonify
from datetime import datetime

from soil_moisture import (
    insert_sensor,
    get_all_sensors,
    update_sensor,
    delete_sensor,
    get_below_threshold
)

app = Flask(__name__)


# ROOT ROUTE
@app.route('/', methods=['GET'])
def home():

    return jsonify({
        "message": "Welcome to Soil Moisture Flask API",
        "routes": [
            "POST /sensor",
            "GET /sensor",
            "PUT /sensor/<sensor_id>",
            "DELETE /sensor/<sensor_id>",
            "GET /sensor/threshold/<threshold>"
        ]
    })


# CREATE - Insert sensor data
@app.route('/sensor', methods=['POST'])
def create_sensor():

    data = request.get_json()

    if not data or not all(
        key in data for key in ['sensor_id', 'moisture_level', 'reading_time']
    ):
        return jsonify({"error": "All fields are required"}), 400

    try:
        reading_time = datetime.strptime(
            data['reading_time'], "%Y-%m-%d %H:%M:%S"
        )

        insert_sensor(
            data['sensor_id'],
            data['moisture_level'],
            reading_time
        )

        return jsonify({
            "message": "Sensor data inserted successfully"
        }), 201

    except ValueError:
        return jsonify({
            "error": "Invalid date format. Use YYYY-MM-DD HH:MM:SS"
        }), 400


# READ - Display all records
@app.route('/sensor', methods=['GET'])
def read_sensor():

    records = get_all_sensors()

    return jsonify(records)


# UPDATE - Update sensor data
@app.route('/sensor/<int:sensor_id>', methods=['PUT'])
def edit_sensor(sensor_id):

    data = request.get_json()

    if not data or not all(
        key in data for key in ['moisture_level', 'reading_time']
    ):
        return jsonify({
            "error": "Moisture level and reading time are required"
        }), 400

    try:
        reading_time = datetime.strptime(
            data['reading_time'], "%Y-%m-%d %H:%M:%S"
        )

        updated = update_sensor(
            sensor_id,
            data['moisture_level'],
            reading_time
        )

        if updated == 0:
            return jsonify({
                "message": "Record not found or values unchanged"
            }), 404

        return jsonify({
            "message": "Sensor data updated successfully"
        })

    except ValueError:
        return jsonify({
            "error": "Invalid date format. Use YYYY-MM-DD HH:MM:SS"
        }), 400


# DELETE - Delete sensor data
@app.route('/sensor/<int:sensor_id>', methods=['DELETE'])
def remove_sensor(sensor_id):

    deleted = delete_sensor(sensor_id)

    if deleted == 0:
        return jsonify({"message": "Record not found"}), 404

    return jsonify({
        "message": "Sensor data deleted successfully"
    })


# THRESHOLD - Display records below threshold
@app.route('/sensor/threshold/<float:threshold>', methods=['GET'])
def threshold_sensor(threshold):

    records = get_below_threshold(threshold)

    return jsonify(records)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
