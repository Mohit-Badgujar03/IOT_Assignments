#using mysql connection
import mysql.connector

def delete_sensors(sensor_id):
#get the connection with mysql server

    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = '3306',
        username = 'root',
        password = 'root',
        database = 's_a_iot'
    )

    #create query 
    query = f"delete from sensors           \
            where sensor_id ={sensor_id}    \
            ;"

    #create cursor to execute the query
    cursor = connection.cursor()

    #execute the query using above cursor
    cursor.execute(query)

    #commit all changes
    connection.commit()

    #close the cursor
    cursor.close()

    #close the conneection
    connection.close()

    print("Sensors data deleted successfully...")
