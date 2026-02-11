'''
Question 8
Using the page https://en.wikipedia.org/wiki/Data_science:
- Extract all <h2> section headings from the main content area (div with
  id mw-content-text)
- Do not include headings containing the words: Referenecs, External links,
  See also, or Notes
- Remove any [edit] text from headings
- Save the headings to headings.txt, one per line, in order
'''
import requests
from bs4 import BeautifulSoup

# Required to scrape wikipedia
user_agent = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

# Parses page html
wiki_html = requests.get("https://en.wikipedia.org/wiki/Data_science", headers=user_agent).text
soup = BeautifulSoup(wiki_html, 'html5lib')

# Finding all h2 tags under the div tag with id "mw-content-text"
div_tag = soup.find('div', id='mw-content-text')
headings = []
for h2_tag in div_tag.find_all('h2'):

    # Excluding headings with certain words
    if ("References" in h2_tag) or ("External links" in h2_tag) or ("See also" in h2_tag) or ("Notes" in h2_tag):
        continue
    else:
        headings.append(h2_tag.get_text())

# Writing each heading to a new line in a new file
new_file = open("headings.txt", 'w')
for heading in headings:
    new_file.write(heading + '\n')
new_file.close()