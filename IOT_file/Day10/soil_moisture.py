
from database import get_connection


# CREATE - Insert Sensor Reading
def insert_data():

    con = get_connection()
    cur = con.cursor()

    sensor_id = int(input("Enter Sensor ID: "))
    moisture = float(input("Enter Moisture Level: "))

    sql = """
    INSERT INTO soil_moisture
    (sensor_id, moisture_level)
    VALUES (%s, %s)
    """

    cur.execute(sql, (sensor_id, moisture))
    con.commit()

    print("Record Inserted Successfully!")

    cur.close()
    con.close()


# READ - Display All Records
def display_data():

    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT * FROM soil_moisture")

    records = cur.fetchall()

    print("\n----- ALL SENSOR RECORDS -----")

    for row in records:
        print(row)

    cur.close()
    con.close()


# READ - Display Low Moisture Records
def low_moisture():

    con = get_connection()
    cur = con.cursor()

    threshold = float(input("Enter Moisture Threshold: "))

    sql = """
    SELECT * FROM soil_moisture
    WHERE moisture_level < %s
    """

    cur.execute(sql, (threshold,))

    records = cur.fetchall()

    print("\n----- LOW MOISTURE RECORDS -----")

    for row in records:
        print(row)

    cur.close()
    con.close()


# UPDATE - Update Moisture Level
def update_data():

    con = get_connection()
    cur = con.cursor()

    record_id = int(input("Enter Record ID: "))
    moisture = float(input("Enter New Moisture Level: "))

    sql = """
    UPDATE soil_moisture
    SET moisture_level = %s
    WHERE record_id = %s
    """

    cur.execute(sql, (moisture, record_id))
    con.commit()

    print("Record Updated Successfully!")

    cur.close()
    con.close()


# DELETE - Delete Sensor Record
def delete_data():

    con = get_connection()
    cur = con.cursor()

    record_id = int(input("Enter Record ID: "))

    sql = """
    DELETE FROM soil_moisture
    WHERE record_id = %s
    """

    cur.execute(sql, (record_id,))
    con.commit()

    print("Record Deleted Successfully!")

    cur.close()
    con.close()
