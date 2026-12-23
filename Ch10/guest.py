from pathlib import Path

name = input("What's your name? ")

path = Path('guest.txt')
path.write_text(name)

print(f"Thanks, {name}! Your name has been saved to {path}.")