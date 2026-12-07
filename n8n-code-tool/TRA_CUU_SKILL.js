// Code Tool 'tra_cuu_skill' - chứa toàn bộ skill nghiên cứu khách hàng của NUEE.
// Biến query là tên skill do AI Agent truyền vào.
const skills = {
  "nuee_context": `# Skill: Bối cảnh cửa hàng NUEE

Vai trò: cung cấp dữ kiện nền về cửa hàng để mọi skill nghiên cứu khác bám vào. Chỉ dùng dữ kiện có ở đây hoặc trong dữ liệu được cung cấp; điều gì ghi "CẦN BỔ SUNG" thì không được tự điền.

## Cửa hàng
- Tên thương hiệu: NUEE. Website: wearnuee.store (Shopify).
- Thị trường chính: Mỹ (US), có thêm Anh (UK). Tiền tệ USD. Khách đọc và viết tiếng Anh, nên câu trích của khách giữ nguyên tiếng Anh.
- Sản phẩm chủ lực: Ladies Fit Overs, tức kính râm đeo chồng ra ngoài kính cận hoặc kính thuốc đang đeo. Có thêm dòng Men's Fit Overs.
- Thông điệp trang chủ: "Keep Your Glasses. Skip the Switching." và "Find Your Everyday Shades". Lời hứa cốt lõi: không phải tháo kính cận ra để đổi sang kính râm.

## Ưu đãi đang hiển thị (đọc từ trang chủ, tháng 12/2026)
- Banner "LIMITED GIFT - OFFER ENDING SOON!" và "GET 60% OFF AND 2 FREE GIFTS END SOON".
- Miễn phí vận chuyển khi đạt ngưỡng (giỏ hàng ghi "Spend $60 More For Free Shipping").
- Bảo hiểm vận chuyển tuỳ chọn 3,97 USD.
- Hoàn tiền trong 30 ngày (30-Day Money-Back Guarantee).
- Điểm đánh giá 4.8/5, nhưng trang ghi hai con số khác nhau (1,142+ và 1,422+ đánh giá).
- Thanh toán: Visa, Mastercard, Amex, PayPal, Apple Pay, Google Pay, Shop Pay, Afterpay.

## Lỗi đã thấy trên trang (đưa vào phần kiểm tra trang)
- Hai số lượng đánh giá mâu thuẫn nhau, làm giảm độ tin cậy.
- Liên kết Facebook và Instagram ở chân trang trỏ sang huel.com, không phải tài khoản NUEE.
- Nút "GET YOUR NOW" sai ngữ pháp.
- Banner "ending soon" cần kiểm tra có hạn thật không. Không khuyến nghị khan hiếm giả.

## CẦN BỔ SUNG (hỏi chủ cửa hàng hoặc đọc từ dữ liệu)
Giá bán và giá gốc; các màu, kiểu dáng; chất liệu tròng (phân cực, UV400 hay không); khung đeo vừa loại kính nào (kích thước tối đa); quà tặng gồm gì; chính sách vận chuyển, đổi trả chi tiết; đánh giá thật của khách; nguồn khách (quảng cáo Meta, TikTok, Google); số đơn và tỷ lệ chuyển đổi.

## Giả thuyết ban đầu về khách hàng (phải kiểm chứng bằng nghiên cứu)
- Phụ nữ khoảng 40 đến 70 tuổi, đeo kính cận, viễn hoặc đa tròng hằng ngày; nhiều người vừa mổ đục thuỷ tinh thể, nhạy cảm với ánh sáng, hay lái xe ban ngày.
- Giải pháp họ đang dùng: kính râm có độ (đắt), kẹp tròng (clip-on), tròng đổi màu (photochromic), tháo đổi hai cặp kính, kính đeo ngoài loại rẻ ở hiệu thuốc.
- Nỗi lo có thể có: kính đeo ngoài trông to, quê, "như kính bà cụ"; nặng mũi; lọt sáng hai bên; hay quên hoặc làm rơi kính khi đổi qua đổi lại.
Đây chỉ là điểm xuất phát, không phải kết luận. Báo cáo phải ghi "Giả thuyết" khi dùng các ý này mà chưa có bằng chứng.

## Skill liên quan
Mọi skill khác đều dựa vào skill này. Thứ tự làm việc chuẩn: sales_page_audit, voice_of_customer_mining, customer_avatar_research, existing_solutions, curiosity_corruption, deep_research_prompt, avatar_sheet, offer_brief, necessary_beliefs.`,
  "sales_page_audit": `# Skill: Đánh giá trang bán hàng (Sales Page Audit)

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
nuee_context; voice_of_customer_mining (tìm câu trả lời từ khách); necessary_beliefs (xác định niềm tin trang cần xây).`,
  "voice_of_customer_mining": `# Skill: Khai thác tiếng nói khách hàng (Voice of Customer Mining)

Dựa trên Research Part 1 và Part 2: thị trường tự nói cho ta biết họ muốn nghe gì, bằng chính ngôn ngữ của họ. Nhiệm vụ là tìm và chép nguyên văn, không diễn giải lại.

Vai trò: nhà nghiên cứu thị trường. Mục tiêu: gom lời thật của khách vào đúng ô trong tài liệu nghiên cứu.

## Nguồn tìm kiếm (theo thứ tự ưu tiên)
1. Diễn đàn và Reddit: ví dụ r/glasses, r/Cataracts, r/eyetriage, r/AskWomenOver40, r/AskOldPeople, diễn đàn về lái xe, du lịch, câu cá, làm vườn. Tìm từ khoá: "fit over sunglasses", "fitover", "sunglasses over glasses", "clip on vs fit over", "after cataract surgery sunglasses", "prescription sunglasses too expensive".
2. Amazon: các sản phẩm kính đeo ngoài bán chạy, nhiều đánh giá. Đọc riêng đánh giá 5 sao (khách thích gì, kết quả gì) và 1 sao (khách ghét gì, chuyện tệ).
3. Google: "fit over sunglasses horror story", "clip on sunglasses scratched lenses", lịch sử kính râm, bài báo về ánh sáng chói và tai nạn khi lái xe.
4. Công cụ số liệu (nếu có): SimilarWeb, Google Trends để xem nhân khẩu học và xu hướng.

## Cách lọc chủ đề
- Ưu tiên chủ đề nhiều trả lời (khách đang tham gia) hơn chủ đề chỉ nhiều lượt xem.
- Ưu tiên bài gần đây để biết khách đang dùng gì bây giờ, nhưng bài cũ vẫn có giá trị để tìm xu hướng sớm.
- Tiêu đề chủ đề nhiều lượt xem dùng được làm ý tưởng tiêu đề email, quảng cáo.
- Chọn nhóm đúng tuổi nếu diễn đàn có chia nhóm (40+, 50+).
- Một chủ đề hay, nơi một người kể cả hành trình của mình, đáng giá hơn mười chủ đề hời hợt. Khi gặp, đọc hết.

## Quy tắc trích dẫn
- Chép nguyên văn tiếng Anh, giữ cả lỗi chính tả. Ghi nguồn (trang, tiêu đề chủ đề, đường link nếu có).
- Không cần lời khách đúng sự thật, chỉ cần biết thị trường đang nói và tin gì.
- Một câu có thể đặt vào nhiều ô nếu hợp.
- Đánh dấu nổi bật những câu "đắt giá" có thể dùng thẳng làm câu mở đầu bài bán hàng. Ví dụ dạng: "With every bite, I knew I was messing up big time."
- Ghi nhận ước muốn thật thay vì ước muốn chung chung. "Muốn hết chói" yếu hơn nhiều so với một câu khách tự kể về cảm giác của mình.

## Ô phân loại (khớp với customer_avatar_research và existing_solutions)
Khách là ai; thái độ; ước mơ và hy vọng; thành công và thất bại; lực bên ngoài cản trở; định kiến; niềm tin cốt lõi; giải pháp đang dùng; trải nghiệm với giải pháp; điều thích; điều ghét; chuyện kinh hoàng; khách có tin giải pháp hiện có hiệu quả không; tò mò; tha hoá.

## Khi nào dừng
Dừng khi các ô đều có lời thật và đã thấy rõ góc độ viết bài. Thường mất 2 đến 3 giờ cho một sản phẩm.

## Định dạng đầu ra
Bảng: Ô phân loại | Trích dẫn nguyên văn | Nguồn | Ghi chú (vì sao đắt giá). Sau bảng: 3 đến 5 phát hiện bất ngờ.

## Skill liên quan
customer_avatar_research; existing_solutions; curiosity_corruption; deep_research_prompt.`,
  "customer_avatar_research": `# Skill: Nghiên cứu chân dung khách hàng (Customer Avatar Research)

Dựa trên phần "Insights into the demographic" của Research Part 1 và ví dụ thực hành trong Part 2.

Vai trò: nhà nghiên cứu khách hàng. Mục tiêu: trả lời 7 câu hỏi dưới đây bằng bằng chứng thật để sau này viết bài nói đúng giọng khách, như một người quen của họ.

## 7 câu hỏi
1. Khách là ai: tuổi, giới tính, thu nhập, nơi sống, nghề nghiệp, hoàn cảnh (ví dụ phụ nữ 45 đến 70 tuổi ở Mỹ, đeo kính đa tròng, hay lái xe, đã hoặc sắp mổ đục thuỷ tinh thể). Nếu chưa biết, dùng công cụ phân tích như SimilarWeb, dữ liệu đơn hàng, GA4.
2. Thái độ: tôn giáo, chính trị, xã hội, kinh tế. Chỉ ghi khi ảnh hưởng đến cách nói. Ví dụ: họ tiết kiệm hay chi mạnh, có từng bị lừa khi mua online không, thích hàng thực dụng hay thời trang.
3. Ước mơ và hy vọng: không chỉ về sản phẩm mà về cuộc sống. Ví dụ: tự lái xe đi thăm cháu mà không sợ chói, đi du lịch biển, trông vẫn sành điệu ở tuổi 60. Tìm câu khách tự nói, không tự nghĩ ra.
4. Thành công và thất bại: liên quan đến vấn đề. Họ đã thử gì và thành công đến đâu, thất bại ở đâu (mua kính có độ đắt rồi làm mất, kẹp tròng bị xước).
5. Lực bên ngoài cản trở: câu chuyện khách tự kể vì sao mình chưa giải quyết được. Ví dụ: "bảo hiểm không chi trả kính râm có độ", "bác sĩ mắt bán quá đắt", "hãng kính chỉ làm kiểu cho người trẻ".
6. Định kiến: khuôn mẫu khách tin. Ví dụ: "kính đeo ngoài là đồ của người già", "đồ rẻ trên mạng là hàng kém". Phản ánh đúng định kiến trong bài viết giúp khách thấy "người này hiểu mình".
7. Niềm tin cốt lõi về cuộc sống, tình yêu, gia đình: tóm 1 đến 3 câu.

## Lưu ý từ ví dụ thực tế
- Ước mơ thật thường không phải điều người viết đoán. Trong ví dụ giảm cân, người phụ nữ không muốn "gợi cảm", mà muốn chồng tự hào về mình. Tìm loại câu như vậy cho NUEE.
- Gia đình, bạn bè và sự ủng hộ hay không ủng hộ của họ thường là chủ đề lớn.
- Ghi lại câu chuyện cá nhân dài, có trước và sau, có cảm xúc. Đó là nguyên liệu tốt nhất.

## Định dạng đầu ra
Mỗi câu hỏi một mục: kết luận ngắn, 2 đến 5 trích dẫn nguyên văn kèm nguồn, mức độ chắc chắn (Có bằng chứng hoặc Giả thuyết). Cuối cùng là đoạn tóm tắt niềm tin cốt lõi viết ở ngôi thứ nhất như lời khách.

## Skill liên quan
voice_of_customer_mining (cách tìm); existing_solutions; avatar_sheet (điền mẫu từ kết quả này).`,
  "existing_solutions": `# Skill: Giải pháp hiện có (Existing Solutions)

Dựa trên phần "Other existing solutions" của Research Part 1 và cách đọc đánh giá Amazon trong Part 2.

Vai trò: nhà nghiên cứu cạnh tranh. Mục tiêu: biết khách đang so NUEE với cái gì trong đầu khi đọc trang bán hàng, để trả lời phản đối và làm nổi bật điểm khác biệt.

## 6 câu hỏi
1. Thị trường đang dùng gì? Liệt kê đủ, ví dụ: kính râm có độ ở cửa hàng kính; kẹp tròng nam châm hoặc kẹp lò xo; tròng đổi màu; đổi qua lại hai cặp kính; kính đeo ngoài giá rẻ ở hiệu thuốc, Walmart; thương hiệu kính đeo ngoài khác; mũ rộng vành; tấm che nắng xe hơi.
2. Trải nghiệm với từng giải pháp: dùng nhiều, ít, hay đã bỏ? Vì sao bỏ?
3. Khách thích gì ở giải pháp đó (nhanh, rẻ, thấy rõ, đẹp)? Nếu NUEE cũng có điều này thì phải nói ra.
4. Khách ghét gì (đắt, nặng, xấu, lọt sáng, xước, rơi, tròng đổi màu không tối trong xe hơi)? NUEE khác thế nào ở đúng điểm này?
5. Có chuyện kinh hoàng không? Ví dụ chói mắt khi lái xe gây suýt tai nạn, kẹp tròng rơi khi đang lái, kính có độ mấy trăm đô bị mất. Chuyện thật thì dùng được trong bài, vừa thu hút vừa làm khách bớt tin giải pháp khác.
6. Khách có tin giải pháp hiện có hiệu quả không? Nếu tin (ví dụ "kính có độ là tốt nhất") thì phải lập luận nhiều hơn. Nếu không tin thì tìm lý do vì sao.

## Cách làm
- Amazon: chọn 3 đến 5 sản phẩm cạnh tranh nhiều đánh giá nhất. Đọc 5 sao để lấy điều thích và kết quả; đọc 1 sao để lấy điều ghét và chuyện kinh hoàng. Chép nguyên văn.
- Diễn đàn: tìm chủ đề so sánh, ví dụ "clip on vs fit over", "photochromic not working in car".
- Khi người mua hỏi "cái này khác gì cái tôi từng mua", câu trả lời nằm trong bảng của skill này.

## Định dạng đầu ra
Bảng: Giải pháp | Khách thích | Khách ghét | Trích dẫn tiêu biểu | Nguồn | NUEE khác thế nào (ghi "Cần xác minh" nếu chưa có thông tin sản phẩm).
Sau bảng: danh sách chuyện kinh hoàng; kết luận khách có tin giải pháp hiện có không và vì sao; 3 điểm khác biệt nên nhấn trong bài.

## Không được làm
Không bịa đặc tính sản phẩm NUEE. Không nói xấu thương hiệu đối thủ bằng thông tin sai.

## Skill liên quan
voice_of_customer_mining; nuee_context; offer_brief; necessary_beliefs.`,
  "curiosity_corruption": `# Skill: Tò mò và Tha hoá (Curiosity and Corruption)

Dựa trên hai phần cuối của Research Part 1 và ví dụ tìm kiếm ở Part 2.

Vai trò: người săn góc câu chuyện. Mục tiêu: tìm câu chuyện có thật làm khách tò mò và giải thích vì sao vấn đề của họ tồn tại, để làm móc câu cho bài bán hàng và quảng cáo.

## Phần 1: Tò mò
Câu hỏi:
1. Đã có ai từng giải quyết nỗi đau này theo cách rất khác chưa? Kết quả ra sao?
2. Có cách giải quyết cũ, trước năm 1960, độc đáo không? Nó thành công nhưng bị quên, hay thất bại, vì sao?
3. Có câu chuyện "khám phá bị lãng quên nay được tìm lại", hoặc giải pháp bị chôn vùi không?
Gợi ý hướng tìm cho kính râm đeo ngoài (phải kiểm chứng trước khi dùng): lịch sử kính râm và kính bảo hộ cho phi công; kính dành cho thợ hàn, người đi băng tuyết; kính đeo ngoài phát triển cho bệnh nhân sau mổ mắt; quân đội từng xử lý chói nắng cho người đeo kính ra sao.
Ví dụ cách dùng từ tài liệu: câu chuyện thuốc trị nấm chân giúp lính Mỹ trong Thế chiến II trở thành tiêu đề "phương pháp bị lãng quên". Người ta thích ý "cái cũ nay lại mới" và "thời xưa đơn giản hơn".

## Phần 2: Tha hoá (Fall from Eden)
Câu hỏi:
1. Có niềm tin rằng vấn đề này trước kia không có hoặc nhẹ hơn không?
2. Có lực bên ngoài nào làm nó tệ đi gần đây không? Lực đó là gì, vì sao nó tồn tại?
3. Có nhóm người nào không gặp vấn đề này không? Vì sao?
Gợi ý hướng tìm (phải kiểm chứng): giá kính râm có độ tăng và bảo hiểm không chi trả; đèn pha LED và màn hình làm tăng chói; người lớn tuổi lái xe nhiều hơn; ngành kính thiết kế cho người trẻ, bỏ quên người đeo kính.

## Quy tắc
- Chỉ dùng chuyện có nguồn. Ghi đường link hoặc tên nguồn. Không bịa thuyết âm mưu, không nói sai về y khoa.
- Mỗi góc phải nối được về sản phẩm: vì sao chuyện này dẫn đến NUEE?

## Định dạng đầu ra
Bảng: Góc câu chuyện | Loại (Tò mò hoặc Tha hoá) | Tóm tắt | Nguồn | Mức xác thực | Cách nối về NUEE | Gợi ý tiêu đề (tiếng Anh). Chọn ra 2 góc mạnh nhất kèm lý do.

## Skill liên quan
voice_of_customer_mining; necessary_beliefs (góc tốt dẫn đến niềm tin cần có); deep_research_prompt.`,
  "deep_research_prompt": `# Skill: Viết prompt nghiên cứu sâu (Deep Research Prompt)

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
customer_avatar_research; existing_solutions; curiosity_corruption; voice_of_customer_mining; avatar_sheet.`,
  "avatar_sheet": `# Skill: Avatar Sheet (Bảng chân dung khách hàng)

Dựa trên bước 1 phần "For Avatar Doc and Offer Brief" của Foundational Docs SOP. SOP dùng mẫu Avatar Sheet riêng; mẫu dưới đây được dựng lại từ các câu hỏi nghiên cứu của Research Part 1 và 8 mục phân tích của workflow Agent Research Sản phẩm. Nếu chủ cửa hàng có mẫu gốc thì ưu tiên mẫu gốc.

Vai trò: copywriter đã hoàn thành nghiên cứu. Mục tiêu: một tài liệu chân dung khách duy nhất, đọc xong là viết được bài.

## Đầu vào cần có
Research Doc (từ deep_research_prompt), kết quả customer_avatar_research, existing_solutions, và các Google Doc theo angle do workflow Reddit tạo ra. Thiếu đầu vào nào thì ghi rõ mục đó "Chưa có dữ liệu".

## Mẫu Avatar Sheet
1. Tên gọi và một câu mô tả avatar (ví dụ: "Linda, 58 tuổi, đeo kính đa tròng, lái xe đi làm mỗi ngày").
2. Nhân khẩu học: tuổi, giới tính, nơi sống, thu nhập, nghề, gia đình.
3. Một ngày của họ: lúc nào gặp vấn đề (lái xe buổi sáng, đi biển, làm vườn, đón cháu).
4. Cảm xúc hằng ngày với vấn đề (Emotions).
5. Câu chuyện và trải nghiệm tiêu biểu (Stories and Experiences), kèm trích dẫn.
6. Ước mơ và hy vọng: lời thật của khách.
7. Nỗi đau, khó khăn và nỗi sợ (Struggles and Fears): điều họ không muốn xảy ra lần nữa.
8. Thành công và thất bại đã có.
9. Lực bên ngoài họ đổ lỗi.
10. Định kiến.
11. Giải pháp đã thử, điều thích và ghét (Solutions).
12. Câu hỏi họ hay hỏi trước khi mua (Questions).
13. Phản đối khi mua: giá, kích cỡ, thẩm mỹ, chất lượng, tin cậy cửa hàng online.
14. Từ ngữ đặc trưng (Buzzwords and Language): danh sách cụm từ nguyên văn tiếng Anh dùng được cho tiêu đề, hook.
15. Niềm tin cốt lõi về cuộc sống, tình yêu, gia đình (1 đến 3 câu).
16. Nơi họ ở trên mạng: nền tảng, nhóm, kênh họ tin.
17. Insight khác.

## Quy tắc
- Mỗi mục có ít nhất một trích dẫn nguyên văn kèm nguồn, nếu dữ liệu có.
- Ghi "Giả thuyết" cho điều chưa có bằng chứng.
- Không tự bịa đặc tính sản phẩm hay số liệu.

## Định dạng đầu ra
Tài liệu Markdown theo đúng 17 mục trên, sẵn sàng dán vào Google Docs. Cuối tài liệu: 3 insight quan trọng nhất cho người viết quảng cáo.

## Skill liên quan
customer_avatar_research; existing_solutions; offer_brief (bước tiếp theo); necessary_beliefs.`,
  "offer_brief": `# Skill: Offer Brief (Bản tóm tắt ưu đãi)

Dựa trên bước 2 phần "For Avatar Doc and Offer Brief" của Foundational Docs SOP. SOP dùng mẫu Offer Brief riêng; mẫu dưới đây được dựng theo các yếu tố chuẩn của bài bán hàng direct response. Nếu chủ cửa hàng có mẫu gốc thì ưu tiên mẫu gốc.

Vai trò: copywriter direct response. Mục tiêu: một trang tóm tắt mọi thứ người viết cần biết về ưu đãi.

## Đầu vào cần có
nuee_context (sản phẩm, giá, ưu đãi thật), avatar_sheet, existing_solutions. Lấy danh sách sản phẩm, giá, biến thể thật từ dữ liệu Shopify nếu có.

## Mẫu Offer Brief
1. Sản phẩm: tên, mô tả một câu, biến thể, giá bán, giá gốc.
2. Khách mục tiêu: một câu, lấy từ avatar_sheet.
3. Vấn đề chính: nỗi đau số 1, bằng lời của khách.
4. Lời hứa lớn (Big Promise): kết quả cụ thể khách nhận được.
5. Cơ chế độc đáo của vấn đề: vì sao các cách trước đây thất bại (nguyên nhân gốc bất ngờ).
6. Cơ chế độc đáo của giải pháp: vì sao NUEE giải quyết được, khác và tốt hơn kẹp tròng, kính có độ, tròng đổi màu, kính đeo ngoài rẻ tiền. Phải dựa trên đặc tính thật của sản phẩm.
7. Lợi ích chính: 5 đến 7 lợi ích, mỗi lợi ích gắn với một nỗi đau.
8. Gói ưu đãi (Offer Stack): sản phẩm, quà tặng, combo, miễn phí vận chuyển; giá trị từng phần.
9. Bảo đảm: 30 ngày hoàn tiền và điều kiện.
10. Bằng chứng: số đánh giá, điểm, trích dẫn khách, chứng nhận UV.
11. Phản đối và cách trả lời: ít nhất 5 phản đối từ avatar_sheet.
12. Khẩn cấp và khan hiếm: chỉ ghi nếu có thật (hạn khuyến mãi, số lượng). Không khuyến nghị khan hiếm giả.
13. Góc tiếp cận đề xuất: 2 đến 3 angle, lấy từ curiosity_corruption và các angle của workflow Reddit.
14. Tiêu đề thử nghiệm: 5 tiêu đề tiếng Anh.

## Quy tắc
- Chỗ nào chưa có thông tin sản phẩm thì ghi "CẦN BỔ SUNG", không bịa.
- Nêu rõ mâu thuẫn đang có trên trang (ví dụ hai số lượng đánh giá khác nhau) để sửa trước khi chạy quảng cáo.

## Định dạng đầu ra
Tài liệu Markdown theo 14 mục, sẵn sàng dán vào Google Docs.

## Skill liên quan
avatar_sheet; existing_solutions; curiosity_corruption; necessary_beliefs (bước tiếp theo).`,
  "necessary_beliefs": `# Skill: Niềm tin bắt buộc (Necessary Beliefs)

Dựa trên phần "For Necessary Beliefs Doc" của Foundational Docs SOP và bài giảng về phương pháp lập luận (trường phái Agora).

Vai trò: người xây lập luận bán hàng. Mục tiêu: danh sách ngắn các niềm tin khách phải có, theo đúng thứ tự, để mọi nội dung sau này đều dẫn khách qua từng niềm tin đó.

## Nguyên tắc cốt lõi
1. Lập luận trước, từ ngữ sau. Bài bán hàng mạnh không nhờ những từ "kinh ngạc", "đột phá", mà nhờ một lập luận chặt chẽ cả về lý trí lẫn cảm xúc, dẫn khách đến một kết luận duy nhất. Từ ngữ hay chỉ có giá trị khi đặt trên nền lập luận vững.
2. Marketing là chuyển niềm tin hiện có của khách thành niềm tin giúp họ mua.
3. Mọi bài bán hàng là một hành trình. Đích đến là một niềm tin cần có trước khi giới thiệu ưu đãi. Niềm tin đó là kim chỉ nam, giúp biết mình đang đi đúng hay lạc hướng, đã nói đủ chưa.
4. Luôn có cơ chế độc đáo (unique mechanism): một cách mới, khác và tốt hơn để đạt kết quả. Không bán hàng phổ thông mua đâu cũng được; nếu chỉ giáo dục chung chung thì khách sẽ mua ở chỗ khác.
5. Tất cả nội dung giáo dục, thông tin đều nhằm chỉ ra cơ chế đó khác ở đâu và tốt hơn ở đâu.

## Cách làm
1. Đọc Research Doc, avatar_sheet, offer_brief. Thiếu tài liệu nào thì ghi rõ và làm với dữ liệu đang có.
2. Liệt kê niềm tin hiện tại của khách đang cản việc mua (ví dụ "kính đeo ngoài trông quê", "chỉ kính có độ mới thật sự tốt", "đồ mua online không vừa kính của tôi").
3. Với mỗi niềm tin cản trở, viết niềm tin thay thế cần có.
4. Lọc còn tối đa 6 niềm tin thật sự bắt buộc. Sắp theo thứ tự logic: vấn đề, nguyên nhân, cơ chế, sản phẩm, tin cậy, hành động.
5. Mỗi niềm tin kèm bằng chứng có thể dùng để xây nó (trích dẫn khách, số liệu, demo, bảo đảm).

## Định dạng đầu ra
- Câu mở: niềm tin đích (North Star) trong một câu.
- Danh sách tối đa 6 niềm tin, mỗi mục gồm: câu tiếng Anh dạng "I believe that..." (dùng thẳng cho copy); bản dịch "Tôi tin rằng..."; niềm tin cũ đang thay thế; bằng chứng hoặc cách chứng minh; skill nguồn.
- Kiểm tra cuối: nếu khách tin đủ các điều trên, có còn lý do gì không mua? Nếu còn, bổ sung hoặc sửa.

## Skill liên quan
avatar_sheet; offer_brief; existing_solutions; curiosity_corruption; sales_page_audit (dùng niềm tin để viết lại trang).`
};
const key = String(query || "").trim().toLowerCase().replace(/[\s-]+/g, "_");
if (skills[key]) {
  return skills[key];
}
return "Không có skill tên: " + query + ". Các skill có: " + Object.keys(skills).join(", ");
