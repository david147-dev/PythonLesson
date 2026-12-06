pizzas = ['pepperoni', 'margherita', 'hawaiian']
friend_pizzas = pizzas[:]

pizzas.append('mushroom')
friend_pizzas.append('bbq chicken')

print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)