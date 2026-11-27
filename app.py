
# sample.py

name = input("Enter your name: ")
print(f"Hello, {name}!")

# Basic calculation
num1 = 10
num2 = 20
total = num1 + num2

print(f"The sum of {num1} and {num2} is {total}")

# Loop example
for i in range(1, 6):
    print(f"Number: {i}")

# Function example
def greet_user(username):
    return f"Welcome, {username}!"

print(greet_user(name))

