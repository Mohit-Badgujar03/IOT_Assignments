
# import from create database
from create import create_sensor

# import retrieve
import retrieve

# import update
from update import *

# import delete
from delete import delete_sensors as del_sens


while True:

    print("\n------ SMART AGRICULTURE DATABASE MANAGEMENT ------")
    print("1. Create Sensor")
    print("2. Retrieve Sensor")
    print("3. Update Moisture level")
    print("4. Delete Sensor")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        sensor_id = int(input("Enter the sensor id: "))
        moisture_level = input("Enter the rollno: ")
        location = input("Enter the std: ")

        create_sensor(sensor_id,moisture_level,location)

    elif choice == 2:

        sens_list = retrieve.get_sensors()

        print("Sensors : ")

        for sens in sens_list:
            print("sensor_id:", sens[0], "moisture_level:", sens[1],
                  "location:", sens[2])

    elif choice == 3:

        sensor_id = int(input("Enter the sensor id: "))
        moisture_level = input("Enter the moisture level: ")

        update_sensors(sensor_id,moisture_level)

    elif choice == 4:

        sensor_id = int(input("Enter the sensor id to be deleted: "))
        del_sens(sensor_id)

    elif choice == 5:

        print("Exiting Sensors Database...")
        break

    else:

        print("Invalid choice! Please try again.")
