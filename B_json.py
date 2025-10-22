import json

# Create dictionary
students = [
    {"name": "Ali", "age": 19, "marks": 85},
    {"name": "Sara", "age": 20, "marks": 68},
    {"name": "John", "age": 21, "marks": 92}
]

# Write to JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

# Read JSON file
with open("students.json", "r") as file:
    data = json.load(file)

# Print students with marks > 70
print("Students with marks > 70:")
for s in data:
    if s["marks"] > 70:
        print(s)

# Convert to JSON string
json_string = json.dumps(data, indent=4)
print("\nJSON String Format:\n", json_string)