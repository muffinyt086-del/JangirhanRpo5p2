# KaspiBoard — Доска объявлений

Django-проект: доска объявлений с регистрацией, CRUD, избранным, VIP-объявлениями, REST API и системой отзывов.

## Локальный запуск

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

pip install -r req.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Открыть: http://127.0.0.1:8000

## Деплой на PythonAnywhere

1. Загрузить код через GitHub
2. Создать virtualenv и установить req.txt
3. Настроить WSGI
4. python manage.py migrate && collectstatic

## API

- `GET /api/ads/` — список объявлений
- `POST /api/ads/` — создать объявление (нужна авторизация)
