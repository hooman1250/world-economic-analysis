import requests



url = 'https://books.toscrape.com/catalogue/page-2.html'
print(requests.get(url).text)