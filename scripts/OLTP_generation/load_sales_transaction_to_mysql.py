import csv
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



cursor = connection.cursor()

insert_query = """
INSERT INTO sales_transactions
(customer_id , product_id, store_id, quantity, sale_amount , transaction_date)
VALUES (%s, %s, %s, %s, %s ,%s)
"""

with open("data/raw/sales_transactions.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        cursor.execute(
            insert_query,
            row
        )

connection.commit()

print("products loaded susccesfully")          




connection.close()