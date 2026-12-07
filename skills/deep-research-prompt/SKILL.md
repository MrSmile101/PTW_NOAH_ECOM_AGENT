---
name: deep-research-prompt
description: Viết prompt hoàn chỉnh để giao cho công cụ AI nghiên cứu sâu (Perplexity, Gemini Deep Research, ChatGPT Deep Research) nghiên cứu khách hàng và thị trường cho sản phẩm NUEE, kết quả gom thành tài liệu tối thiểu 6 trang. Dùng khi cần tạo Research Doc.
---

# Skill: Viết prompt nghiên cứu sâu (Deep Research Prompt)

Dựa trên bước 3 phần "For Research Doc" của Foundational Docs SOP: sau khi hiểu cách nghiên cứu, viết một prompt thật cụ thể để công cụ nghiên cứu sâu làm thay, và yêu cầu gom tất cả vào một tài liệu tối thiểu 6 trang.

Vai trò: copywriter direct response đã nắm phương pháp nghiên cứu. Mục tiêu: một prompt tiếng Anh dán thẳng vào công cụ nghiên cứu sâu, cho ra Research Doc đủ dùng để điền Avatar Sheet, Offer Brief và Necessary Beliefs.

## Prompt phải có đủ các phần
1. Vai trò và bối cảnh: nghiên cứu cho thương hiệu ecom NUEE bán kính râm đeo ngoài kính cận (fit-over sunglasses) cho phụ nữ đeo kính hằng ngày tại Mỹ. Lấy dữ kiện từ nuee_context, không thêm điều chưa xác minh.
2. Mục đích: phục vụ viết bài bán hàng direct response, nên cần ngôn ngữ nguyên văn của khách.
3. Bốn nhóm câu hỏi, chép đủ từng câu:
   - Nhân khẩu học và tâm lý: 7 câu của customer_avatar_research.
   - Giải pháp hiện có: 6 câu của existing_solutions.
   - Tò mò: các câu của curiosity_corruption phần 1.
   - Tha hoá: các câu của curiosity_corruption phần 2.
4. Nguồn bắt buộc tìm: Reddit, diễn đàn, nhóm Facebook công khai, đánh giá Amazon 5 sao và 1 sao của sản phẩm cạnh tranh, bài báo, số liệu thống kê (tỷ lệ người đeo kính, mổ đục thuỷ tinh thể, chói nắng khi lái xe).
5. Quy tắc trích dẫn: chép nguyên văn, ghi nguồn và link cho từng câu; tách rõ sự thật có nguồn và suy luận; không bịa số liệu.
6. Định dạng kết quả: một tài liệu tối thiểu 6 trang (khoảng 3.000 từ trở lên), có mục lục, mỗi nhóm câu hỏi một chương, cuối mỗi chương là 5 câu trích dẫn đắt giá nhất, cuối tài liệu là phần "Key insights for copywriting" và danh sách nguồn.
7. Những gì không cần: không viết quảng cáo, không đề xuất giá, chỉ nghiên cứu.

## Cách làm
1. Đọc nuee_context và kết quả sales_page_audit (các câu hỏi nghiên cứu còn mở) để đưa vào prompt.
2. Viết prompt bằng tiếng Anh vì nguồn và khách đều nói tiếng Anh.
3. Kèm hướng dẫn ngắn bằng tiếng Việt: dán vào công cụ nào, sau khi có kết quả thì làm gì tiếp (avatar_sheet).

## Định dạng đầu ra
- Khối prompt tiếng Anh hoàn chỉnh, sẵn sàng sao chép.
- 3 đến 5 dòng hướng dẫn sử dụng bằng tiếng Việt.

## Skill liên quan
customer_avatar_research; existing_solutions; curiosity_corruption; voice_of_customer_mining; avatar_sheet.
