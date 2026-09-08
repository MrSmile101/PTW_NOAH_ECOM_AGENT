# claude.md — NutriMatch (tên tạm)

> Nền tảng Web quản lý nguyên liệu nấu ăn + quản lý cân nặng (TDEE).
> File này là "hiến pháp" của dự án. Mọi session của Claude Code PHẢI đọc file này trước khi code và PHẢI cập nhật mục **13. Nhật ký tiến độ** trước khi kết thúc session.

---

## 1. Tổng quan dự án

### Mục tiêu
Một nền tảng kết hợp 2 luồng giá trị:
1. **Tìm công thức từ nguyên liệu có sẵn** — người dùng tick nhanh những nguyên liệu đang có trong bếp, hệ thống gợi ý các món nấu được (ưu tiên món dùng hết nguyên liệu, ít phải mua thêm).
2. **Thuật toán quản lý cân nặng (TDEE)** — tính BMR/TDEE, đặt mục tiêu (giảm/giữ/tăng cân), tự động tính thâm hụt/thặng dư calo mỗi ngày dựa trên món ăn đã log.

Hai luồng nối với nhau: mỗi công thức có macro/calo → khi người dùng "nấu" hoặc "ăn" một món, calo được trừ/cộng vào ngân sách calo trong ngày.

### Tính năng chính (MVP)
| # | Tính năng | Mô tả |
|---|-----------|-------|
| F1 | **Kho nguyên liệu dạng tick** | Lưới card/checkbox nguyên liệu, tick chọn mượt (optimistic UI, không reload), nhóm theo danh mục (rau, thịt, gia vị, đồ khô…), có search + filter. |
| F2 | **Gợi ý công thức** | Từ tập nguyên liệu đã tick → xếp hạng công thức theo % nguyên liệu khớp, số nguyên liệu còn thiếu, thời gian nấu. |
| F3 | **Web scraping công thức** | Script Python cào công thức từ các nguồn công khai → chuẩn hoá về schema chung (nguyên liệu, định lượng, bước làm, macro). Chạy theo lịch (cron/worker). |
| F4 | **Hồ sơ TDEE** | Nhập tuổi/giới tính/chiều cao/cân nặng/mức vận động → BMR (Mifflin-St Jeor) → TDEE → mục tiêu calo/ngày. |
| F5 | **Nhật ký calo** | Log món ăn (từ công thức hoặc nhập tay) → tự động tính tổng calo/macro trong ngày, so với mục tiêu → hiển thị thâm hụt (deficit) / thặng dư (surplus). |
| F6 | **Theo dõi cân nặng** | Log cân nặng theo ngày, biểu đồ xu hướng, đối chiếu với dự đoán từ thâm hụt calo tích luỹ (~7700 kcal ≈ 1 kg). |

### Ngoài phạm vi MVP
Mạng xã hội, chia sẻ công thức của user, app mobile native, thanh toán.

---

## 2. Tech Stack

### Frontend
- **ReactJS** (Vite, TypeScript). Function components + hooks.
- **Tailwind CSS** — toàn bộ style qua utility class + design tokens ở `tailwind.config`. Không viết CSS rời trừ khi bất khả kháng.
- **TanStack Query** cho data fetching/caching, **React Router** cho routing.
- State cục bộ: hooks + context. Không thêm Redux trừ khi thực sự cần.
- Biểu đồ: **Recharts** (hoặc visx) — theme hoá theo tokens ở mục 3.

### Backend
- **Python** (FastAPI). Lý do chọn Python: tối ưu cho **script Web Scraping** (BeautifulSoup / httpx / Playwright khi cần JS) và **thuật toán ghép món** (xử lý tập hợp, xếp hạng, có thể dùng NumPy/pandas).
- Layer:
  - `api/` — FastAPI routers, Pydantic schemas.
  - `core/` — thuật toán: TDEE, recipe matching, calorie ledger.
  - `scraping/` — spiders theo từng nguồn + normalizer chung.
  - `workers/` — job chạy nền (APScheduler hoặc Celery + Redis) cho scraping định kỳ.
- ORM: **SQLAlchemy 2.x** + **Alembic** migrations.
- Test: **pytest**.

### Database
- **PostgreSQL** (>= 15).
- Full-text search / trigram (`pg_trgm`) cho tìm nguyên liệu & công thức.
- Bảng chính (phác thảo, chốt lại khi làm schema):
  - `ingredients` (id, name, category, aliases[], kcal_per_100g, macros…)
  - `recipes` (id, source_url, title, instructions, total_kcal, macros, prep_minutes, scraped_at)
  - `recipe_ingredients` (recipe_id, ingredient_id, quantity, unit)
  - `users`, `user_profiles` (tuổi, giới tính, cao, hoạt động, mục tiêu)
  - `weight_logs` (user_id, date, weight_kg)
  - `food_logs` (user_id, date, recipe_id|null, custom_name, kcal, macros)
  - `pantry_items` (user_id, ingredient_id, checked_at) — nguyên liệu đang có

