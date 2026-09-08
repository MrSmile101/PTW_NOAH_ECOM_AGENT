# NutriMatch (tên tạm)

Nền tảng Web quản lý nguyên liệu nấu ăn (ngách ẩm thực Việt Nam) + quản lý cân nặng (TDEE).

Xem định hướng đầy đủ ở [`claude.md`](./claude.md).

> **Thành viên team mới:** làm theo [`SETUP.md`](./SETUP.md) để clone + chạy dự án trên máy.

## Cấu trúc

```
Great WEB/
├── claude.md              # "Hiến pháp" dự án: mục tiêu, tech stack, design system, workflow
├── docker-compose.yml     # Postgres 16 (+ Redis khi cần)
├── frontend/              # ReactJS + Vite + TypeScript + Tailwind CSS
└── backend/               # Python + FastAPI + SQLAlchemy + Alembic
```

## Chạy nhanh

### 1. Database
```bash
docker compose up -d          # cần Docker Desktop
```

### 2. Backend (cần Python 3.11–3.14)
```powershell
cd backend
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
alembic upgrade head                  # cần Postgres đang chạy
python -m scripts.seed_ingredients
uvicorn app.main:app --reload         # http://localhost:8000/docs
```

### 3. Frontend
```bash
cd frontend
npm install
npm run dev                    # http://localhost:5173
```

## Kiểm thử
```bash
# backend
cd backend && pytest

# frontend
cd frontend && npm run lint && npm run build && npm test
```
