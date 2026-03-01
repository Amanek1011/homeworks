import requests
from bs4 import BeautifulSoup

url = 'https://manascinema.com/schedule'
def get_data(url):
    try:
        responce = requests.get(url)
        if responce.status_code == 200:
            soup = BeautifulSoup(responce.text, 'lxml')
            films = soup.find_all('div',class_= 'creation-schedule-item')
            for i in films:
                name = i.find('a', class_="creation-details")
                image = i.find('div', class_='creation-wrapper')
                genre = i.find('div', class_='creation-genre')
                with open('../txt_files/films.txt', 'a', encoding='utf-8') as f:
                    f.write(f'Название:{name}, Картинка:{image},Жанр:{genre} \n')
        else:
            print(f'Ошибка! {responce}')
    except Exception:
        raise Exception

get_data(url)

# Я не понял как правильно перенести данные