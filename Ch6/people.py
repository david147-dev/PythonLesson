person_0 = {
    'first_name': 'aung',
    'last_name': 'kyaw',
    'age': 25,
    'city': 'yangon',
}

person_1 = {
    'first_name': 'emma',
    'last_name': 'smith',
    'age': 30,
    'city': 'london',
}

person_2 = {
    'first_name': 'leo',
    'last_name': 'tanaka',
    'age': 22,
    'city': 'tokyo',
}

people = [person_0, person_1, person_2]

for person in people:
    full_name = f"{person['first_name']} {person['last_name']}"
    print(f"\nName: {full_name.title()}")
    print(f"Age: {person['age']}")
    print(f"City: {person['city'].title()}")