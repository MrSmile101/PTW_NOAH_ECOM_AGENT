# NUEE – AI Agent nghiên cứu khách hàng cho cửa hàng ecom (n8n)

Dự án xây dựng AI Agent nghiên cứu khách hàng cho cửa hàng trực tuyến **NUEE** ([wearnuee.store](https://wearnuee.store)), bán kính râm đeo ngoài kính cận (fit-over sunglasses) cho thị trường Mỹ. Gồm 2 workflow n8n và bộ 10 skill nghiên cứu khách hàng tiếng Việt, xây theo quy trình Foundational Docs (Research Doc, Avatar Sheet, Offer Brief, Necessary Beliefs).

## Gồm những gì

| Thư mục / file | Nội dung |
|---|---|
| `workflows/Agent Research San pham (Reddit - Google Docs).json` | Workflow nghiên cứu: gửi link sản phẩm qua chat → Gemini đọc sản phẩm và review → khảo sát Reddit (Apify) → chia angle marketing → phân tích khách hàng 8 mục cho từng bài → tạo 1 Google Doc cho mỗi angle |
| `workflows/Chatbot website NUEE (Shopify).json` | Chatbot nhúng trên website: AI Agent Gemini tìm sản phẩm Shopify, tra đơn (mã đơn + email), trả lời chính sách |
| `skills/` | 10 skill nghiên cứu khách hàng, mỗi skill một file `SKILL.md` |
| `n8n-code-tool/` | Công cụ `tra_cuu_skill` chứa toàn bộ 10 skill, script Python tạo ra nó, và `DANH-SACH.md` |
| `prompts/system-message.md` | System Message cho AI Agent dùng các skill |

## 10 skill

| Skill | Dùng để | Bước trong quy trình |
|---|---|---|
| `nuee-context` | Bối cảnh cửa hàng, sản phẩm, ưu đãi, điểm còn thiếu | Luôn đọc trước |
| `sales-page-audit` | Đánh giá trang bán hàng hiện tại theo góc nhìn direct response | Research Doc, bước 1 |
| `voice-of-customer-mining` | Tìm và trích lời khách từ Reddit, diễn đàn, review Amazon 5 sao và 1 sao | Phương pháp nghiên cứu |
| `customer-avatar-research` | 7 câu hỏi nhân khẩu học và tâm lý | Research Doc |
| `existing-solutions` | Giải pháp khách đang dùng: thích, ghét, chuyện kinh hoàng | Research Doc |
| `curiosity-corruption` | Góc câu chuyện tò mò và tha hoá | Research Doc |
| `deep-research-prompt` | Viết prompt cho công cụ nghiên cứu sâu, kết quả tối thiểu 6 trang | Research Doc, bước 3 |
| `avatar-sheet` | Điền bảng chân dung khách 17 mục | Avatar Doc |
| `offer-brief` | Điền bản tóm tắt ưu đãi 14 mục | Offer Brief |
| `necessary-beliefs` | Tối đa 6 niềm tin bắt buộc dạng "I believe that..." | Necessary Beliefs Doc |

## Cách hoạt động

1. **Nghiên cứu tự động:** trong n8n, mở workflow Agent Research, chat gửi link sản phẩm (ví dụ `https://wearnuee.store/products/ladies-fit-overs 3 angle 2 bài`). Workflow trả về link các Google Doc, mỗi doc một angle với phân tích khách hàng 8 mục (Emotions, Stories, Solutions, Demographics, Buzzwords, Questions, Struggles, Insights).
2. **Tổng hợp bằng skill:** AI Agent có công cụ `tra_cuu_skill` đọc kết quả nghiên cứu, gọi skill phù hợp và lần lượt tạo Avatar Sheet, Offer Brief, Necessary Beliefs.
3. **Bán hàng:** chatbot trên website trả lời khách bằng dữ liệu sản phẩm và đơn hàng thật từ Shopify.

## Cách chạy lại trong n8n

1. Import từng file trong `workflows/` (Import from file). File không chứa thông tin đăng nhập.
2. Gắn credential:
   - Workflow Research: Google Gemini (PaLM) API; Apify API token cho 2 node Reddit (Custom Auth, header Authorization: Bearer token); Google Docs OAuth2. Thay `YOUR_GOOGLE_DRIVE_FOLDER_ID` trong node "Tạo doc angle" bằng ID thư mục Drive của bạn.
   - Chatbot: Google Gemini API; Shopify OAuth2 cho node `lookup_order`; sửa tên miền cửa hàng trong `allowedOrigins` và URL nếu dùng cửa hàng khác.
3. Thêm skill vào AI Agent: tạo Code Tool tên `tra_cuu_skill`, ngôn ngữ JavaScript, dán nội dung `n8n-code-tool/TRA_CUU_SKILL.js`; Description lấy trong `n8n-code-tool/DANH-SACH.md`; System Message lấy trong `prompts/system-message.md`.
4. Sửa skill: sửa `skills/<tên>/SKILL.md` rồi chạy `python n8n-code-tool/tao_tra_cuu_skill.py`, dán lại vào Code Tool.

## Nguồn phương pháp

Các skill được viết lại bằng tiếng Việt từ quy trình Foundational Docs SOP và bài giảng Research Part 1, Part 2 (nghiên cứu khách hàng cho direct response copywriting), điều chỉnh cho sản phẩm của NUEE. Mẫu Avatar Sheet và Offer Brief được dựng lại theo các câu hỏi nghiên cứu, không phải bản gốc của khoá học.