### Công cụ chung
- Monorepo: `frontend/` + `backend/`.
- `docker-compose.yml` cho Postgres (+ Redis nếu dùng Celery).
- Lint/format: ESLint + Prettier (FE), Ruff + Black (BE).
- CI: chạy lint + test cả 2 phía.

---

## 3. Quy tắc Thiết kế (trích xuất từ `screencapture-mobbin-mcp-2026-09-06-20_58_32.pdf`)

**Vibe tổng thể của file tham chiếu:** sleek, minimalist, high-contrast, nhiều khoảng thở. Nội dung dồn vào một cột giữa, max-width hẹp. Typography là nhân vật chính: heading rất to, đậm, tracking âm, leading chặt. Màu gần như đơn sắc (đen/trắng/xám), điểm nhấn màu chỉ xuất hiện rất tiết chế (badge tiền tệ màu hổ phách, cú pháp code màu cam, thanh trạng thái xanh lá trên vài card, chấm cam). Bo góc hào phóng: nút bo tròn hoàn toàn (pill), card ~14px, khối media lớn ~24px. Viền cực mảnh, độ tương phản thấp — ưu tiên phân tách bằng nền/độ nổi thay vì kẻ line.

Dự án của chúng ta lấy **dark mode làm mặc định** (các bề mặt tối trong file mẫu: dropdown chọn phiên bản, footer, khối video hero, overlay card → dùng làm nền chủ đạo).

### 3.1 Màu — Dark mode (mặc định)

Định nghĩa dưới dạng CSS variables trong `:root`, map vào `tailwind.config`.

```css
/* Nền & bề mặt */
--bg-base:        #0A0A0B;   /* nền trang */
--bg-surface:     #141416;   /* card, panel */
--bg-surface-2:   #1C1C1F;   /* hover, elevated, dropdown */
--bg-inset:       #0E0E10;   /* input, ô lõm */

/* Viền (mảnh, tương phản thấp — như file mẫu) */
--border-subtle:  rgba(255,255,255,0.08);
--border-strong:  rgba(255,255,255,0.14);

/* Chữ */
--text-primary:   #F5F5F5;
--text-secondary: #A1A1A6;   /* copy phụ, mô tả */
--text-tertiary:  #6B6B70;   /* placeholder, meta */

/* Nhấn (accent) — hổ phách/cam, gợi liên tưởng đồ ăn, dùng tiết chế */
--accent:         #FF7A1A;
--accent-hover:   #FF9040;
--accent-fg:      #0A0A0B;   /* chữ trên nền accent */

/* Ngữ nghĩa calo/cân nặng */
--success:        #34D399;   /* thâm hụt calo / đúng lộ trình */
--danger:         #F87171;   /* thặng dư calo / vượt mục tiêu */
--info:           #60A5FA;

/* Điểm nhấn phụ trên card (như thanh xanh lá trong file mẫu) */
--tick-on:        #34D399;   /* nguyên liệu đã tick */
```

**Nguyên tắc dùng màu:**
- 90% giao diện là `--bg-*` + `--text-*`. Accent chỉ cho: nút hành động chính, trạng thái tick active, 1 số liệu nổi bật mỗi màn.
- Không dùng gradient loè loẹt. Bóng đổ rất nhẹ hoặc không có — phân tách bằng `--bg-surface` vs `--bg-base`.
- Màu semantic (`success`/`danger`) chỉ cho dữ liệu calo/cân nặng, không trang trí.
- Bắt buộc kèm định nghĩa cho **light mode** sau (cùng bộ biến, đảo vai trò), nhưng dark là mặc định và làm trước.

### 3.2 Typography

- **Font UI:** `Inter` (variable) → fallback `-apple-system, "Segoe UI", Roboto, sans-serif`. Có thể thêm một grotesque display cho heading lớn nếu cần, nhưng mặc định Inter.
- **Số liệu (calo, cân nặng, macro):** dùng `font-variant-numeric: tabular-nums`.
- Thang cỡ chữ + weight (khớp cảm giác file mẫu: heading to, đậm, tracking âm):

| Vai trò | Size (desktop) | Weight | Tracking | Line-height |
|---|---|---|---|---|
| Display (hero, tiêu đề trang lớn) | 44–56px | 700 | -0.03em | 1.05 |
| H1 | 32px | 700 | -0.02em | 1.1 |
| H2 | 24px | 650 | -0.02em | 1.2 |
| H3 | 18px | 600 | -0.01em | 1.3 |
| Body | 15–16px | 400 | 0 | 1.6 |
| Body-muted (mô tả) | 15px | 400 | 0 | 1.6 · màu `--text-secondary` |
| Label / caption | 13px | 500 | 0 | 1.4 |
| Overline (hiếm) | 12px | 600 | 0.06em, UPPERCASE | 1.4 |

- Mobile: giảm Display xuống ~32–36px, H1 ~26px.
- Đoạn văn tối đa ~68 ký tự/dòng (`max-w-[42ch]`–`60ch`).

### 3.3 Bo góc, viền, khoảng cách

