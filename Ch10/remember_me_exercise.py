from pathlib import Path
import json


def get_stored_user_info(path):
    """Get stored user info if available."""
    if path.exists():
        contents = path.read_text()
        user_info = json.loads(contents)
        return user_info
    else:
        return None


def get_new_user_info(path):
    """Prompt for new user info and store it."""
    user_info = {}
    user_info['username'] = input("What is your name? ")
    user_info['city'] = input("What city do you live in? ")
    user_info['language'] = input(
        "What's your favorite programming language? ")

    contents = json.dumps(user_info)
    path.write_text(contents)
    return user_info


def greet_user():
    """Greet the user and show what we remember about them."""
    path = Path('test/Ch10/user_info.json')
    user_info = get_stored_user_info(path)
    if user_info:
        print(f"Welcome back, {user_info['username']}!")
    else:
        user_info = get_new_user_info(path)
        print(f"We'll remember you when you come back, "
              f"{user_info['username']}!")

    print("\nHere's what I remember about you:")
    for key, value in user_info.items():
        print(f"- {key.title()}: {value}")


greet_user()
