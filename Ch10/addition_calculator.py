print("Give me two numbers, and I'll add them.")
print("Enter 'q' to quit.")

while True:
    first = input("\nFirst number: ")
    if first == 'q':
        break
    second = input("Second number: ")
    if second == 'q':
        break

    try:
        answer = int(first) + int(second)
    except ValueError:
        print("Sorry, both values need to be numbers. Try again.")
    else:
        print(f"{first} + {second} = {answer}")