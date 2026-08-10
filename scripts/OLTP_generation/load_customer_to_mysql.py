import mysql.connector
import os
import csv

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

cursor = connection.cursor()

insert_query = """
INSERT INTO customers
(customer_name,email, city, state, signup_date)
VALUES (%s, %s, %s, %s, %s)
"""

with open("data/raw/customer_master.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        cursor.execute(
            insert_query,
            row
    )

connection.commit()
print("succesfully loaded customers")

connection.close()

