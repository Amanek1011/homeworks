import requests
from bs4 import BeautifulSoup


def get_data(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "lxml")
            products = soup.find_all("div", class_="common__recommendations__list__item one-four")
            for product in products:
                name = product.find("div", class_="common__recommendations__list__item__title").text
                price = product.find("div", class_="common__recommendations__list__item__price__current").text
                image = product.find("a")["data-background-image"]
                with open("../txt_files/students.txt", "a") as f:
                    f.write(f"{name}, {price}, {image}\n")
        else:
            print(f"ОШИБКА {response}")
    except Exception as e:
        print(f" ERROR {e}")


urls = ["https://new.technodom.kg/category/fototehnika-i-kvadrokoptery",
        "https://new.technodom.kg/category/santehnika-instrumenty-otoplenie",
        "https://new.technodom.kg/category/bytovaja-tehnika",
        "https://new.technodom.kg/category/sport-turizm-bagazh"]


for url in urls:
    get_data(url)