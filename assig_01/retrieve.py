#using mysql connection 
import mysql.connector

def get_sensors():
#get the connection with mysql server

    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = '3306',
        username = 'root',
        password = 'root',
        database = 's_a_iot'
    )

    #create a query 
    query = "select * from sensors"

    #create the cursor to execute query
    cursor = connection.cursor()

    #execute the query using above cursor 
    cursor.execute(query)

    #fetch all data
    data = cursor.fetchall()

    #close cursor
    cursor.close()

    #close connection
    connection.close()

    return data

    print("Sensors data fetched successfully...")

