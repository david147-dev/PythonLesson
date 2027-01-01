from pathlib import Path
import json

path = Path('test/Ch10/favorite_number.json')

if path.exists():
    contents = path.read_text()
    number = json.loads(contents)
    print(f"I know your favorite number! It's {number}.")
else:
    number = int(input("What's your favorite number? "))
    contents = json.dumps(number)
    path.write_text(contents)
    print("Thanks! I'll remember that.")