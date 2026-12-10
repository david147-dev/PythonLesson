favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

poll_list = ['jen', 'thant', 'phil', 'emma', 'edward']

for name in poll_list:
    if name in favorite_languages:
        print(f"Thank you for taking the poll, {name.title()}!")
    else:
        print(f"{name.title()}, please take our poll!")
