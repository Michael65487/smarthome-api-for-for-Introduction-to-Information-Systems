# Smart Home API

Информационная система «Умный дом» — учебный проект по курсу «Введение в информационные системы».

## Возможности

- Управление домами, владельцами, комнатами и устройствами
- REST API на Django REST Framework
- Хранение показаний датчиков в InfluxDB
- Веб-интерфейс (Bootstrap + Chart.js)
- Документация API (OpenAPI / Swagger)

## Технологии

- Python 3.12+
- Django 6
- Django REST Framework
- PostgreSQL
- InfluxDB 2.7
- Bootstrap 5
- Chart.js

## Структура проекта
smarthome/

├── devices/                # Основное приложение
│   ├── models.py           # Модели: Owner, Home, Room, Device
│   ├── serializers.py      # Сериализаторы DRF
│   ├── views.py            # API + HTML-страницы
│   ├── urls.py
│   ├── influx.py           # Работа с InfluxDB
│   └── templates/devices/  # HTML-шаблоны
├── smarthome/              # Настройки проекта
├── manage.py
└── README.md

## Установка и запуск

### Клонирование

git clone https://github.com/Michael65487/smarthome-api-for-for-Introduction-to-Information-Systems.git
cd smarthome-api-for-for-Introduction-to-Information-Systems

### Виртуальное окружение

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### Переменное окружение

SECRET_KEY=ваш-секретный-ключ
INFLUXDB_URL=http://localhost:8086
INFLUXDB_TOKEN=ваш-токен
INFLUXDB_ORG=smarthome
INFLUXDB_BUCKET=sensors

### База данных PostgreSQL

CREATE USER sh_rdb_user WITH PASSWORD 'your_password';
CREATE DATABASE sh_rdb OWNER sh_rdb_user;

### Миграции 

python manage.py migrate
python manage.py createsuperuser

### IndluxDB

docker start influxdb
#или
docker run -d --name influxdb -p 8086:8086 influxdb:2.7

### Запуск 
python manage.py runserver

## Основные адреса

[127.0.0.1/api/pages](http://127.0.0.1:8000/api/pages/)	Главная страница
[127.0.0.1/api/pages/homes](http://127.0.0.1:8000/api/pages/homes/)	Список домов
[127.0.0.1/api/pages/devices](http://127.0.0.1:8000/api/pages/devices/)	Список устройств
[127.0.0.1/api/pages/sensors](http://127.0.0.1:8000/api/pages/sensors/)	График датчиков
[127.0.0.1/api](http://127.0.0.1:8000/api/)	REST API
[127.0.0.1/api/docs](http://127.0.0.1:8000/api/docs/)	Swagger-документация
[127.0.0.1/admin](http://127.0.0.1:8000/admin/)	Админ-панель