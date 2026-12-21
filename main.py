from utilities.dynamic_data import generate_test_data

data = generate_test_data()

print("Generated Test Data")
print("--------------------")

for key, value in data.items():
    print(f"{key}: {value}")