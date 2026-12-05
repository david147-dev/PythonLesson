languages = ['Python', 'Java', 'C++', 'JavaScript', 'Ruby']

print(languages[0])
print(languages[-1])

languages[2] = 'Go'
print(languages)

languages.append('Rust')
languages.insert(1, 'TypeScript')
print(languages)

del languages[0]
print(languages)

popped_language = languages.pop()
print(popped_language)
print(languages)

languages.remove('Ruby')
print(languages)

print(sorted(languages))
print(sorted(languages, reverse=True))
print(languages)

languages.reverse()
print(languages)

languages.sort()
print(languages)

languages.sort(reverse=True)
print(languages)

print(len(languages))