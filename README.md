# 🔗 URL Shortener API

A REST API that shortens URLs: it generates a unique short code for any URL, redirects visitors automatically, and tracks the number of clicks per link.

**🔗 Live demo:** https://url-shortener-api-9fj8.onrender.com/docs (interactive API docs. Free hosting: the first request can take up to a minute while the service wakes up.)

## 🚀 Highlights

- Unique short codes, drawn with `secrets` so they can't be guessed; the database's unique constraint settles collisions, even between simultaneous requests
- Native HTTP redirect (307) to the original URL
- Click counting per link, with an atomic SQL increment so simultaneous clicks are all counted
- Clear split between protected routes (creation, stats) and the public redirect route
- API secured with an API key (`X-API-Key` header) on sensitive endpoints
- `/health` also checks the database connection
- Automated tests, containerized, deployed in production

## 🛠️ Stack

FastAPI · PostgreSQL (Neon) · SQLAlchemy · Pydantic · Pytest · Docker · Render

## 📡 Endpoints

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| GET | `/health` | No | API and database status |
| POST | `/shorten` | Yes | Create a short link |
| GET | `/{code}` | No | Redirect to the original URL |
| GET | `/stats/{code}` | Yes | Link statistics (clicks, creation date, original URL) |

```bash
curl -X POST "https://url-shortener-api-9fj8.onrender.com/shorten" \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://example.com/a-very-long-link"}'
```

```json
{
  "short_code": "O4VsrZ",
  "original_url": "https://example.com/a-very-long-link",
  "click_count": 0,
  "created_at": "2026-11-01T22:54:33.013102Z"
}
```

## ⚙️ Quick start

```bash
git clone https://github.com/mohyieddine-kamal/url-shortener-api.git
cd url-shortener-api
pip install -r requirements.txt
cp .env.example .env   # then fill in DATABASE_URL and API_KEY
uvicorn main:app --reload
```

Or with Docker, without installing anything:
```bash
docker compose up --build
```

## ✅ Tests

The tests use a PostgreSQL database (any empty one):

```bash
pip install -r requirements-dev.txt
DATABASE_URL=postgresql://user:password@localhost:5432/urlshortener_test python3 -m pytest
```

## ☁️ Deployment

The demo runs on Render (Docker) with a serverless PostgreSQL database on Neon. Render passes the port in `$PORT`, and the API accepts the Neon connection string as is (`postgres://` or `postgresql://`).

## 🔮 Future work

Advanced statistics (clicks per day, geolocation), automatic link expiration, and a web interface to manage links without calling the API.
