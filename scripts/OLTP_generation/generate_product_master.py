import csv 
import os



PRODUCT_CATALOG = {
    "Dairy": [
    ("Amul Milk", "Amul", "1L", 68.00),
    ("Mother Dairy Milk", "Mother Dairy", "1L", 66.00),
    ("Amul Curd", "Amul", "500g", 45.00),
    ("Amul Butter", "Amul", "500g", 275.00),
    ("Amul Cheese", "Amul", "200g", 145.00),
    ("Amul Paneer", "Amul", "200g", 110.00),
    ("Amul Ghee", "Amul", "1L", 650.00),
    ("Nestle Yogurt", "Nestle", "400g", 80.00),
    ("Britannia Cheese", "Britannia", "200g", 155.00),
    ("Heritage Milk", "Heritage", "1L", 67.00)
    ],

    "Grocery": [
    ("Aashirvaad Atta", "Aashirvaad", "5kg", 320.00),
    ("India Gate Basmati Rice", "India Gate", "5kg", 520.00),
    ("Tata Salt", "Tata", "1kg", 30.00),
    ("Tata Sampann Toor Dal", "Tata Sampann", "1kg", 185.00),
    ("Fortune Sugar", "Fortune", "1kg", 52.00),
    ("Rajma", "Organic India", "1kg", 160.00),
    ("Chana Dal", "24 Mantra", "1kg", 110.00),
    ("Moong Dal", "Tata Sampann", "1kg", 145.00),
    ("Poha", "Natureland", "1kg", 95.00),
    ("Suji", "Pillsbury", "1kg", 55.00)
    ],

    "Beverages": [
    ("Coca-Cola", "Coca-Cola", "500ml", 40.00),
    ("Pepsi", "Pepsi", "500ml", 40.00),
    ("Sprite", "Coca-Cola", "750ml", 50.00),
    ("Fanta", "Coca-Cola", "750ml", 50.00),
    ("Thums Up", "Coca-Cola", "750ml", 50.00),
    ("Maaza", "Coca-Cola", "600ml", 45.00),
    ("Frooti", "Parle", "1L", 70.00),
    ("Real Orange Juice", "Dabur", "1L", 125.00),
    ("Tropicana Mixed Fruit", "Tropicana", "1L", 130.00),
    ("Red Bull", "Red Bull", "250ml", 125.00)
    ],

    "Snacks": [
    ("Lay's Classic", "Lay's", "52g", 20.00),
    ("Lay's Magic Masala", "Lay's", "52g", 20.00),
    ("Kurkure Masala Munch", "Kurkure", "90g", 30.00),
    ("Bingo Mad Angles", "Bingo", "70g", 25.00),
    ("Haldiram Bhujia", "Haldiram", "200g", 70.00),
    ("Balaji Wafers", "Balaji", "90g", 30.00),
    ("Too Yumm Chips", "Too Yumm", "75g", 30.00),
    ("Uncle Chips", "Uncle Chips", "50g", 20.00),
    ("Pringles Original", "Pringles", "107g", 120.00),
    ("Doritos Nacho Cheese", "Doritos", "82g", 50.00)
    ],


    "Personal Care": [
        ("Colgate Toothpaste", "Colgate", "200g", 120.00),
        ("Dove Shampoo", "Dove", "340ml", 250.00),
        ("Head and Shoulders Shampoo", "Head and Shoulders", "340ml", 280.00),
        ("Lux Soap", "Lux", "100g", 40.00),
        ("Dettol Handwash", "Dettol", "250ml", 110.00),
        ("Nivea Cream", "Nivea", "100ml", 150.00),
        ("Himalaya Face Wash", "Himalaya", "100ml", 140.00),
        ("Pears Soap", "Pears", "125g", 55.00),
        ("Clinic Plus Shampoo", "Clinic Plus", "175ml", 120.00),
        ("Lifebuoy Soap", "Lifebuoy", "100g", 35.00)
    ],

    "Household": [
        ("Surf Excel Detergent", "Surf Excel", "1kg", 220.00),
        ("Ariel Detergent", "Ariel", "1kg", 230.00),
        ("Vim Dishwash", "Vim", "500ml", 110.00),
        ("Harpic Toilet Cleaner", "Harpic", "500ml", 95.00),
        ("Lizol Floor Cleaner", "Lizol", "500ml", 120.00),
        ("Scotch Brite Scrub", "Scotch Brite", "Pack of 3", 90.00),
        ("Colin Glass Cleaner", "Colin", "500ml", 110.00),
        ("Tide Detergent", "Tide", "1kg", 180.00),
        ("Good Knight Repellent", "Good Knight", "45 nights", 95.00),
        ("Hit Mosquito Spray", "Hit", "400ml", 220.00)
    ],

    "Cooking Oil": [
        ("Fortune Sunflower Oil", "Fortune", "1L", 160.00),
        ("Saffola Gold Oil", "Saffola", "1L", 190.00),
        ("Tata Palmolein Oil", "Tata", "1L", 150.00),
        ("Freedom Sunflower Oil", "Freedom", "1L", 155.00),
        ("Gemini Oil", "Gemini", "1L", 170.00),
        ("Dhara Mustard Oil", "Dhara", "1L", 175.00),
        ("Patanjali Mustard Oil", "Patanjali", "1L", 165.00),
        ("Groundnut Oil", "Healthy Choice", "1L", 180.00),
        ("Rice Bran Oil", "Fortune", "1L", 175.00),
        ("Coconut Oil", "Parachute", "1L", 210.00)
    ],

    "Bakery": [
        ("Britannia Bread", "Britannia", "400g", 45.00),
        ("Modern Bread", "Modern", "400g", 40.00),
        ("Brown Bread", "Harvest Gold", "400g", 55.00),
        ("Milk Bread", "Britannia", "400g", 50.00),
        ("Rusk", "Britannia", "300g", 70.00),
        ("Pav Bread", "Modern", "200g", 35.00),
        ("Chocolate Cup Cake", "Monginis", "Pack of 2", 80.00),
        ("Blueberry Muffin", "Monginis", "Pack of 2", 100.00),
        ("Butter Cookies", "Sunfeast", "200g", 90.00),
        ("Croissant", "Monginis", "100g", 60.00)
    ],

    "Frozen Foods": [
        ("McCain French Fries", "McCain", "750g", 180.00),
        ("McCain Nuggets", "McCain", "400g", 160.00),
        ("Frozen Green Peas", "Safal", "500g", 90.00),
        ("Frozen Sweet Corn", "Safal", "500g", 100.00),
        ("Frozen Paratha", "ITC", "400g", 120.00),
        ("Frozen Samosa", "McCain", "400g", 130.00),
        ("Frozen Pizza", "ITC", "300g", 200.00),
        ("Frozen Momos", "Prasuma", "400g", 180.00),
        ("Frozen Paneer", "Amul", "200g", 110.00),
        ("Frozen Snacks", "McCain", "500g", 150.00)
    ],

    "Stationery": [
        ("Classmate Notebook", "Classmate", "200 pages", 80.00),
        ("Apsara Pencil", "Apsara", "Pack of 10", 50.00),
        ("Nataraj Pencil", "Nataraj", "Pack of 10", 40.00),
        ("Reynolds Pen", "Reynolds", "Pack of 5", 60.00),
        ("Cello Pen", "Cello", "Pack of 5", 70.00),
        ("Fevicol Adhesive", "Fevicol", "100g", 50.00),
        ("Camlin Colour Set", "Camlin", "12 colors", 120.00),
        ("Eraser", "Nataraj", "Pack of 5", 25.00),
        ("Sharpener", "Apsara", "Pack of 5", 30.00),
        ("Geometry Box", "Camlin", "1 box", 150.00)
    ]
}

# for product_category, product in PRODUCT_CATALOG.items():
#     print(product_category, product)

# # for keys in PRODUCT_CATALOG.keys():
# #     print(keys)

# for product in PRODUCT_CATALOG["Beverages"]:
#     print(product)


# for product_category, products in PRODUCT_CATALOG.items():
#     for product_name, brand , unit , price  in products:
#         print( product_name, product_category, brand , unit , price )



os.makedirs("data/raw", exist_ok=True)

with open("data/raw/product_master.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "product_name",
        "category",
        "brand",
        "unit",
        "price"
    ])

    for category, products in PRODUCT_CATALOG.items():

        for product_name, brand, unit, price in products:

            writer.writerow([
                product_name,
                category,
                brand,
                unit,
                price
            ])