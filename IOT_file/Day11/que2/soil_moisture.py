
from database import get_connection


# CREATE
def insert_sensor(sensor_id, moisture_level, reading_time):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO soil_moisture
    (sensor_id, moisture_level, reading_time)
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (sensor_id, moisture_level, reading_time))

    connection.commit()
    cursor.close()
    connection.close()


# READ
def get_all_sensors():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM soil_moisture")

    records = cursor.fetchall()

    cursor.close()
    connection.close()

    return records


# UPDATE
def update_sensor(sensor_id, moisture_level, reading_time):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE soil_moisture
    SET moisture_level = %s, reading_time = %s
    WHERE sensor_id = %s
    """

    cursor.execute(query, (moisture_level, reading_time, sensor_id))

    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    return updated


# DELETE
def delete_sensor(sensor_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM soil_moisture WHERE sensor_id = %s"

    cursor.execute(query, (sensor_id,))

    connection.commit()

    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    return deleted


# THRESHOLD
def get_below_threshold(threshold):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM soil_moisture
    WHERE moisture_level < %s
    """

    cursor.execute(query, (threshold,))

    records = cursor.fetchall()

    cursor.close()
    connection.close()

    return records
