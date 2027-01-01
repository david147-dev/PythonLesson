print("Give me two numbers, and I'll add them.")

first = input("\nFirst number: ")
second = input("Second number: ")

try:
    answer = int(first) + int(second)
except ValueError:
    print("Sorry, both values need to be numbers.")
else:
    print(f"{first} + {second} = {answer}")