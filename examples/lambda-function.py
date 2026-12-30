from package.math import addition, subtraction, division, multiplication


func1 = lambda x: x *x;

func2 = lambda x, y: x + y;

print(func1(5))  # Output: 25
print(func2(3, 4))  # Output: 7

def apply_function(func, value):
    return func(value)

apply_result = apply_function(func1, 6)
print(apply_result)  # Output: 36


def print_numbers(*args):
    for num in args:
        print(num)

print_numbers(1, 2, 3, 4, 5)  # Output: 1 2 3 4 5


# keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="New York")


user_info = {
    "name": "Bob",
    "age": 25,
    "city": "Los Angeles"
}

for key, value in user_info.items():
    print(f"{key}: {value}")

user = ("Charlie", 28, "Chicago")
name, age, city = user
print(f"Name: {name}, Age: {age}, City: {city}")

for index, fruit in enumerate(["apple", "banana", "cherry"]):
    print(f"{index}: {fruit}")


print(addition(5, 3))  # Output: 8
print(subtraction(5, 3))  # Output: 2
print(multiplication(5, 3))  # Output: 15
print(division(5, 3))  # Output: 1.6666666666666667
