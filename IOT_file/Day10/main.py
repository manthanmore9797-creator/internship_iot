
from database import get_connection

from soil_moisture import (
    insert_data,
    display_data,
    low_moisture,
    update_data,
    delete_data
)

# Check Database Connection
try:

    con = get_connection()
    print("MySQL Connected Successfully!")
    con.close()

except Exception as e:

    print("Database Connection Failed:", e)
    exit()


# Main Menu
while True:

    print("\n===== SMART AGRICULTURE IoT =====")

    print("1. Insert Sensor Reading")
    print("2. Display All Records")
    print("3. Display Low Moisture Records")
    print("4. Update Sensor Reading")
    print("5. Delete Sensor Reading")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        insert_data()

    elif choice == 2:
        display_data()

    elif choice == 3:
        low_moisture()

    elif choice == 4:
        update_data()

    elif choice == 5:
        delete_data()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
