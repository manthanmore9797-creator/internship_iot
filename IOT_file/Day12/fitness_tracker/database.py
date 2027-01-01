import mysql.connector


def get_connection():

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="97979797",
        database="fitness_tracker"
    )

    return con


def add_user(name, age, city, steps, pulse, spo2, body_temperature):

    con = get_connection()
    cursor = con.cursor()

    query = """
    INSERT INTO users
    (name, age, city, steps, pulse, spo2, body_temperature)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        name, age, city, steps, pulse, spo2, body_temperature
    )

    cursor.execute(query, values)

    con.commit()

    user_id = cursor.lastrowid

    cursor.close()
    con.close()

    return user_id


def get_all_users():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    result = cursor.fetchall()

    cursor.close()
    con.close()

    return result


def get_user(user_id):

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE user_id = %s",
        (user_id,)
    )

    result = cursor.fetchone()

    cursor.close()
    con.close()

    return result


def update_city(user_id, city):

    con = get_connection()
    cursor = con.cursor()

    query = """
    UPDATE users
    SET city = %s
    WHERE user_id = %s
    """

    cursor.execute(query, (city, user_id))

    con.commit()

    updated = cursor.rowcount

    cursor.close()
    con.close()

    return updated


def get_max_steps():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    query = """
    SELECT * FROM users
    ORDER BY steps DESC
    LIMIT 1
    """

    cursor.execute(query)

    result = cursor.fetchone()

    cursor.close()
    con.close()

    return result