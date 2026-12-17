class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant's attributes."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        """Print the restaurant's name and cuisine type."""
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        """Print a message saying the restaurant is open."""
        print(f"{self.restaurant_name} is now open!")

    def set_number_served(self, number_served):
        """Set the number of customers that have been served."""
        self.number_served = number_served

    def increment_number_served(self, additional_served):
        """Add the given amount to the number of customers served."""
        self.number_served += additional_served


restaurant = Restaurant('Shan Noodle House', 'Burmese')
restaurant.describe_restaurant()

# Default value
print(f"Customers served: {restaurant.number_served}")

# Change the attribute directly
restaurant.number_served = 25
print(f"Customers served: {restaurant.number_served}")

# Change it with a method
restaurant.set_number_served(50)
print(f"Customers served: {restaurant.number_served}")

# Add one day of business
restaurant.increment_number_served(120)
print(f"Customers served: {restaurant.number_served}")