- **Radius tokens:**
  - `--r-sm: 8px` — input, chip, checkbox card nhỏ
  - `--r-md: 14px` — card nguyên liệu, card công thức, panel
  - `--r-lg: 20px` — modal, section container lớn
  - `--r-pill: 9999px` — nút, tag, filter pill
- **Viền:** luôn 1px, dùng `--border-subtle` là chính; `--border-strong` chỉ khi cần nhấn (focus, item được chọn). Không kẻ nhiều đường ngang liên tiếp — thay bằng khoảng cách.
- **Focus ring:** `outline: 2px solid var(--accent); outline-offset: 2px;` — không bỏ focus visible.
- **Spacing scale (4px base):** 4, 8, 12, 16, 24, 32, 48, 64, 96. Section padding dọc rộng rãi (64–96px desktop).
- **Container:** nội dung chính `max-w-[1120px]` căn giữa; form/onboarding `max-w-[480px]`.
- **Chuyển động:** nhanh & tinh tế. `transition: 120–180ms ease-out` cho hover/tick; `200–260ms` cho panel/modal. Tôn trọng `prefers-reduced-motion`.

### 3.4 Giao diện Kho nguyên liệu (F1) — chuẩn thiết kế

Bám theo cách file mẫu xếp "khối thông tin" gọn gàng, tối ưu diện tích (xem lưới prompt-chip 3 cột và các card có tiêu đề + mô tả ngắn + thumbnail):

- **Layout:** lưới responsive `grid` — 2 cột (mobile) → 3–4 (tablet) → 5–6 (desktop). `gap-3`.
- **Card nguyên liệu:** compact, cao ~64–80px. Gồm: checkbox/tick (trái hoặc toàn card là hit target), tên nguyên liệu (1 dòng, truncate), meta nhỏ (kcal/100g hoặc "trong tủ lạnh") màu `--text-tertiary`. Radius `--r-md`. Nền `--bg-surface`.
- **Trạng thái tick:**
  - Chưa tick: nền `--bg-surface`, viền `--border-subtle`.
  - Đã tick: viền `--tick-on` (1px), dấu check `--tick-on`, nền hơi sáng `--bg-surface-2`. KHÔNG đổi cả card sang màu accent đậm — giữ tinh tế.
  - Toàn bộ card clickable, con trỏ `pointer`, hiệu ứng `active:scale-[0.98]`.
- **Optimistic UI:** tick phản hồi tức thì, gọi API nền, rollback nếu lỗi. Không spinner trên từng ô.
- **Nhóm danh mục:** heading nhóm nhỏ (Label style), sticky khi cuộn. Có thanh filter pill ở đầu (Tất cả · Rau · Thịt · Gia vị…) + ô search trigram.
- **Thanh tóm tắt:** cố định dưới hoặc trên: "Đã chọn 8 nguyên liệu → 12 món nấu được" + nút "Xem gợi ý".
- Trạng thái rỗng: minh hoạ nhẹ + CTA "Thêm nguyên liệu đầu tiên".

### 3.5 Component chung
- **Button:** pill, cao 40px (md) / 44px (lg). Primary = nền `--accent`, chữ `--accent-fg`. Secondary = nền `--bg-surface-2`, viền `--border-subtle`. Ghost = trong suốt. Có `→` icon cho hành động điều hướng (như "See plans →" trong file mẫu).
- **Số liệu lớn (dashboard TDEE):** style Display/H1, tabular-nums, kèm label overline. Delta thâm hụt/thặng dư dùng `--success`/`--danger` + dấu `−`/`+`.
- **Card công thức:** thumbnail bo `--r-md`, tiêu đề H3, hàng meta (thời gian · calo · % khớp nguyên liệu), chip "thiếu N nguyên liệu" nếu có.

---

## 4. Cấu trúc thư mục (đề xuất)

```
Great WEB/
├── claude.md                  ← file này
├── docker-compose.yml
├── frontend/
│   ├── src/
│   │   ├── app/               routing, providers
│   │   ├── components/        component tái sử dụng (Button, Card, TickCard…)
│   │   ├── features/
│   │   │   ├── pantry/        F1
│   │   │   ├── recipes/       F2
│   │   │   ├── tdee/          F4
│   │   │   └── tracker/       F5, F6
│   │   ├── lib/               api client, hooks, utils
│   │   └── styles/            tokens.css, tailwind entry
│   └── tailwind.config.ts
└── backend/
    ├── app/
    │   ├── api/               routers + schemas
    │   ├── core/              tdee.py, matching.py, ledger.py
    │   ├── scraping/          spiders/, normalizer.py
    │   ├── workers/           scheduler.py
    │   ├── db/                models.py, session.py
    │   └── main.py
    ├── alembic/
    └── tests/
```

---

## 5. Thuật toán cốt lõi (tóm tắt, chi tiết hoá khi implement)

### 5.1 TDEE
- BMR = **Mifflin-St Jeor**.
- TDEE = BMR × hệ số vận động (1.2 / 1.375 / 1.55 / 1.725 / 1.9).
- Mục tiêu calo/ngày:
  - Giảm cân: TDEE − (10–20%) hoặc theo tốc độ mong muốn (0.25–0.75 kg/tuần → ~275–825 kcal thâm hụt/ngày), sàn an toàn không dưới BMR.
  - Giữ: TDEE.
  - Tăng: TDEE + 10–15%.
