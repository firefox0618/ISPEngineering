# ISPEngineering

Чистая база проекта LMS-платформы и учебных материалов по курсу `ISP Engineer`.

## Структура

- `frontend/` — текущий фронтенд сайта: `landing`, `login`, `register`, `workspace`, стили, анимации и клиентский JS.
- `backend/` — Django backend, auth, API, страницы, модели курса и админка.
- `docs/` — карта курса и общие документы.
- `docs/course-map/` — roadmap, module map, glossary, progress tracker.
- `docs/course-topics-outline.md` — полный outline тем курса по порядку усложнения.
- `tracks/` — материалы по учебным трекам.
- `tracks/prep/` — базовая подготовка.
- `tracks/main/` — основной путь до первой работы.
- `tracks/advanced/` — продвинутые темы ISP.
- `content/` — вспомогательные учебные материалы.
- `content/quizzes/` — банк вопросов.
- `content/labs/` — лабораторные и troubleshooting-сценарии.

## Быстрый старт в WSL

```bash
cd /home/rudolf/Project/ISPEngineering/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_course_modules
python manage.py seed_demo_user
python manage.py runserver
```

После запуска:

- сайт: `http://127.0.0.1:8000/landing.html`
- кабинет: `http://127.0.0.1:8000/workspace.html`

## Куда смотреть в первую очередь

1. `frontend/workspace.html` и `frontend/style.css` — интерфейс кабинета и страницы курса.
2. `backend/webapp/views.py` — серверная логика страниц `landing` и `workspace`.
3. `docs/course-topics-outline.md` — основной список модулей и уроков.
4. `docs/course-map/module-map.md` и `docs/course-map/master-roadmap.md` — логика развития курса.
5. `tracks/` и `content/` — материалы для наполнения уроков, практики и тестов.
