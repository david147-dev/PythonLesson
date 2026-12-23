from pathlib import Path

print("Enter the names of the guests. Type 'q' when you're finished.")

guest_names = ''
while True:
    name = input("\nName: ")
    if name == 'q':
        break
    print(f"Welcome, {name}!")
    guest_names += name + '\n'

path = Path('guest_book.txt')
path.write_text(guest_names)

print(f"\nGuests were saved to {path}.")
