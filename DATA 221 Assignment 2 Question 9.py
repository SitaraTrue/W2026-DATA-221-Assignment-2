'''
Question 9
Scrape the Wiki page: https://en.wikipedia.org/wiki/Machine_learning
- Locate the first table inside the main content area (div with id
  mw-content-text) that contains at least 3 data rows
- Extract the table header from <th> tags if present, otherwise create
  headers named col1, col2, etc.
- Some rows may have fewer columns that others, use empty strings for
  missing values
- Save the extracted table to wiki_table.csv
'''
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Required to scrape wikipedia
user_agent = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

# Parses page html
wiki_html = requests.get("https://en.wikipedia.org/wiki/Machine_learning", headers=user_agent).text
soup = BeautifulSoup(wiki_html, 'html5lib')

# Finds the div tag with the required id
div_tag = soup.find('div', id="mw-content-text")
for table_tag in div_tag.find_all('table'):
    table_data = []

    # Finds the th tag
    table_header = table_tag.find('th')
    table_header = table_header.get_text()

    # Iterates through all td tags
    for td_tag in table_tag.find_all('td', class_="sidebar-content"):
        row_data = []
        row_title = td_tag.find('div', class_='sidebar-list-title')
        row_data.append(row_title.get_text())

        # For each td tag, find its row data
        for row in td_tag.find_all('div', class_="sidebar-list-content mw-collapsible-content hlist"):

            # For each row, iterate through all its data
            for list_tag in row.find_all('li'):
                row_data.append(list_tag.get_text())

        # Appends all row data into a list
        table_data.append(row_data)

    # Loop stops when a table has more than 3 rows
    if len(table_data) >= 3:
        break

# Finds the longest sublist length
longest_sublist_length = 0
for row in table_data:
    length = len(row)
    if length > longest_sublist_length:
        longest_sublist_length = length

# Uses "None" as a placeholder for empty cells
for row in table_data:
    row_length = len(row)
    if row_length < longest_sublist_length:
        for j in range(0,longest_sublist_length):
            if j >= row_length:
                row.append(None)

# Creates column headers
column_headers = [table_header]
for i in range (1, longest_sublist_length):
    column_headers.append(f"col{i}")

# Converts to CSV
table_data.insert(0, column_headers)
table_data_df = pd.DataFrame(table_data)
table_data_df.to_csv("wiki_table.csv")
