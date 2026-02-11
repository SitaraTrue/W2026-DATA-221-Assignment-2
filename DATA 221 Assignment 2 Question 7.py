'''
Question 7
- Scrape the wiki page: https://en.wikipedia.org/wiki/Data_science
Using BeautifulSoup:
- Extract and print the page title from <title> tag
- Extract the first paragraph from the main article content inside the
  div with id mw-content-text
- The paragraph must contain at least 50 characters stripping whitespace
'''
import requests
from bs4 import BeautifulSoup

# Required to scrape wikipedia
user_agent = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

# Parses page html
wiki_html = requests.get("https://en.wikipedia.org/wiki/Data_science", headers=user_agent).text
soup = BeautifulSoup(wiki_html, 'html5lib')

# Finds the text in the title tag and first paragraph with mw-content-text id
title = soup.find('title').text
div_tag = soup.find('div', id='mw-content-text')
paragraphs = [p_tag.get_text() for p_tag in div_tag.find_all('p')]
for paragraph in paragraphs:
    paragraph = paragraph.rstrip()
    if len(paragraph) >= 50:
        first_paragraph = paragraph
        break

print(f"The title is: {title}")
print(f"First paragraph: {first_paragraph}")