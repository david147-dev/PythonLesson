class User:
    """A simple model of a user profile."""

    def __init__(self, first_name, last_name, age, location, username):
        """Initialize the user's profile attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.location = location
        self.username = username
        self.login_attempts = 0

    def describe_user(self):
        """Print a summary of the user's information."""
        print(f"\nName: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Location: {self.location}")
        print(f"Username: {self.username}")

    def greet_user(self):
        """Print a personalized greeting to the user."""
        print(f"Welcome back, {self.first_name}!")

    def increment_login_attempts(self):
        """Increase the number of login attempts by 1."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset the number of login attempts to 0."""
        self.login_attempts = 0


class Privileges:
    """A simple class to store and display admin privileges."""

    def __init__(self, privileges=None):
        """Initialize the list of privileges."""
        if privileges is None:
            privileges = []
        self.privileges = privileges

    def show_privileges(self):
        """List the privileges."""
        print("\nPrivileges:")
        if self.privileges:
            for privilege in self.privileges:
                print(f"- {privilege}")
        else:
            print("- This user has no privileges.")


class Admin(User):
    """A user with administrative privileges."""

    def __init__(self, first_name, last_name, age, location, username):
        """Initialize the parent attributes, then add a Privileges instance."""
        super().__init__(first_name, last_name, age, location, username)
        self.privileges = Privileges()


admin = Admin('Mg', 'Kaung', 23, 'Yangon', 'mgk')
admin.describe_user()

admin.privileges.show_privileges()   # Empty at first

admin.privileges.privileges = [
    'can add post', 'can delete post', 'can ban user']
admin.privileges.show_privileges()
