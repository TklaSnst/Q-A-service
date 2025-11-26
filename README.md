## Q&A Service

Минималистичный API для вопросов и ответов на FastAPI.

### Установка и запуск (локально)

```bash
cd "/home/knmknmknm/Work/test-case/q&a service"
python -m venv .venv
source .venv/bin/activate
pip install -e .

# Запустить PostgreSQL через docker
sudo docker compose up -d db

# Миграции и сервер
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

API будет доступен на `http://localhost:8000` (доки — `/docs`).