- Ledger ngày: `remaining = target − Σ(food_logs.kcal của ngày)`. Trạng thái: deficit nếu `Σ < target`, surplus nếu `>`.
- Dự đoán cân nặng: `Δkg ≈ Σ(thâm hụt tích luỹ) / 7700`.

### 5.2 Recipe matching
Input: tập `pantry_ids`. Với mỗi recipe:
- `matched = |recipe_ingredients ∩ pantry|`, `missing = |recipe_ingredients \ pantry|`.
- Loại gia vị cơ bản (muối, tiêu, dầu…) khỏi `missing` (đánh cờ `is_staple`).
- Score = `w1·(matched/total) − w2·missing_non_staple − w3·prep_minutes_norm`.
- Trả về top N, kèm danh sách nguyên liệu thiếu.

### 5.3 Scraping
- Mỗi nguồn 1 spider, xuất ra dict chuẩn → `normalizer` map tên nguyên liệu về `ingredients` (fuzzy + alias table), parse định lượng → gram, ước lượng macro nếu nguồn không có.
- Idempotent theo `source_url`. Chạy định kỳ, log số recipe mới/đổi.
- Tôn trọng `robots.txt`, rate limit, chỉ nguồn cho phép. Ghi rõ nguồn nào được dùng trong `backend/app/scraping/SOURCES.md`.

---

## 6. Workflow & Quy tắc Code (BẮT BUỘC)

### 6.1 Vòng lặp Verify (mọi task đều theo)
1. **Viết code** theo tokens & quy tắc ở mục 3, bám cấu trúc mục 4.
2. **Tự chạy test/kiểm tra:**
   - Backend: `pytest` cho logic (TDEE, matching, normalizer). Thêm test cho mọi hàm ở `core/`.
   - Frontend: `npm run build` + `npm run lint` + `npm test` (Vitest) cho component/logic. Với thay đổi UI: tự rà theo checklist 6.3.
   - Chạy được app (`docker-compose up` + dev servers) và tự kiểm tra luồng vừa sửa.
3. **Tự đề xuất & sửa lỗi** phát hiện được TRƯỚC khi báo hoàn thành. Không báo "xong" khi test đỏ hoặc bước nào bị bỏ — nếu bỏ, nói rõ lý do.
4. **Báo cáo:** tóm tắt thay đổi, kết quả test (kèm output nếu fail), việc còn lại.

### 6.2 So sánh với file tham chiếu
- Sau **mỗi thay đổi UI lớn** (màn hình mới, đổi layout, thêm component chính): tự đối chiếu lại với vibe của `screencapture-mobbin-mcp-2026-09-06-20_58_32.pdf`:
  - Contrast & khoảng thở đủ chưa? Heading có đủ to/đậm/tracking âm?
  - Bo góc, viền mảnh, tiết chế màu accent — còn giữ đúng?
  - Có bị "nặng" / nhiều đường kẻ / nhiều màu hơn file mẫu không?
- Ghi 2–3 dòng nhận xét đối chiếu vào phần báo cáo của task đó.
- Nếu có Playwright/screenshot: chụp màn hình mới và mô tả so sánh.

### 6.3 Checklist UI trước khi báo xong
- [ ] Dark mode đúng tokens (không hardcode hex ngoài `tokens.css`).
- [ ] Responsive: mobile / tablet / desktop không vỡ layout, không cuộn ngang.
- [ ] Focus visible trên mọi phần tử tương tác; tick card thao tác được bằng bàn phím.
- [ ] `prefers-reduced-motion` được tôn trọng.
- [ ] Trạng thái loading / rỗng / lỗi đều có.
- [ ] Số liệu dùng `tabular-nums`; màu semantic đúng deficit/surplus.
- [ ] Contrast chữ đạt WCAG AA.

### 6.4 Quy tắc an toàn
- **KHÔNG BAO GIỜ xóa file khi chưa hỏi ý kiến người dùng.** Kể cả file có vẻ thừa/tạm. Muốn xóa → hỏi trước, nêu lý do.
- Không xóa/sửa migration đã commit — tạo migration mới.
- Không commit secret. Dùng `.env` + `.env.example`.
- Đổi schema DB → luôn kèm Alembic migration + cập nhật seed/test.
- Thay đổi lớn (đổi thư viện, đổi kiến trúc) → nêu đề xuất và chờ xác nhận, không tự ý làm.
- Giữ diff nhỏ, một task một mục đích.

### 6.5 Cuối mỗi session
**BẮT BUỘC** cập nhật mục **13. Nhật ký tiến độ** dưới đây trước khi kết thúc: ngày, việc đã làm, trạng thái test, việc tiếp theo, vấn đề còn treo.

---

## 7. Lệnh thường dùng (điền khi dựng xong scaffold)

