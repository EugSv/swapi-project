# Проект SWAPI

* Создайте [виртуальное окружение](https://docs.python.org/3/library/venv.html) и активируйте его:
```shell script
python3 -m venv venv
```

* Активируйте его:
```shell script
source venv/bin/activate
```
или в Windowns
```shell script
source venv/Scripts/activate
```

* Обновите pip до последней версии:
```shell script
pip install --upgrade pip
```
* Установите зависимости:
```shell script
pip install -r requirements.txt
```
* После выполнения задания убедитесь что успешно пройдены все тесты
```shell script
pytest
```

## Запуск скрипта
```shell script
python swapi.py
```

После запуска в папке `data/` появятся файлы с данными из Star Wars API:
```
data/
├── films.txt
├── people.txt
├── planets.txt
├── species.txt
├── starships.txt
└── vehicles.txt
```
