# Nguồn dữ liệu công thức

> Chỉ cào trang được liệt kê ở đây với trạng thái **Đã duyệt**.
> Trước khi bật một nguồn: kiểm tra `robots.txt`, điều khoản sử dụng, và ưu tiên API/sitemap chính thức nếu có.

| Trang | Ngôn ngữ | robots.txt cho phép? | Có JSON-LD Recipe? | Trạng thái | Ghi chú |
|-------|----------|----------------------|--------------------|------------|---------|
| cooky.vn | Tiếng Việt | ❓ chưa kiểm tra | ❓ | ⏸ Chưa duyệt | Spider khung: `spiders/cooky.py` |
| monngonmoingay.com | Tiếng Việt | ❓ chưa kiểm tra | ❓ | ⏸ Chưa duyệt | Spider khung: `spiders/monngonmoingay.py` |
| cet.edu.vn/cong-thuc-nau-an | Tiếng Việt | ❓ | ❓ | ⏸ Chưa duyệt | Ứng viên |
| digung / các blog ẩm thực | Tiếng Việt | ❓ | ❓ | ⏸ Chưa duyệt | Ứng viên |

## Quy tắc cào (claude.md §5.3)
- `User-Agent` định danh rõ ràng + email liên hệ (xem `base.py: DEFAULT_HEADERS`).
- Rate limit: tối thiểu `REQUEST_DELAY_SECONDS = 1.5s` giữa các request.
- Idempotent theo `recipes.source_url` (UNIQUE) — chạy lại chỉ cập nhật, không nhân bản.
- Ưu tiên đọc JSON-LD `schema.org/Recipe`; CSS selector chỉ là phương án dự phòng.
- Ước lượng macro nếu nguồn không cung cấp (dựa `ingredients.kcal_per_100g` + định lượng đã chuẩn hoá).
- Log số công thức mới / cập nhật / bỏ qua sau mỗi lần chạy.
