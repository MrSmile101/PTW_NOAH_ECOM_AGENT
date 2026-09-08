# features/

Mỗi thư mục con là một lát cắt tính năng (component + hooks + query riêng), map với claude.md §1:

- `pantry/` — F1 Kho nguyên liệu (UI tick)
- `recipes/` — F2 Gợi ý công thức
- `tdee/` — F4 Hồ sơ TDEE
- `tracker/` — F5 Nhật ký calo, F6 Theo dõi cân nặng

Component dùng chung nằm ở `src/components/`. Tạm thời chỉ có trang `src/pages/DemoPage.tsx` để chốt design system.
