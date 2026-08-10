import mysql.connector
import random
import os
import csv
from faker import Faker


fake = Faker("en_IN")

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

customer_query = """ select distinct customer_id from customers"""
product_query  = """ select product_id, price from products"""
store_query = """ select store_id from stores"""

cursor.execute(customer_query)
customer_id = cursor.fetchall()
customer_list = [row[0] for row in customer_id]


cursor.execute(product_query)
product_id_price = cursor.fetchall()



cursor.execute(store_query)
store_id = cursor.fetchall()
store_id_list = [row[0] for row in store_id]



total_transactions = 10000	

os.makedirs("data/raw" , exist_ok= True)

with open("data/raw/sales_transactions.csv" , "w" ,newline="") as file:
    writer = csv.writer(file)

    writer.writerow(
        [
        "customer_id",
        "product_id",
        "store_id",
        "quantity",
        "sale_amount",
        "transaction_date"
        ]
    )

    for row in range(1,total_transactions+1):
        
        customer_id = random.choice(customer_list)
        product_id,price = random.choice(product_id_price)
        store_id = random.choice(store_id_list)
        quantity = random.randint(1,5)
        sale_amount = quantity * price
        transaction_date = fake.date_between("-1y" ,"today")


        writer.writerow(
            [
            customer_id,
            product_id,
            store_id,
            quantity,
            sale_amount,
            transaction_date
            ]
        )



