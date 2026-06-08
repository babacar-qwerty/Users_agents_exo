from bs4 import BeautifulSoup
import lxml
import requests

url = 'https://quotes.toscrape.com/'
# Je cherche 
# On doit mettre sous forme de dictionnaire
header= {'User-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36'}
response= requests.get(url, headers=header)

agent= response.request.headers['User-Agent']
print(agent)
# print(response.text)