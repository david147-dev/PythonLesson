from pathlib import Path
import json

number = int(input("What's your favorite number? "))

path = Path('test/Ch10/favorite_number.json')
contents = json.dumps(number)
path.write_text(contents)

print("Thanks! I'll remember that.")