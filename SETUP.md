# SETUP — Hướng dẫn onboard cho thành viên team

Hướng dẫn tải dự án về máy và chạy trên **Windows + VS Code** (giống môi trường dev hiện tại: PostgreSQL native, không Docker).

Máy Mac/Linux xem ghi chú ở cuối.

---

## 0. Cài phần mềm cần có (làm 1 lần)

| Phần mềm | Cách cài | Kiểm tra |
|---|---|---|
| **Git** | https://git-scm.com/download/win | `git --version` |
| **VS Code** | https://code.visualstudio.com | |
| **Node.js 20 LTS** | `winget install OpenJS.NodeJS.LTS` | `node -v` (≥ 20) |
| **Python 3.14** | `winget install Python.Python.3.14` | `py -3.14 --version` |
| **PostgreSQL 16** | `winget install PostgreSQL.PostgreSQL.16` | dịch vụ `postgresql-x64-16` đang chạy |

> Khi cài PostgreSQL, để **mật khẩu superuser `postgres` là `postgres`** và **port `5432`** (mặc định) cho khớp cấu hình dự án. Nếu bạn đặt khác, phải sửa `backend/.env` sau này.

Sau khi cài xong, **mở lại PowerShell / VS Code** để cập nhật PATH.

---

## 1. Clone dự án về (bằng VS Code)

1. Mở VS Code → `Ctrl+Shift+P` → gõ **Git: Clone** → Enter.
2. Dán URL: `https://github.com/MrSmile101/nutrimatch.git`
3. Chọn thư mục lưu (ví dụ `D:\code\`) → **Open** khi VS Code hỏi.
4. Lần đầu VS Code sẽ mở trình duyệt để **đăng nhập GitHub** — hoàn tất là xong.
5. VS Code hiện thông báo "This workspace has extension recommendations" → **Install All** (cài bộ extension Python/Ruff/ESLint/Prettier/Tailwind).

<details>
<summary>Hoặc clone bằng terminal</summary>

```powershell
cd D:\code
git clone https://github.com/MrSmile101/nutrimatch.git
cd nutrimatch
code .
```
</details>

---

## 2. Dựng Database (làm 1 lần)

Mở terminal trong VS Code (`Ctrl+~`), tại thư mục gốc dự án:

```powershell
$env:PGPASSWORD = "postgres"
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -f backend\scripts\bootstrap_db.sql
```

Lệnh này tạo role `nutrimatch`, database `nutrimatch`, và extension `pg_trgm` + `unaccent`. Chạy lại nhiều lần không sao (idempotent).

---

## 3. Backend (FastAPI)

```powershell
cd backend
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
alembic upgrade head                 # tạo bảng
python -m scripts.seed_ingredients   # ~101 nguyên liệu Việt
python -m scripts.seed_recipes       # 16 công thức Việt (chạy SAU seed_ingredients)
uvicorn app.main:app --reload        # -> http://localhost:8000/docs
```

> Nếu PowerShell chặn `Activate.ps1` ("running scripts is disabled"), chạy 1 lần:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Để backend chạy ở terminal này. Mở terminal thứ 2 cho frontend.

---

## 4. Frontend (React + Vite)

```powershell
cd frontend
npm install
npm run dev                          # -> http://localhost:5173
```

Mở http://localhost:5173 — Vite tự proxy `/api` sang backend `localhost:8000`, không cần chỉnh gì.

---

## 5. VS Code: chọn đúng Python interpreter

`Ctrl+Shift+P` → **Python: Select Interpreter** → chọn cái nằm trong `backend\.venv\Scripts\python.exe`.
Nhờ vậy Pylance, chạy test, và format mới hoạt động đúng.

---

## 6. Kiểm tra trước khi mở Pull Request

Bắt buộc chạy sạch (xem `claude.md` §6):

```powershell
# backend  (trong backend\, đã activate .venv)
pytest
ruff check .
black --check .

# frontend  (trong frontend\)
npm run lint
npm run build
npm test
```

---

## 7. Quy trình đóng góp tính năng

```powershell
git checkout main
git pull
git checkout -b feat/<ten-tinh-nang>      # vd: feat/f4-tdee-ui

# ... code theo claude.md (đọc §3 design + §6 workflow trước) ...
# ... chạy phần kiểm tra ở mục 6 ...

git add -p
git commit -m "F4: form onboarding TDEE -> lưu user_profiles

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>"
git push -u origin feat/f4-tdee-ui
```

Rồi lên GitHub mở **Pull Request** vào `main`, mô tả kết thúc bằng:
`🤖 Generated with [Claude Code](https://claude.com/claude-code)`

**Quy tắc:**
- Một PR = một mục đích. Không gộp nhiều tính năng.
- Đổi schema DB → tạo migration Alembic **mới** (`alembic revision --autogenerate -m "..."`), không sửa `0001`/`0002`. Báo trong nhóm trước khi làm để tránh trùng.
- Không sửa `frontend/src/styles/tokens.css` nếu không phải việc của bạn — chỉ dùng token có sẵn.
- Không commit file `.env`, `node_modules/`, `.venv/` (đã có trong `.gitignore`).

---

## Chạy lại hằng ngày (sau khi đã setup)

```powershell
# terminal 1
cd backend; .venv\Scripts\Activate.ps1; uvicorn app.main:app --reload

# terminal 2
cd frontend; npm run dev
```

Khi kéo code mới về mà có thay đổi:
- `pip install -r requirements-dev.txt` nếu `requirements*.txt` đổi
- `alembic upgrade head` nếu có migration mới
- `npm install` nếu `package.json` đổi

---

## Sự cố thường gặp

| Triệu chứng | Cách xử lý |
|---|---|
| `psql: could not connect` | Dịch vụ `postgresql-x64-16` chưa chạy → mở `services.msc` bật lên. |
| `alembic ... password authentication failed` | Mật khẩu Postgres không phải `postgres`, hoặc chưa chạy mục 2. Sửa `backend/.env`. |
| `Activate.ps1 cannot be loaded` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| Frontend gọi API lỗi CORS / 404 `/api` | Backend chưa chạy, hoặc chạy sai port 8000. |
| `py` không nhận | Cài Python xong chưa mở lại terminal, hoặc dùng `python` thay `py -3.14`. |

---

## Ghi chú Mac / Linux

Thay tương ứng:
- venv: `python3.14 -m venv .venv && source .venv/bin/activate`
- Postgres: cài qua `brew`/`apt`, chạy `psql -U postgres -f backend/scripts/bootstrap_db.sql`
- hoặc dùng Docker: `docker compose up -d` ở thư mục gốc (thay cho mục 2).
