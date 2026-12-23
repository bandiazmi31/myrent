# MyRent — Aplikasi Rental Mobil

Migrated from PHP/MySQL to **Python (FastAPI + Flask) + PostgreSQL**.

## Architecture

- **PostgreSQL** (`database/schema.sql`): Stores customer rental records in `tabel_biodata`.
- **FastAPI** (`backend/`): REST API backend using SQLAlchemy + `psycopg` and Pydantic v2 (`/api/rentals`, `/health`, OpenAPI docs at `/docs`).
- **Flask** (`frontend/`): Server-rendered web UI using Jinja2 templates that communicates with the FastAPI backend via `httpx`.

## Running with Docker Compose

```bash
docker compose up --build
```

- Web UI (Flask): http://localhost:5000
- REST API & Swagger Docs (FastAPI): http://localhost:8000/docs

## Running Locally

1. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Configure environment variables (see `.env.example`):
   ```bash
   export DATABASE_URL="postgresql+psycopg://myrent:myrent@localhost:5432/myrent"
   export API_BASE_URL="http://localhost:8000"
   ```
3. Start FastAPI backend:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
4. Start Flask frontend in another terminal:
   ```bash
   python -m frontend.app
   ```

## Running Tests

```bash
pytest
```
