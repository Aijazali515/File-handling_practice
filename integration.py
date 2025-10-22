import csv
import json

# Create CSV file
users = [
    {"name": "Ali", "email": "ali@gmail.com", "age": 17},
    {"name": "Sara", "email": "sara@gmail.com", "age": 22},
    {"name": "John", "email": "john@gmail.com", "age": 25}
]

with open("users.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "email", "age"])
    writer.writeheader()
    writer.writerows(users)

# Read and filter
with open("users.csv", "r") as file:
    reader = csv.DictReader(file)
    filtered = [row for row in reader if int(row["age"]) > 18]

# Save to JSON file
with open("users.json", "w") as file:
    json.dump(filtered, file, indent=4)

print("Users older than 18 have been saved to users.json successfully!")