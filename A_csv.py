import csv

# Create CSV file
products = [
    {"id": 1, "name": "Laptop", "price": 800, "quantity": 5},
    {"id": 2, "name": "Mouse", "price": 250, "quantity": 10},
    {"id": 3, "name": "Keyboard", "price": 600, "quantity": 6}
]

with open("products.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name", "price", "quantity"])
    writer.writeheader()
    writer.writerows(products)

# Read CSV file
with open("products.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

# Calculate total value
total = sum(int(p["price"]) * int(p["quantity"]) for p in data)
print(f"\nTotal value of all products: {total}")

# Print products with price > 500
print("\nProducts with price > 500:")
for p in data:
    if int(p["price"]) > 500:
        print(p)

# Append a new product
new_product = {"id": 4, "name": "Monitor", "price": 1000, "quantity": 3}

with open("products.csv", "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name", "price", "quantity"])
    writer.writerow(new_product)

print("\nNew product added successfully!")