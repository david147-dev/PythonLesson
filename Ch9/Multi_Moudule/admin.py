"""Classes for modeling administrators."""

from users import User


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