'''
Question 2
Using sample-file.txt:
- Read the file and split into tokens (words)
- Convert all tokens to lowercase
- Remove punctuation characters from the beginning and end of each
- Keep only tokens that contain at least two alphabetic characters
- Construct bigrams (pairs of consecutive cleaned words)
- Count the frequency of each bigrams
- Print the 5 most frequent bigrams in descending order, format:
  word1 word2 -> count
'''
import string

word_list = []

# Breaks down the file into words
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

bigram_list = []

# Creates a list of bigrams
for i in range(0, len(word_list)-1):
    bigram = f"{word_list[i]} {word_list[i+1]}"
    bigram_list.append(bigram)

# Creates a dictionary mapping bigrams to their frequency
bigram_count_dict = {}
for bigram in bigram_list:
    if bigram in bigram_count_dict.keys():
        bigram_count_dict[bigram] += 1
    else:
        bigram_count_dict[bigram] = 1

# Sorts the dictionary in descending order by making a list of tuples
sorted_bigram_count_list = sorted(bigram_count_dict.items(), key=lambda x:x[1], reverse=True)

# Creates a list of the five most frequent bigrams
five_most_frequent_bigrams = []
for element in range(0,5):
    five_most_frequent_bigrams.append(f"{sorted_bigram_count_list[element][0]} -> {sorted_bigram_count_list[element][1]}")

print(five_most_frequent_bigrams)
