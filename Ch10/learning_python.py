from pathlib import Path

path = Path('test/Ch10/learning_python.txt')
contents = path.read_text()


print(" Reading the entire file ")
print(contents)

# 2. Store the lines in a list, then loop over them
print("\n Looping over the lines ")
lines = contents.splitlines()
for line in lines:
    print(line)