import requests
from bs4 import  BeautifulSoup

url = 'https://manascinema.com'
responce = requests.get(url)
soup = BeautifulSoup(responce.text, 'lxml')
films = soup.find_all('div', class_="creation-wrapper")
for i in films:
    name = i.find("div", class_="creation-title").text
    image = i.find("img").attrs["src"]
    print(url + image)
    with open("../txt_files/Manas.txt", "a", encoding='utf-8') as f:
        f.write(f"{name}, {url + image}\n")
