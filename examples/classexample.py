class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(self.__private_method())  # Calling the private method
        return f"Hello, my name is {self.name} and I am {self.age} years old."

    def is_adult(self):
        print(self.__str__())  # Calling the private method
        return self.age >= 18

    def __private_method(self):
        return "This is a private method."

    def __str__(self):
        return f"User(name={self.name}, age={self.age})"


user1 = User("Alice", 30)
print(user1.greet())  # Output: Hello, my name is Alice and I am 30 years old.
print(user1.is_adult())  # Output: True 
print(user1)  # Output: User(name=Alice, age=30)

