'''
Question 3
Using sample-file.txt:
- Identify sets of near-duplicate lines (lines that are identical after
  converting to lower-case and removing whitespace/punctuation)
- Print the number of such sets
- Print the first two sets you find, including line numbers and original
  lines
'''
import string

line_and_number = {}
original_line_and_number  ={}
counter = 1

# Breaks file down into lines
with open("sample-file.txt", 'r') as read_file:
    for original_line in read_file:
        # Coverts to lowercase
        line = original_line.lower()

        # Removes punctuation and white space
        line = line.rstrip()
        for char in line:
            if char in string.punctuation or char == " ":
                line = line.replace(char, "")

        # Creates dictionary mapping each line number to its cleaned line and one for the original line
        if line == '':
            counter += 1
            continue
        else:
            line_and_number[counter] = line
            original_line_and_number[counter] = original_line
            counter += 1

# Maps each line to how many times it repeats
line_repetitions_dictionary = {}
for number, line in line_and_number.items():
    if line in line_repetitions_dictionary.keys():
        line_repetitions_dictionary[line] += 1
    else:
        line_repetitions_dictionary[line] = 1

# Creates a list of only the lines that have repetitions
near_duplicates = []
for line, frequency in line_repetitions_dictionary.items():
    if frequency >= 2:
        near_duplicates.append(line)

print(f"The number of near-duplicate sets is {len(near_duplicates)}.")

# Creates a dictionary of the first two near duplicates and the lines they appear on
two_duplicate_sets = {}
for i in range(0,2):
    set_of_line_numbers = []
    for number, line in line_and_number.items():
        if line == near_duplicates[i]:
            set_of_line_numbers.append(number)

            # Gets back the original line to be printed to the console
            original_line = original_line_and_number[number]
    two_duplicate_sets[original_line] = set_of_line_numbers

print(two_duplicate_sets)

