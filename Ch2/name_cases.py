"""
This file is created by David Kaung
modified 4.11.2026 by TZW
"""
my_name = "David Kaung"
my_name_welcome = f"Hello {my_name},would you like to learn some Python today?"
#show welcome message
print(my_name_welcome)

print(my_name.title())
print(my_name.upper())
print(my_name.lower())

quote_one = "Will Rogers said \"Don't let yesterday use up too much of today.\""
quote_two = "John Wooden said \"Today is the only day. Yesterday is gone.\""

print(quote_one)
print(quote_two)

raw_name = " David Kaung  "
my_name_welcome = f"Hello {my_name}, \n\tWould you like to learn some Python today?"

print(my_name_welcome)
print(raw_name.lstrip())
print(raw_name.rstrip())
print(raw_name.strip())

# show file name onley
file_name = "python_notes.txt"
print(file_name.removesuffix(".txt"))

# to get 8 value 
# using + , - * , / , **
print(5 + 3)
print(10 - 2)
print(4 * 2)
print(16 / 2)
print(2**3)

#show my favorite number

favorite_number = 7
message = f"My favorite number is {favorite_number}."
print(message)