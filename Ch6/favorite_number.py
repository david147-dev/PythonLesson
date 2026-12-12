favorite_numbers = {
    'david': [7, 9],
    'emma': [3, 13, 33],
    'leo': [21],
    'sara': [9, 18],
    'mike': [42, 100],
}

for name, numbers in favorite_numbers.items():
    print(f"\n{name.title()}'s favorite numbers are:")
    for number in numbers:
        print(f"\t{number}")