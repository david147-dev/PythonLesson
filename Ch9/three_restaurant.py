class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant's name and cuisine type."""
        self.restaurant_name = restaurant_name.title()
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Print the restaurant's name and cuisine type."""
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        """Print a message saying the restaurant is open."""
        print(f"{self.restaurant_name} is now open!")


restaurant1 = Restaurant('Shan Noodle House', 'Burmese')
restaurant2 = Restaurant('Sakura Sushi', 'Japanese')
restaurant3 = Restaurant('Mama Mia', 'Italian')

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()
