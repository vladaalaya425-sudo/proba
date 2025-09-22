from LxmlSoup import LxmlSoup
import requests
html = requests.get('https://www.wildberries.ru/').text
soup = LxmlSoup(html)
links = soup.find_all(
    'a', 
    class_ = 'product-card__link j-card-link j-open-full-product-card'
)
for i, link in enumerate(links):
    url = link.get("href")
    name = link.text()
    price = soup.find_all('div', class_ = 'product-card__price price')
    print(i)
    print(f"Url - {url}")
    print(f"Name - {name}")
    print(f"Price - {price}\n")
