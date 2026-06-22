import ssl
from urllib import request

ssl._create_default_https_context = ssl._create_unverified_context

page = request.urlopen("https://example.com")

print(type(page))
print(page.status)
