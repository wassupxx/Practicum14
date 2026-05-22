N = int(input())
dictionary = {}

for _ in range(N):
    russian, english = input().split()
    dictionary[russian] = english

string = input().split()
translated_string = []
for word in string:
    if word in dictionary:
        translated_string.append(dictionary[word])
    else:
        translated_string.append(word)
print(' '.join(translated_string))