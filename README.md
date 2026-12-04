# 🔗 URL Shortener API

A REST API that shortens URLs: it generates a unique short code for any URL, redirects visitors automatically, and tracks the number of clicks per link.

**🔗 Live demo:** https://url-shortener-api-9fj8.onrender.com/docs

## 🚀 Highlights

- Unique short code generation (collisions handled automatically)
- Native HTTP redirect (307) to the original URL
- Click counting per link
- Clear split between protected routes (creation, stats) and the public redirect route
- API secured with an API key (`X-API-Key` header) on sensitive endpoints
- Automated tests, containerized, deployed in production

## 🛠️ Stack

FastAPI · PostgreSQL · SQLAlchemy · Pydantic · Pytest · Docker · Render

## 📡 Endpoints

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| GET | `/health` | No | API status |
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
  "created_at": "2026-11-01T22:54:33.013102"
}
```

## ⚙️ Quick start

```bash
git clone https://github.com/mohyieddine-kamal/url-shortener-api.git
cd url-shortener-api
pip install -r requirements.txt
# .env: DATABASE_URL, API_KEY
uvicorn main:app --reload
```

Or with Docker, without installing anything:
```bash
docker compose up --build
```

## ✅ Tests

```bash
python3 -m pytest
```

## 🔮 Future work

Advanced statistics (clicks per day, geolocation), automatic link expiration, and a web interface to manage links without calling the API.
