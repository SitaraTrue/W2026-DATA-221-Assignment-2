'''
Question 10
Write the function find_lines_containing(filename, keyword)
- Returns a list of (line_number, line_text) for lines that contain a
  keyword (case-insensitive), line numbers start at 1
- Print how many matching lines were found
- Print the first 3 matching lines (line number and text)
'''
import string

# Defines function
def find_lines_containing(filename, keyword):
    line_and_number = {}

    # Cleans keyword
    keyword = keyword.lower()
    for char in keyword:
        if char in string.punctuation:
            keyword = keyword.replace(char,"")

    # Cleans line and looks for keyword
    with open(filename, 'r') as file:
        counter = 1
        for line in file:
            cleaned_line=line.lower()

            for char in line:
                if char in string.punctuation:
                    cleaned_line = cleaned_line.replace(char, "")

            # Saves lines with the keywords to dictionary mapping line number to the line
            if keyword in cleaned_line:
                line_and_number[counter] = line

            counter += 1
    file.close()

    # Prints number of lines with keyword and the first three examples
    print(f"There were {len(line_and_number)} lines containing {keyword}.")
    new_counter = 0
    for number, line in line_and_number.items():
        print(number, line)
        new_counter += 1
        if new_counter >= 3:
            break

find_lines_containing('sample-file.txt','lorem')