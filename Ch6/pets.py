pet_0 = {'name': 'max', 'animal': 'dog', 'owner': 'david'}
pet_1 = {'name': 'luna', 'animal': 'cat', 'owner': 'emma'}
pet_2 = {'name': 'coco', 'animal': 'rabbit', 'owner': 'leo'}

pets = [pet_0, pet_1, pet_2]

for pet in pets:
    print(f"\n{pet['name'].title()}:")
    print(f"\tKind of animal: {pet['animal']}")
    print(f"\tOwner: {pet['owner'].title()}")