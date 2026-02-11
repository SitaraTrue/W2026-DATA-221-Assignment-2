'''
Question 1:
- Using sample-file.txt:
- Read the file and split it into tokens (words)
- Convert tokens to lowercase
- Remove punctuation characters from the beginning and end of each
- Keep only tokens that contain at least two alphabetic characters
- Count word frequencies and print the 10 most frequent words in
  descending order, format: word -> count
'''
import string

word_list = []

# Breaks down the file into tokens
with open("sample-file.txt", 'r') as read_file:
    for line in read_file:
        for word in line.split():

            # Converts to lowercase
            word = word.lower()

            # Stripping punctuation
            if word[0] in string.punctuation:
                word = word.replace(word[0], "")
            if word[-1] in string.punctuation:
                word = word.replace(word[-1], "")

            # Creates a list of words with at least 2 alphabetical characters
            for char in word:
                if char in string.punctuation:
                    word_without_punctuation = word.replace(char, "")
                else:
                    word_without_punctuation = word
            if len(word_without_punctuation) >= 2:
                word_list.append(word)

# Creates a dictionary mapping a word to its frequency
word_and_frequency= {}
for word in word_list:
    if word in word_and_frequency.keys():
        word_and_frequency[word] += 1
    else:
        word_and_frequency[word] = 1

# Sorts the dictionary in descending order by making a list of tuples
sorted_word_count_list = sorted(word_and_frequency.items(), key=lambda x:x[1], reverse=True)

# Creates a list of the 10 most frequent words
ten_most_frequent_words = []
for element in range(0, 10):
    ten_most_frequent_words.append(f"{sorted_word_count_list[element][0]} -> {sorted_word_count_list[element][1]}")

print(ten_most_frequent_words)




