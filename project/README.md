# Unified HR System (Web + Desktop + Mobile + Shared Backend)

## Project structure

- `backend/` — FastAPI backend with single API for all clients.
- `frontend/web/` — web client for HR/managers.
- `frontend/desktop/` — Python desktop sample client for employees.
- `frontend/mobile/` — mobile API module (React Native style) for executives.

## Backend

### Features

- FastAPI + SQLAlchemy.
- JWT auth with roles: `manager`, `employee`, `executive`.
- Shared endpoints:
  - `POST /auth/login`
  - `GET /employees`
  - `POST /employees`
  - `GET /courses`
  - `POST /courses`
  - `GET /reports`
  - `GET /dashboard`

### Run backend

```bash
cd project/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Swagger UI: `http://127.0.0.1:8000/docs`

Demo users (created at startup):

- manager / manager123
- employee / employee123
- executive / executive123

## Web client (manager)

```bash
cd project/frontend/web
npm install
npm start
```

`npm start` теперь поднимает и веб-сервер, и FastAPI бэкенд одновременно.

Open browser and click **Load employees**. Client logs in via `/auth/login` and reads `/employees`.

## Desktop client (employee)

```bash
cd project/frontend/desktop
python -m venv .venv
source .venv/bin/activate
pip install requests
python client.py
```

## Mobile client (executive)

- Use `frontend/mobile/api.js` in React Native project.
- Set `API_URL` to your computer LAN IP (or ngrok URL).

Example:

```js
const token = await login("executive", "executive123");
const dashboard = await getDashboard(token);
console.log(dashboard);
```

Run React Native app:

```bash
react-native run-android
# or
react-native run-ios
```

## Notes

- Current DB is SQLite (`hr_system.db`) for quick local development.
- To migrate to PostgreSQL, replace `DATABASE_URL` in `backend/app/database.py`.
- All clients are connected to one backend and one API contract.
