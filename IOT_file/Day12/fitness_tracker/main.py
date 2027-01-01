from flask import Flask, request, jsonify
import paho.mqtt.client as mqtt

import database

app = Flask(__name__)


# MQTT Connection

mqtt_client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="fitness_tracker_server"
)

mqtt_client.connect("localhost", 1883, 60)
mqtt_client.loop_start()


# Publish request status

def publish_status(method, status):

    message = f"{method}:{status}"

    mqtt_client.publish(
        "health/status",
        message,
        qos=1
    )

    print("MQTT Status:", message)


# 1. ADD USER

@app.route("/add", methods=["POST"])
def add():

    try:

        data = request.get_json()

        required = [
            "name", "age", "city", "steps",
            "pulse", "spo2", "body_temperature"
        ]

        if not data or any(key not in data for key in required):
            raise ValueError("Missing required fields")

        user_id = database.add_user(
            data["name"],
            data["age"],
            data["city"],
            data["steps"],
            data["pulse"],
            data["spo2"],
            data["body_temperature"]
        )

        publish_status("add", "success")

        return jsonify({
            "message": "User added successfully",
            "user_id": user_id
        }), 201

    except Exception as e:

        publish_status("add", "failure")

        return jsonify({"error": str(e)}), 400


# 2. DISPLAY ALL USERS

@app.route("/all", methods=["GET"])
def all():

    try:

        result = database.get_all_users()

        publish_status("all", "success")

        return jsonify(result)

    except Exception as e:

        publish_status("all", "failure")

        return jsonify({"error": str(e)}), 500


# 3. DISPLAY SINGLE USER

@app.route("/info", methods=["GET"])
def info():

    try:

        user_id = request.args.get("user_id", type=int)

        if user_id is None:
            raise ValueError("Please provide user_id")

        result = database.get_user(user_id)

        if result is None:
            raise ValueError("User not found")

        publish_status("info", "success")

        return jsonify(result)

    except Exception as e:

        publish_status("info", "failure")

        return jsonify({"error": str(e)}), 400


# 4. UPDATE USER CITY

@app.route("/update", methods=["PUT"])
def update():

    try:

        data = request.get_json()

        if not data or "user_id" not in data or "city" not in data:
            raise ValueError("user_id and city are required")

        updated = database.update_city(
            data["user_id"],
            data["city"]
        )

        if updated == 0:
            raise ValueError("User not found or city unchanged")

        publish_status("update", "success")

        return jsonify({
            "message": "City updated successfully"
        })

    except Exception as e:

        publish_status("update", "failure")

        return jsonify({"error": str(e)}), 400


# 5. DISPLAY USER WITH MAXIMUM STEPS

@app.route("/steps", methods=["GET"])
def steps():

    try:

        result = database.get_max_steps()

        publish_status("steps", "success")

        return jsonify(result)

    except Exception as e:

        publish_status("steps", "failure")

        return jsonify({"error": str(e)}), 500


# Start Flask Server

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )