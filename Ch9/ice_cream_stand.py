class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant's attributes."""
        self.restaurant_name = restaurant_name.title()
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


class IceCreamStand(Restaurant):
    """A restaurant that specializes in ice cream."""

    def __init__(self, restaurant_name, cuisine_type='ice cream'):
        """Initialize the parent attributes, then add flavors."""
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = []

    def show_flavors(self):
        """Display the available flavors."""
        print(f"\n{self.restaurant_name} has these flavors:")
        for flavor in self.flavors:
            print(f"- {flavor}")


stand = IceCreamStand('Frosty Corner')
stand.flavors = ['vanilla', 'chocolate', 'mango', 'durian']

stand.describe_restaurant()
stand.show_flavors()