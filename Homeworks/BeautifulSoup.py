import requests
from bs4 import  BeautifulSoup

url = "https://valuta.kg/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "lxml")
pages = soup.find_all("div", class_="kurs-bar__rates")
for page in pages:
    name = page.find("div", class_="kurs-bar__item kurs-bar__item--rate-names")
    rate_name = name.find_all("td")
    for rate in rate_name:
        print(rate.text.split()[0])
        print("---------"*5)
        rates = page.find("div", class_="kurs-bar__item kurs-bar__item--nbkr").text.split()
    print(rates[5:])