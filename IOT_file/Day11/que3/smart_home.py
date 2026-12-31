
from database import get_connection


# UPDATE - Store smart home sensor data
def update_home_status(light_status, fan_status, temperature):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO home_status
    (light_status, fan_status, temperature)
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (light_status, fan_status, temperature))

    connection.commit()

    cursor.close()
    connection.close()


# STATUS - Get current smart home status
def get_home_status():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM home_status
    ORDER BY id DESC
    LIMIT 1
    """

    cursor.execute(query)

    record = cursor.fetchone()

    cursor.close()
    connection.close()

    return record
