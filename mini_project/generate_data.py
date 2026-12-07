
import csv
import os
import random

os.makedirs("data", exist_ok=True)

suppliers = [
    "ABC Suppliers",
    "Global Traders",
    "Fresh Stock Ltd",
    "Metro Distributors",
    "Prime Wholesale"
]

products = [
    "Rice", "Wheat Flour", "Sugar", "Cooking Oil",
    "Milk", "Coffee", "Tea Powder", "Biscuits",
    "Soap", "Shampoo", "Toothpaste", "Detergent",
    "Notebook", "Pen", "Pencil", "Eraser",
    "Chips", "Juice", "Water Bottle", "Chocolate"
]

random.seed(42)

with open("data/inventory.csv", "w", newline="",
          encoding="utf-8") as file:

    columns = [
        "sku",
        "product_name",
        "supplier",
        "stock_on_hand",
        "avg_daily_sales",
        "lead_time_days",
        "unit_cost"
    ]

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()

    for i in range(1, 81):
        writer.writerow({
            "sku": f"SKU{i:03d}",
            "product_name": random.choice(products),
            "supplier": random.choice(suppliers),
            "stock_on_hand": random.randint(5, 200),
            "avg_daily_sales": random.randint(1, 20),
            "lead_time_days": random.randint(2, 15),
            "unit_cost": random.choice(
                [10, 20, 30, 50, 75, 100, 150, 200, 300]
            )
        })

print("Success! Created 80 inventory records.")
