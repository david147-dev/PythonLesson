from random import choice

possibilities = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a', 'b', 'c', 'd', 'e')
my_ticket = [3, 7, 'a', 'e']

attempts = 0

while True:
    attempts += 1

    winning_ticket = []
    while len(winning_ticket) < 4:
        pulled_item = choice(possibilities)
              
        if pulled_item not in winning_ticket:    
            winning_ticket.append(pulled_item)

    if set(winning_ticket) == set(my_ticket):
        break

print(f"My ticket: {my_ticket}")
print(f"Winning ticket: {winning_ticket}")
print(f"It took {attempts:,} draws for my ticket to win!")