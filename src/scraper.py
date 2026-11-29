from bs4 import BeautifulSoup
from requests import get, exceptions
from requests import status_codes

url ="https://www.scrapethissite.com/pages/simple/?utm_source=chatgpt.com"
print(url)
response = get(url)
soup = BeautifulSoup(response.text, 'html.parser')
print(soup.prettify())