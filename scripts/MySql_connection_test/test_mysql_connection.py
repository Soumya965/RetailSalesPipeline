import mysql.connector

user_name = "root"
mysql_password = "Goodgod@1997"
database_name = "retail_oltp"
host_name = "localhost"

connection = mysql.connector.connect(

    host = host_name,
    user = user_name,
    password = mysql_password,
    database = database_name
)

print("Connected to mysql succesfully")

connection.close()
