# In a list of strings, identify which string has the most characters.

words = ["PHP", "Exercises", "Backend", "Python"]

# max = len(words[0])
# max_word = words[0]

# for i in range(1, len(words)):
#     if len(words[i])>max:
#         max = len(words[i])
#         max_word = words[i]

# print(max_word)

print(max(words, key = len))