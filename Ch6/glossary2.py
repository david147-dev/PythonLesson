glossary = {
    'list': 'A collection of items in a particular order.',
    'tuple': 'A list whose items cannot be changed.',
    'loop': 'A way to repeat code for each item in a collection.',
    'slice': 'A specific group of items taken from a list.',
    'conditional test': 'An expression that evaluates to True or False.',
    'dictionary': 'A collection of key-value pairs.',
    'key-value pair': 'A set of values linked to each other in a dictionary.',
    'if statement': 'Code that runs only when a test is True.',
    'f-string': 'A string that can include variable values inside braces.',
    'range': 'A function that generates a series of numbers.',
}

for word, meaning in glossary.items():
    print(f"{word.title()}:\n\t{meaning}\n")
