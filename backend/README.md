# ISP Engineer Backend

Стек:

- `Django` — основной backend и админка
- `Django REST Framework` — API
- `SQLite` — локальная разработка
- `PostgreSQL` — production-ready конфигурация через env
- `TokenAuthentication` — базовая авторизация API

## Что уже есть

- регистрация пользователя
- вход по `username` или `email`
- текущий пользователь `/api/auth/me/`
- logout `/api/auth/logout/`
- модули курса `/api/courses/modules/`
- enrollment и личный прогресс
- страницы `landing`, `login`, `register`, `workspace` через Django

## Быстрый запуск

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_course_modules
.\.venv\Scripts\python.exe manage.py seed_demo_user
.\.venv\Scripts\python.exe manage.py runserver
```

API по умолчанию поднимается на `http://127.0.0.1:8000/`.

## Тестовый пользователь

- `demo_student`
- `DemoPass123!`
