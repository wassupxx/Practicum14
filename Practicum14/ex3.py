N = int(input())
dictionary = {}
for _ in range(N):
    word, antonym = input().split()
    dictionary[word] = antonym
    dictionary[antonym] = word
word_to_find = input()
if word_to_find in dictionary:
    print(dictionary[word_to_find])
else:
    print(word_to_find)