# NutriMatch — Backend

FastAPI + SQLAlchemy 2 + Alembic. Xử lý API, thuật toán (TDEE, ghép món) và script cào công thức Việt.

## Cài đặt (Windows / PowerShell)

Yêu cầu: **Python 3.11–3.14** (đã kiểm thử trên 3.14.7).

```powershell
py -3.14 -m venv .venv          # hoặc: python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

`requirements*.txt` chỉ ghi ràng buộc tối thiểu. Phiên bản chính xác đã cài nằm ở
`requirements.lock.txt` (sinh bằng `pip freeze`) — dùng khi cần dựng lại y hệt môi trường.

## Database

Cần PostgreSQL 16 với extension `pg_trgm` + `unaccent`.

**Cách A — Docker** (khi máy bật được WSL2/Hyper-V): `docker compose up -d` ở thư mục gốc.

**Cách B — Postgres native** (môi trường dev hiện tại): PostgreSQL 16 cài qua
`winget install PostgreSQL.PostgreSQL.16` (superuser `postgres` / mật khẩu `postgres`, port 5432).
Tạo role + DB + extension một lần:

```powershell
$env:PGPASSWORD="postgres"
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -f scripts\bootstrap_db.sql
```

`.env` mặc định đã trỏ đúng: `postgresql+psycopg://nutrimatch:nutrimatch@localhost:5432/nutrimatch`.

## Chạy

```powershell
alembic upgrade head                  # tạo bảng + GIN trigram index
python -m scripts.seed_ingredients    # ~101 nguyên liệu Việt (idempotent theo slug)
python -m scripts.seed_recipes        # 16 công thức Việt (chạy sau seed_ingredients)
uvicorn app.main:app --reload         # http://localhost:8000/docs
```

## Kiểm thử & lint

```powershell
pytest
ruff check .
black --check .
```

## Cấu trúc

```
app/
├── main.py            khởi tạo FastAPI, CORS, mount router, (tuỳ chọn) scheduler
├── config.py          Settings (pydantic-settings, đọc .env)
├── api/               routers + dependencies
│   └── routes/        health, ingredients, pantry, ...
├── schemas/           Pydantic DTO
├── db/                base, session (engine), models (8 bảng)
├── core/              tdee.py, matching.py, ledger.py  (thuật toán thuần, có test)
├── scraping/          base.py, normalizer.py, spiders/  (khung cào trang Việt)
└── workers/           scheduler.py  (APScheduler job cào định kỳ)
alembic/               env.py + versions/0001_initial.py
scripts/               seed_ingredients.py, init-extensions.sql
tests/                 test_tdee, test_matching, test_normalizer, test_health
```
