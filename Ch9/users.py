class User:
    """A simple model of a user profile."""

    def __init__(self, first_name, last_name, age, location, username):
        """Initialize the user's profile attributes."""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.age = age
        self.location = location
        self.username = username

    def describe_user(self):
        """Print a summary of the user's information."""
        print(f"\nName: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Location: {self.location}")
        print(f"Username: {self.username}")

    def greet_user(self):
        """Print a personalized greeting to the user."""
        print(f"Welcome back, {self.first_name}!")


user1 = User('David', 'Kaung', 18, 'Yangon', 'kaung')
user2 = User('Aung', 'Kyaw', 25, 'Mandalay', 'aungk')
user3 = User('Emma', 'Lee', 30, 'Seoul', 'emmalee')

user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()
