from random import randint


class Die:
    """A simple model of a die."""

    def __init__(self, sides=6):
        """Initialize the number of sides."""
        self.sides = sides

    def roll_die(self):
        """Print a random number between 1 and the number of sides."""
        result = randint(1, self.sides)
        print(result, end=' ')


# 6-sided die
d6 = Die()
print("10 rolls of a 6-sided die:")
for _ in range(10):
    d6.roll_die()

# 10-sided die
d10 = Die(10)
print("\n\n10 rolls of a 10-sided die:")
for _ in range(10):
    d10.roll_die()

# 20-sided die
d20 = Die(20)
print("\n\n10 rolls of a 20-sided die:")
for _ in range(10):
    d20.roll_die()
print()