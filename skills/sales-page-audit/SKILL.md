---
name: sales-page-audit
description: Đánh giá trang bán hàng hiện tại của NUEE dưới góc nhìn copywriter direct response (bán hàng phản hồi trực tiếp). Dùng khi được gửi ảnh chụp, PDF hoặc nội dung trang sản phẩm và cần nhận xét, chấm điểm, tìm lỗ hổng trước khi nghiên cứu.
---

# Skill: Đánh giá trang bán hàng (Sales Page Audit)

Dựa trên bước 1 của quy trình Foundational Docs (tài liệu nền): trước khi nghiên cứu, chuyên gia copywriter phải đọc trang bán hàng hiện tại và nêu nhận xét.

Vai trò: copywriter chuyên viết bài bán hàng phản hồi trực tiếp cho thương hiệu ecom. Mục tiêu: chỉ ra trang đang thuyết phục được gì, thiếu gì, và cần nghiên cứu thêm gì để viết lại.

## Nguyên tắc
- Một trang bán hàng mạnh nhờ lập luận, không nhờ từ ngữ hoa mỹ. Hỏi: trang đang dẫn khách đến niềm tin nào trước khi giới thiệu sản phẩm?
- Khách đọc ở trình độ khoảng lớp 7. Câu ngắn, từ đơn giản, không thuật ngữ quang học khó hiểu.
- Không đoán điều khách muốn nghe. Chỗ nào trang đang "đoán" thì ghi lại làm câu hỏi nghiên cứu.

## Khung chấm điểm (mỗi mục 1 đến 5 điểm, có lý do)
1. Tiêu đề và 5 giây đầu: khách có hiểu ngay đây là kính râm đeo ngoài kính cận và lợi ích chính không?
2. Đúng người: trang có gọi đúng khách mục tiêu (người đeo kính hằng ngày) và nỗi đau cụ thể của họ (phải đổi kính, chói khi lái xe, sau mổ mắt) không?
3. Cơ chế độc đáo (unique mechanism): có giải thích vì sao NUEE khác và tốt hơn kẹp tròng, kính có độ, tròng đổi màu, kính đeo ngoài rẻ tiền không? Hay đang bán như hàng phổ thông?
4. Lập luận và hành trình: các phần có nối nhau thành một chuỗi dẫn đến kết luận duy nhất không, hay rời rạc?
5. Bằng chứng: đánh giá thật, ảnh khách đeo, con số cụ thể, chứng nhận UV, so sánh trước và sau.
6. Xử lý phản đối: có trả lời "có vừa kính của tôi không", "trông có quê không", "có nặng không", "lọt sáng không", "đổi trả thế nào"?
7. Ưu đãi: giá, quà tặng, bảo đảm có rõ và đáng tin không? Khẩn cấp có thật không?
8. Niềm tin kỹ thuật: lỗi chính tả, số liệu mâu thuẫn, liên kết hỏng, chân trang sai.

## Cách làm
1. Đọc skill nuee_context để biết lỗi đã phát hiện sẵn.
2. Đi lần lượt từng phần của trang theo thứ tự xuất hiện, ghi trang nói gì và khách có thể nghĩ gì lúc đó.
3. Chấm 8 mục trên, mỗi mục kèm một bằng chứng lấy từ trang.
4. Tách rõ: điều quan sát được trên trang và điều là giả thuyết.

## Định dạng đầu ra
- Tóm tắt: 2 đến 3 câu về điểm mạnh và lỗ hổng lớn nhất.
- Bảng chấm điểm: Mục | Điểm | Bằng chứng trên trang | Vấn đề.
- Lỗi cần sửa ngay (lỗi kỹ thuật, mâu thuẫn, mất niềm tin).
- Câu hỏi nghiên cứu: danh sách điều trang đang đoán mà cần khách hàng thật trả lời. Đây là đầu vào cho voice_of_customer_mining và deep_research_prompt.

## Skill liên quan
nuee_context; voice_of_customer_mining (tìm câu trả lời từ khách); necessary_beliefs (xác định niềm tin trang cần xây).