```bash
# Hạ tầng
docker-compose up -d            # Postgres (+ Redis)

# Backend
cd backend && uvicorn app.main:app --reload
pytest
alembic upgrade head
alembic revision --autogenerate -m "..."

# Frontend
cd frontend && npm run dev
npm run build && npm run lint && npm test
```

---

## 8. Định nghĩa "Hoàn thành" (Definition of Done)
- Code chạy, lint sạch, test liên quan xanh.
- UI theo tokens + đã đối chiếu file tham chiếu (mục 6.2).
- Có test cho logic mới ở `core/`.
- Đã cập nhật Nhật ký tiến độ.
- Không có file bị xóa mà chưa hỏi.

---

## 9. Ghi chú mở (open questions)
- Chốt tên sản phẩm & domain.
- Danh sách nguồn công thức được phép cào (pháp lý + robots.txt).
- Auth: tự làm (email + password + JWT) hay dùng provider? → mặc định tự làm, xem lại sau MVP.
- Đơn vị: kg/cm, kcal. (Hỗ trợ lb/inch sau.)

---

## 10. Nguyên tắc giao tiếp trong repo
- Code & comment: tiếng Việt cho phần domain, tiếng Anh cho tên biến/hàm/kỹ thuật.
- Commit message kết thúc bằng:
  `Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>`
- Mô tả Pull Request kết thúc bằng:
  `🤖 Generated with [Claude Code](https://claude.com/claude-code)`

---

## 11. Bảng tokens nhanh (copy vào `frontend/src/styles/tokens.css`)
Xem đầy đủ ở mục 3.1 & 3.3. Tóm tắt: nền `#0A0A0B` / surface `#141416` / accent `#FF7A1A` / success `#34D399` / danger `#F87171`; radius 8/14/20/pill; Inter; heading to + tracking âm; viền 1px `rgba(255,255,255,.08)`.

---

## 12. Trạng thái dự án
**Giai đoạn hiện tại:** Luồng lõi F1 + F2 đã chạy end-to-end trên UI thật.
- `frontend/`: lint + build + test xanh (13 test). Trang chính `/` = **PantryPage**: tick nguyên liệu (ảnh CDN + fallback), gọi `/api/recipes/match` mỗi khi đổi, hiện card gợi ý (đủ đồ / thiếu N), bấm card → modal công thức (nguyên liệu + bước nấu + lưu ý). Deep-link `?have=slug1,slug2` và `?open=<recipeId>`.
- `backend/`: `pytest` 50/50, `ruff`/`black` sạch. API: `/api/ingredients`, `/api/recipes`, `/api/recipes/match` (POST), `/api/recipes/{id}`, `/api/tdee`, `/api/health`.
- **DB:** PostgreSQL 16 native. **101 nguyên liệu** Việt (69 có ảnh TheMealDB), **16 công thức** Việt có bước nấu + lưu ý. Migration tới `0002` (thêm `ingredients.image_url`, `recipes.tips`). Seed: `bootstrap_db.sql` → `seed_ingredients` → `seed_recipes`.

**Chưa làm:**
- **F1 chưa lưu server**: pantry đang ở `localStorage` (chưa dùng bảng `pantry_items` + chưa auth).
- **Ảnh công thức**: `recipes.image_url` để trống (card hiện tên món trên nền) — chờ scraping.
- F4 TDEE UI (thuật toán + API `/api/tdee` đã xong), F5/F6 nhật ký calo & cân nặng.
- Spiders vẫn là khung; `alembic revision --autogenerate` để đối chiếu migration viết tay.

**Ưu tiên kế tiếp:**
1. Auth tối thiểu (email+mật khẩu) → chuyển pantry sang bảng `pantry_items` (API GET/PUT), giữ localStorage làm fallback khách vãng lai.
2. F4: form onboarding TDEE → lưu `user_profiles`, hiển thị ngân sách calo/ngày.
3. F5: log món ăn từ công thức → `food_logs` + sổ calo ngày (`core/ledger.py`).
4. Ảnh công thức: bổ sung `image_url` khi có nguồn (scraping hoặc bộ ảnh tự chụp).

---

## 13. Nhật ký tiến độ

### 2026-09-07
- **Đã làm:** Đọc file tham chiếu `screencapture-mobbin-mcp-2026-09-06-20_58_32.pdf`, trích xuất quy tắc thiết kế (dark palette, typography, radius, viền, chuẩn card kho nguyên liệu). Tạo `claude.md` ở thư mục gốc với: tổng quan dự án, tech stack (React/Tailwind · Python FastAPI · PostgreSQL), design system, thuật toán cốt lõi (TDEE, recipe matching, scraping), workflow Verify + quy tắc code bắt buộc.
- **Test:** Chưa có code — không áp dụng.
- **Tiếp theo:** Dựng scaffold monorepo + tokens.css + component nền (xem mục 12).
- **Vấn đề treo:** Chưa chốt tên sản phẩm, nguồn cào công thức, phương án auth.

