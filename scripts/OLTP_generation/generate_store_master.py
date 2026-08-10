import random
from  faker import Faker
import os
import csv

fake = Faker("en_IN")

STORE_NAMES = [
    "Reliance Smart",
    "More Supermarket",
    "Spencer Retail",
    "D-Mart",
    "Fresh Mart",
    "City Grocery",
    "Daily Needs",
    "Super Save Store"
]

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

os.makedirs("data/raw", exist_ok= True)

with open("data/raw/store_master.csv" , "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "store_name",
        "city",
        "state",
        "manager_name",
        "opening_date"
    ])

    for store_name in STORE_NAMES:
        city = random.choice(list(CITY_STATE_MAP.keys()))
        state = (CITY_STATE_MAP[city])
        manager_name = fake.name()
        opening_date = fake.date_between("-10y" , "today")

        writer.writerow([
            store_name,
            city,
            state,
            manager_name,
            opening_date
        ])

