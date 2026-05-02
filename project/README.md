# Единая HR-система: backend + web + desktop + mobile

## Что это
Это заготовка проекта, где **три клиента** (веб для HR/менеджеров, десктоп для сотрудников и мобильный для руководства) работают через **один общий backend API**.

## Структура

```text
project/
├── backend/
│   ├── app/
│   │   ├── main.py        # FastAPI эндпоинты
│   │   ├── auth.py        # JWT, роли, авторизация
│   │   ├── models.py      # SQLAlchemy модели
│   │   ├── schemas.py     # Pydantic схемы
│   │   └── database.py    # Подключение к БД
│   └── requirements.txt
├── frontend/
│   ├── web/               # Веб-клиент для HR/менеджеров
│   ├── desktop/           # Пример десктоп-клиента (Python)
│   └── mobile/            # Пример мобильного API-модуля
└── README.md
```

## Как это работает (коротко)
1. Клиент логинится на `POST /auth/login`, получает JWT.
2. Дальше клиент отправляет JWT в `Authorization: Bearer <token>`.
3. Backend проверяет токен и роль (`manager`, `employee`, `executive`).
4. В зависимости от роли разрешает или запрещает доступ к данным.
5. Все клиенты ходят в **одни и те же** API-эндпоинты.

## API (единый для всех клиентов)
- `POST /auth/login` — вход пользователя.
- `GET /employees` — список сотрудников.
- `POST /employees` — создание сотрудника (manager/executive).
- `GET /courses` — список курсов.
- `POST /courses` — создание курса (manager).
- `GET /reports` — отчёты (manager/executive).
- `GET /dashboard` — сводка для руководства (executive).

## Роли
- `manager` — управление сотрудниками и курсами.
- `employee` — базовый доступ (например, просмотр курсов).
- `executive` — отчёты и дашборд.

## Локальный запуск backend

```bash
cd project/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Swagger: `http://127.0.0.1:8000/docs`

## Демо-пользователи
Создаются автоматически при старте backend:
- `manager / manager123`
- `employee / employee123`
- `executive / executive123`

## Запуск web-клиента (и backend одной командой)

```bash
cd project/frontend/web
npm install
npm start
```

`npm start` поднимает:
- FastAPI backend (`127.0.0.1:8000`)
- веб-страницу клиента (через `serve`)

## Запуск desktop-клиента

```bash
cd project/frontend/desktop
python -m venv .venv
source .venv/bin/activate
pip install requests
python client.py
```

## Mobile (React Native)
Используй `frontend/mobile/api.js`.

Важно: в `API_URL` укажи LAN IP твоего компа или URL ngrok, если тестируешь на реальном телефоне.

Пример:

```js
const token = await login("executive", "executive123");
const dashboard = await getDashboard(token);
console.log(dashboard);
```

Запуск React Native:

```bash
react-native run-android
# или
react-native run-ios
```

## База данных
Сейчас используется SQLite (`hr_system.db`) для простого старта.
Если захочешь PostgreSQL, поменяй `DATABASE_URL` в `backend/app/database.py`.
