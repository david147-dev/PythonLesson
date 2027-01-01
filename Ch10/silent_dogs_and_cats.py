from pathlib import Path


def print_pets(path):
    """Print the contents of a file, if it exists."""
    try:
        contents = path.read_text()
    except FileNotFoundError:
        pass
        # print(f"\nSorry, the file {path} could not be found.")
    else:
        print(f"\nNames in {path}:")
        print(contents.rstrip())


path = "test/Ch10/"
filenames = ['cats.txt', 'dog.txt']
for filename in filenames:
    print_pets(Path(path + filename))
