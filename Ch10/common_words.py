from pathlib import Path


def count_word(path, word):
    """Count how many times a word appears in a text file."""
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f"Sorry, the file {path} does not exist.")
    else:
        count = contents.lower().count(word)
        print(f"'{word}' appears about {count:,} times in {path}.")


filenames = ['alice.txt', 'pride_and_prejudice.txt', 'frankenstein.txt']
for filename in filenames:
    absolute_path = "test/Ch10/"
    path = Path(absolute_path + filename)
    count_word(path, 'the')
    print()