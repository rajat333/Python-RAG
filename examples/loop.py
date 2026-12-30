my_vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

for key, value in my_vehicle.items():
    print(f"{key}: {value}")


vehicle2 = my_vehicle.copy()

vehicle2["number_of_tires"] = 4
print("Copied vehicle:", vehicle2)

del vehicle2["mileage"]

print("Vehicle after deleting mileage:", vehicle2)

print("Vehicle keys:", vehicle2.keys())