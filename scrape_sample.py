# scrape_sample.py

import ssl
from urllib import request
from bs4 import BeautifulSoup

ssl._create_default_https_context = ssl._create_unverified_context

page = request.urlopen("https://example.com")

html = page.read()

soup = BeautifulSoup(html, "html.parser")

print(soup.title.text)