guests = ['Ada Lovelace', 'Aung San', 'Isaac Newton', 'Nikola Tesla', 'Albert Einstein', 'Alan Turing']

print("\nSorry, the new dinner table won't arrive in time. I can invite only two people for dinner.")

removed_guest = guests.pop()
print(f"Sorry {removed_guest}, I can't invite you to dinner.")

removed_guest = guests.pop()
print(f"Sorry {removed_guest}, I can't invite you to dinner.")

removed_guest = guests.pop()
print(f"Sorry {removed_guest}, I can't invite you to dinner.")

removed_guest = guests.pop()
print(f"Sorry {removed_guest}, I can't invite you to dinner.")

print(f"\nHello {guests[0]}, you are still invited to dinner.")
print(f"Hello {guests[1]}, you are still invited to dinner.")

del guests[0]
del guests[0]

print(guests)