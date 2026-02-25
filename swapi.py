import requests
from pathlib import Path


class APIRequester:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, url):
        try:
            response = requests.get(f"{self.base_url}{url}")
            response.raise_for_status()
            return response
        except requests.exceptions.RequestException:
            print('Возникла ошибка при выполнении запроса')


class SWRequester(APIRequester):
    def get_sw_categories(self):
        try:
            response = self.get('/')
            return response.json().keys()
        except:
            print('Возникла ошибка при выполнении запроса')
            return []

    def get_sw_info(self, sw_type):
        try:
            response = self.get(f'/{sw_type}/')
            return response.text
        except:
            return '<ошибка на сервере SWAPI>'


def save_sw_data():
    sw = SWRequester('https://swapi.dev/api')
    Path('data').mkdir(exist_ok=True)

    for categoria in sw.get_sw_categories():
        info = sw.get_sw_info(categoria)
        with open(f'data/{categoria}.txt', 'w', encoding='utf-8') as x:
            x.write(info)

if __name__ == "__main__":
    save_sw_data()