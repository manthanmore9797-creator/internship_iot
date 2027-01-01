import mysql.connector

def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="97979797",
        database="smart_home"
    )


def insert_sensor_data(intensity, temperature):

    con = get_connection()
    cursor = con.cursor()

    query = """
    INSERT INTO sensor_data (intensity, temperature)
    VALUES (%s, %s)
    """

    cursor.execute(query, (intensity, temperature))

    con.commit()

    cursor.close()
    con.close()