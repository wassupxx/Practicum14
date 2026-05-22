string = input()
words = string.split()
word_in_string = {}
for word in words:
    if word in word_in_string:
        word_in_string[word] += 1
    else:
        word_in_string[word] = 1

sorted_words = sorted(word_in_string.keys(), key=lambda word: word_in_string[word], reverse=True)
for word in sorted_words:
    print(word)