### 2026-09-07 (session 2 — scaffold)
- **Đã làm:**
  - **Root:** `.gitignore`, `.editorconfig`, `README.md`, `docker-compose.yml` (Postgres 16 + `init-extensions.sql` bật `pg_trgm`/`unaccent`).
  - **frontend/** — Vite 6 + React 19 + TS + Tailwind 3 (config-file). Design tokens dark-mode ở `src/styles/tokens.css` map qua `tailwind.config.ts` đúng §3. Component nền `Button` / `Card` / `TickCard` + `src/pages/DemoPage.tsx` (text tiếng Việt hoàn toàn: kho nguyên liệu Việt dạng tick, khối số liệu TDEE, card công thức). React Router + TanStack Query provider. ESLint 9 flat + Prettier.
  - **backend/** — FastAPI + SQLAlchemy 2 + Alembic. `app/db/models.py`: 8 bảng (§2) với danh mục nguyên liệu ngách Việt, `is_staple`, alias mảng. `app/core/`: `tdee.py` (Mifflin-St Jeor + mục tiêu + dự đoán cân), `matching.py` (xếp hạng ghép món), `ledger.py` (sổ calo ngày) — thuần logic, có test. API: `/api/health`, `/api/ingredients`, `/api/tdee`. `app/scraping/`: `base.py` (khung spider + rate limit), `normalizer.py` (parse dòng nguyên liệu tiếng Việt: số lượng/đơn vị "muỗng canh, củ, nhánh…"/tên, bỏ dấu, khớp alias), `spiders/cooky.py` + `spiders/monngonmoingay.py` (khung, selector giả định cho trang công thức Việt + đọc JSON-LD Recipe), `SOURCES.md` (bảng duyệt nguồn). `app/workers/scheduler.py` (APScheduler, tắt mặc định). Alembic `0001_initial` viết tay khớp models + tạo GIN trigram index. `scripts/vn_ingredients.py` — **53 nguyên liệu Việt** (nước mắm, mắm tôm, sả, riềng, hành tím, thịt ba chỉ, rau muống, cá lóc…) + `seed_ingredients.py` (upsert theo slug). Tests: `test_tdee`, `test_matching`, `test_ledger`, `test_normalizer`, `test_seed_data`, `test_health`.
- **Test:**
  - frontend: `npm run lint` ✓ · `npm run build` ✓ · `npm test` ✓ (8/8).
  - backend: **chưa chạy được** — máy dev không có Python (`python`/`py` đều thiếu) và không có Docker. Toàn bộ file đã viết, chờ cài môi trường rồi chạy `pytest` + `alembic upgrade head` + seed.
- **Tiếp theo:** xem §12. Việc gần nhất: cài Python 3.11+/Docker, verify backend, rồi làm F1 (`/pantry`).
- **Vấn đề treo:**
  - Máy dev thiếu Python + Docker → backend chưa verify.
  - Migration `0001_initial` viết tay — chạy `alembic revision --autogenerate` sau khi có DB để đối chiếu với `models.py`.
  - Macro trong `vn_ingredients.py` là số tra cứu gần đúng — cần nguồn dinh dưỡng chuẩn hơn.
  - Selector trong `spiders/*.py` là GIẢ ĐỊNH — phải kiểm tra DOM thật + duyệt `robots.txt` trước khi bật.
  - Chưa chốt tên sản phẩm, phương án auth.

### 2026-09-08 (session 5 — F1 + F2: luồng tick → gợi ý → công thức)
- **Phản hồi user sau khi xem web:** nguyên liệu/món quá ít, tick không đề xuất gì, cần ảnh nguyên liệu, cần luồng chọn nguyên liệu → gợi ý món (kèm nguyên liệu thiếu) → xem công thức + cách nấu + lưu ý. Chọn **ảnh thật từ CDN ngoài**.
- **Backend:**
  - Model: `Ingredient.image_url`, `Recipe.tips`. Migration `0002`.
  - `scripts/vn_ingredients.py`: mở rộng **101 nguyên liệu** (9 danh mục) + `image_url` từ TheMealDB CDN (`_meal()` helper). Kiểm tra HEAD 55+ URL: sửa 6 tên sai (Bean Sprouts, Sweetcorn, Corn Flour, Sweet Potatoes…), 69 nguyên liệu có ảnh, còn lại (sả, riềng, cá lóc, mắm tôm…) fallback chữ cái đầu ở frontend.
  - `scripts/vn_recipes.py` + `seed_recipes.py`: **16 công thức Việt** (canh chua cá lóc, thịt kho hột vịt, rau muống xào tỏi, gà kho gừng, miến xào…) — mỗi món có `ingredients` (slug + định lượng + raw_text), `steps`, `tips`.
  - `core/matching.py`: đổi ngữ nghĩa — bỏ gia vị cơ bản khỏi phép tính; `total`/`matched`/`coverage` tính trên nguyên liệu "cốt lõi"; `coverage == 1.0` ⇒ "đủ đồ".
  - API `routes/recipes.py`: `GET /api/recipes`, `POST /api/recipes/match` (body `{ingredient_ids, limit, min_coverage}`), `GET /api/recipes/{id}` (chi tiết: steps/tips/ingredients).
  - Test: `test_recipes.py` (6 test, dùng fixture `seeded` trong `conftest.py` — tự skip nếu không có DB). Cập nhật `test_seed_data.py` (nguyên liệu ≥60, công thức, slug tham chiếu hợp lệ).
  - Bug do Verify loop bắt: `seed_ingredients` không cập nhật `image_url` cho hàng cũ; test coverage/matched sai kỳ vọng sau khi đổi ngữ nghĩa matching → đã sửa.
- **Frontend:**
  - `lib/api.ts`: types + `fetchIngredients` / `matchRecipes` / `fetchRecipe`. `lib/text.ts`: `stripAccents` (tìm không dấu).
  - `features/pantry/`: `usePantry` (Set id, localStorage, `addMany`), `categories.ts` (nhãn VN).
  - `features/recipes/`: `useRecipes` (TanStack Query, `placeholderData` giữ kết quả cũ khi refetch), `RecipeCard`, `RecipeDetailModal` (Esc để đóng, lock scroll, đánh dấu "có/cần mua/gia vị").
  - `components/`: `IngredientThumb` (ảnh + fallback chữ cái, `onError`), `TickCard` gắn ảnh.
  - `pages/PantryPage.tsx` thay `DemoPage` làm route `/` (DemoPage giữ ở `/demo`). Search + filter pill danh mục + lưới nhóm + thanh tóm tắt + khu "Gợi ý món". Deep-link `?have=` / `?open=`.
  - Test mới: `text.test.ts`, `IngredientThumb.test.tsx`.
- **Verify:** backend `pytest` 50/50 · `ruff`/`black` sạch · `alembic upgrade head` (0002) OK. frontend `lint` sạch · `build` OK · `test` 13/13. Chụp màn hình 3 màn (browse / gợi ý / modal công thức) — luồng chạy đúng.
- **Vấn đề treo:** xem §12 (pantry chưa lưu server/chưa auth; ảnh công thức trống; F4–F6 chưa có UI).

### 2026-09-08 (session 4 — dựng DB: Docker chặn → chuyển Postgres native)
- **Docker bị chặn:** Docker Desktop 29.7.2 cài rồi nhưng engine không lên — Win10 Pro 19045 tắt cả `WSL`, `VirtualMachinePlatform`, `Hyper-V-All`; chưa có WSL distro. Bật WSL2 cần Admin + reboot.
- **Quyết định (user chọn):** bỏ Docker, cài **PostgreSQL 16 native**.
  - `winget install PostgreSQL.PostgreSQL.16` → service `postgresql-x64-16` chạy, superuser `postgres/postgres`, port 5432.
  - Tạo `backend/scripts/bootstrap_db.sql` (idempotent, dùng `\gexec`): role `nutrimatch`, DB `nutrimatch` owner nutrimatch, extension `pg_trgm`+`unaccent`, grant schema public. `.env` = copy `.env.example` (URL mặc định trỏ đúng).
  - `docker-compose.yml` giữ nguyên cho sau này (khi máy bật được WSL2).
- **Đã chạy:**
  - `alembic upgrade head` → 8 bảng + 14 index. Test đảo chiều: `downgrade base` → `upgrade head` sạch.
  - `python -m scripts.seed_ingredients` → +54 nguyên liệu (9 danh mục, 10 staple). Chạy lại → 0 mới (idempotent theo slug).
  - Smoke API bằng uvicorn thật: `/api/health` ✓ · `/api/ingredients?q=cá` → Cá basa/lóc/nục (ilike khớp có dấu) ✓ · `?category=hai_san` = 5 ✓ · `POST /api/tdee` → bmr 1780, tdee 2759, target 2209, delta −550 ✓.
  - `pytest` vẫn 39/39.
- **Cập nhật:** `backend/README.md` thêm mục Database (Cách A Docker / Cách B native + bootstrap_db.sql).
- **Vấn đề treo:**
  - Migration `0001` vẫn viết tay → chạy `alembic revision --autogenerate -m "sync"` để đối chiếu (giờ đã có DB).
  - Chưa có endpoint/luồng cho pantry, tdee-profile, recipes — mới có `ingredients` + `tdee` (stateless).
  - Chưa chốt tên sản phẩm, phương án auth. Macro nguyên liệu gần đúng. Selector spider giả định.

### 2026-09-08 (session 3 — verify backend trên Python 3.14)
- **Đã làm:**
  - Người dùng cài Python 3.14.7. Dựng `backend/.venv` (`py -3.14`), cài `requirements-dev.txt`.
  - Nới pin `requirements*.txt` về ràng buộc `>=` tối thiểu (pin cũ không có wheel cho 3.14); sinh `requirements.lock.txt` bằng `pip freeze` (52 gói: fastapi 0.141, pydantic 2.13, sqlalchemy 2.0.52, psycopg 3.3.5, lxml 6.1, selectolax 0.4.11…). Bỏ `numpy` khỏi phụ thuộc (chưa dùng).
  - **Sửa bug do Verify loop bắt được:**
    - `scraping/normalizer.py`: `_extract_unit` viết lại theo token, so khớp KHÔNG DẤU (bảng `UNIT_LOOKUP`) — trước đó pattern có dấu không khớp text đã bỏ dấu nên đơn vị "củ/quả/muỗng canh" luôn ra `None`.
    - `scripts/vn_ingredients.py`: gộp còn **54 nguyên liệu** (trước 71, vượt mốc "khoảng 30–50"); bọc `# fmt: off` cho bảng dữ liệu.
    - `alembic.ini`: bỏ ký tự tiếng Việt — Alembic đọc file bằng locale encoding (cp1258) nên lỗi `UnicodeDecodeError`.
  - Cấu hình lint: `pyproject.toml` thêm `flake8-bugbear.extend-immutable-calls` cho `fastapi.Depends/Query/...` (B008 là false-positive với FastAPI), per-file-ignore E501 cho file seed, `filterwarnings` bỏ cảnh báo httpx của Starlette TestClient. Chạy `ruff check --fix` + `black` toàn bộ.
- **Test:**
  - backend: `pytest` **39/39 ✓** · `ruff check .` ✓ · `black --check .` ✓ · `alembic upgrade head --sql` render đủ 8 bảng + 14 index ✓.
  - frontend: không đổi (vẫn xanh từ session 2).
- **Tiếp theo:** xem §12 — cài Docker (hoặc Postgres local) rồi `alembic upgrade head` + seed + làm F1.
- **Vấn đề treo:**
  - Chưa có Docker → chưa chạy Postgres thật (migration online / seed / test API-có-DB chưa verify).
  - Migration `0001_initial` viết tay — chạy `alembic revision --autogenerate` sau khi có DB để đối chiếu.
  - `requirements*.txt` giờ là range mở — khi lên staging/prod nên pin theo `requirements.lock.txt`.
  - Macro nguyên liệu vẫn là số gần đúng; selector spider vẫn là giả định.
  - Chưa chốt tên sản phẩm, phương án auth.

### 2026-09-08 (session 6 — đưa dự án lên GitHub)
- **Bối cảnh:** user muốn team cùng đóng góp tính năng. Trước session này dự án chưa có version control.
- **Đã làm:**
  - Tư vấn quy trình cộng tác: GitHub private repo, không Docker (team setup Postgres/Python native trên Windows), branch `feat/*` + PR review + CI, chia việc theo `features/` (F4/F5/F6/Auth song song), 3 điểm nóng cần điều phối: migration Alembic (lịch sử tuyến tính), `tokens.css`/design system (1 owner), hợp đồng API chốt trước.
  - Cài Git 2.55 (`C:\Program Files\Git`), thêm vào USER PATH. `git config --global`: `user.name=manhpt`, `user.email=phantrongmanh24405@gmail.com`, `init.defaultBranch=main`.
  - Thêm `.gitattributes` (chuẩn hoá LF, `.ps1`/`.bat` giữ CRLF, đánh dấu binary). Thêm `.claude/settings.local.json` vào `.gitignore`.
  - `git init` + commit đầu (`651bede`, 107 file — không lọt `node_modules`/`.venv`/`.env`). Remote `origin` = `https://github.com/MrSmile101/nutrimatch.git`. `git push -u origin main` OK (auth qua Git Credential Manager, cửa sổ trình duyệt).
  - User đã mời thành viên team trên GitHub.
  - **`SETUP.md`** (thư mục gốc) — hướng dẫn onboard Windows + VS Code: cài Git/Node/Python 3.14/PostgreSQL 16, clone bằng "Git: Clone" trong VS Code, `bootstrap_db.sql`, dựng backend `.venv` + seed, frontend `npm`, chọn interpreter, checklist trước PR, quy trình `feat/*` branch, bảng sự cố thường gặp, ghi chú Mac/Linux. `.vscode/extensions.json` (Python/Ruff/ESLint/Prettier/Tailwind/GitLens) — `.gitignore` mở cho `extensions.json` + `launch.json`. `README.md` trỏ thành viên mới sang `SETUP.md`.
- **Test:** không đụng code app — không chạy. Verify: `git ls-remote` thấy `main`, `git status` sạch, staged list không có file nhạy cảm. Commit `eade800`.
- **Tiếp theo (chưa làm, đề xuất cho session sau):**
  - `scripts/setup.ps1` — gói mục 2–4 của `SETUP.md` thành 1 lệnh (tuỳ chọn). Nhờ 1 thành viên test `SETUP.md` trên máy sạch.
  - `.github/workflows/ci.yml` (backend: ruff+black+pytest với service Postgres; frontend: lint+build+test).
  - `CONTRIBUTING.md` (gom `claude.md` §6, §10), PR/Issue template.
  - Bảo vệ nhánh `main` trên GitHub (require PR + 1 approval + status checks).
  - Tạo Issues cho F4/F5/F6/Auth, assign thành viên.
- **Vấn đề treo:** chưa có `gh` CLI (tạo repo/PR phải làm thủ công trên web). `.claude/settings.json` chứa hook âm thanh path cứng `C:\Users\phant\...` — thành viên khác không có file `.wav`, hook nuốt lỗi nên không sao. Các mục treo cũ ở §12 giữ nguyên.
