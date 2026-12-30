#using msql connector

import mysql.connector

def create_sensor(sensor_id,moisture_level,location):

    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = 3306,
        username = 'root',
        password = 'root',
        database = 's_a_iot'
    ) 

    #create a query

    query = f"insert into sensors values(     \
            {sensor_id},                      \
            {moisture_level},                 \
            '{location}',                     \
            DEFAULT                           \
            );"

    #create a cursor to execute the query
    cursor = connection.cursor()

    #execute query using above cursor
    cursor.execute(query)

    #commit changes to database server
    connection.commit()

    #close cursor
    cursor.close()

    #close the connection 
    connection.close()

    print("sonsor data added successfully...")