users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
        'age': 76,
        'languages': ['python', 'c'],
    },
    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
        'age': 66,
        'languages': ['rust'],
    },
    'khant': {
        'first': 'david',
        'last': 'khant',
        'location': 'yangon',
        'age': 27,
        'languages': ['python', 'java', 'sql'],
    },
}

for username, user_info in users.items():
    full_name = f"{user_info['first']} {user_info['last']}"
    print(f"\nUsername: {username}")
    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {user_info['location'].title()}")
    print(f"\tAge: {user_info['age']}")

    if len(user_info['languages']) == 1:
        print("\tFavorite language:")
    else:
        print("\tFavorite languages:")

    for language in user_info['languages']:
        print(f"\t\t- {language.title()}")