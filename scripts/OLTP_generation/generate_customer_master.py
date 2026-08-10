import os
from faker import Faker
import random
import csv

fake = Faker("en_IN")

CITY_STATE_MAP = {
    "Hyderabad": "Telangana",
    "Bengaluru": "Karnataka",
    "Mumbai": "Maharashtra",
    "Chennai": "Tamil Nadu",
    "Pune": "Maharashtra",
    "Delhi": "Delhi",
    "Kolkata": "West Bengal",
    "Jaipur": "Rajasthan"
}

total_customers = 1000		

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/customer_master.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "customer_name",
        "email",
        "city",
        "state",
        "signup_date"
    ])

    for row in range(1, total_customers+1):
        customer_name = fake.name()
        email = fake.unique.free_email()
        city = random.choice(list(CITY_STATE_MAP.keys()))
        state = CITY_STATE_MAP[city]
        signup_date = fake.date_between("-6y" , "today")


        writer.writerow([
            customer_name,
            email,
            city,
            state,
            signup_date
        ])

        

