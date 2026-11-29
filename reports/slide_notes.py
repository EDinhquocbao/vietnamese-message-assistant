"""Nội dung chữ cho slide: bảng thuật ngữ và lời thoại người trình bày (speaker notes), theo đúng thứ tự slide.

Phần nói chính 17 slide, nhắm 8–10 phút kể cả demo (người dùng muốn ngắn vừa đủ, không phải báo cáo học thuật đầy đủ);
10 slide phụ lục chỉ dùng khi được hỏi. Lời thoại hiện ở chế độ Presenter của PowerPoint. Số liệu khớp báo cáo.
"""

GLOSSARY = [
    ("Tinh chỉnh (fine-tune)", "Lấy mô hình đã học sẵn trên kho văn bản lớn rồi cho học thêm dữ liệu của bài toán"),
    ("ViT5, seq2seq", "Mô hình Transformer tiếng Việt đọc một câu và sinh ra câu khác: câu có lỗi → câu đúng"),
    ("Telex, teencode", "Telex: gõ dấu bằng chữ cái (nguowif → người). Teencode: cách viết tắt (ko, dc, kcj)"),
    ("WER", "Tỉ lệ từ sai so với câu chuẩn; càng thấp càng tốt"),
    ("Câu đúng hết", "Tỉ lệ câu mà hệ thống sửa ra khớp hoàn toàn với câu chuẩn"),
    ("Sửa quá tay", "Câu vốn đã đúng mà hệ thống vẫn đổi"),
    ("NLI", "Mô hình cho biết câu A có suy ra câu B không; dùng để loại câu diễn đạt bị đổi nghĩa"),
    ("Rò rỉ dữ liệu", "Câu của tập kiểm tra lọt vào dữ liệu học, làm kết quả đẹp giả tạo"),
]

NOTES = [
    # ---------------- phần nói chính ----------------
    # 1. Bìa
    "Em chào thầy và các bạn. Em là Đinh Quốc Bảo, lớp 24DAI. Em xin trình bày đồ án “Hệ thống sửa lỗi chính tả và gợi ý "
    "diễn đạt cho tin nhắn tiếng Việt”.",
    # 2. Nội dung
    "Bài trình bày gồm năm phần: bài toán, dữ liệu và hệ thống, kết quả kèm demo, quá trình làm, và kết luận.",
    # 3. Lý do chọn đề tài
    "Lý do em chọn đề tài này đến từ chính em. Em hay nhắn tin rất nhanh, tay lại to nên thường bấm nhầm phím, hoặc gõ Telex, "
    "VNI sai khiến chữ nhảy ra không đúng. Ngoài ra tin nhắn còn hay bỏ dấu, viết tắt. Cái khó là tiếng Việt bỏ dấu rất mơ hồ: "
    "“con yeu qua” có thể là “con yêu quá” hay “còn yêu quá”, và nếu sửa sai thì còn tệ hơn không sửa. Vì vậy đầu vào là tin "
    "nhắn có lỗi, đầu ra là câu đã sửa, tối đa ba phương án để chọn, kèm một câu diễn đạt lại.",
    # 4. Mục tiêu
    "Mục tiêu là sửa lỗi tin nhắn tốt hơn mốc so sánh, gợi ý ngay khi gõ đủ nhanh, và diễn đạt lại mà vẫn giữ nghĩa. Phạm vi "
    "là tin nhắn ngắn, chạy được trên laptop GPU 6 GB. Em tinh chỉnh mô hình có sẵn chứ không huấn luyện từ đầu.",
    # 5. Thuật ngữ
    "Em giải thích nhanh vài thuật ngữ. Tinh chỉnh là cho mô hình đã học sẵn học thêm dữ liệu của mình; ở đây em dùng ViT5, "
    "một mô hình đọc câu có lỗi và viết ra câu đúng. WER là tỉ lệ từ sai, càng thấp càng tốt. Sửa quá tay là câu đã đúng mà "
    "vẫn bị đổi. NLI kiểm tra hai câu có cùng ý không. Còn rò rỉ dữ liệu là khi câu dùng để kiểm tra lọt vào dữ liệu học.",
    # 6. Dữ liệu
    "Em dùng bốn bộ dữ liệu. ViLexNorm là bình luận mạng xã hội giống tin nhắn nhất, do người gán nhãn, nên là tập kiểm tra "
    "chính. VSEC là văn bản trang trọng. VEC lớn nhưng nhãn do máy sinh nên chỉ dùng để học thêm. ViSP dùng cho diễn đạt lại. "
    "Khi làm, em phát hiện VEC chứa sẵn 83% câu của ViLexNorm, nên em loại phần trùng để kết quả không bị đẹp giả tạo.",
    # 7. Kiến trúc
    "Hệ thống chạy trên trình duyệt và một máy chủ Python trên máy. Khi đang gõ, từ điển đề xuất từ đúng rất nhanh, rồi mô "
    "hình ViT5 chọn theo cả câu. Khi bấm Gửi, mô hình sửa cả câu, sau đó sinh câu diễn đạt và lọc bỏ câu làm mất số, tên "
    "riêng hay phủ định.",
    # 8. Gợi ý khi gõ
    "Đây là phần gợi ý khi gõ. Gõ xong một từ là có gợi ý trong chưa tới một mili giây; dừng tay một chút thì mô hình chấm lại "
    "cả câu, khoảng một phần mười giây. Danh sách luôn là cả câu, và gõ dấu chấm là sang câu mới.",
    # 9. Hai giai đoạn
    "Đây là phần em muốn giải thích kỹ. Bản đầu chỉ học dữ liệu thật nên gần như không sửa được câu gõ nhanh, chỉ 6,5%. Giai "
    "đoạn 1 em tự sinh thêm 89 nghìn câu lỗi giả, câu gõ nhanh tăng lên 26,8%, nhưng mô hình lại sửa hăng, ví dụ “hường phấn” "
    "thành “hưởng phấn”. Giai đoạn 2 em cho học lại riêng dữ liệu thật một lượt ngắn: lỗi trên tin nhắn thật trở về như cũ mà "
    "vẫn giữ được khả năng sửa gõ nhanh.",
    # 10. Kết quả nổi bật
    "Kết quả chính: tỉ lệ từ sai trên tin nhắn thật giảm từ 16,9% xuống 3,74%. Câu gõ nhanh sửa đúng hoàn toàn tăng từ 6,5% "
    "lên 26,5%. Khi gõ, 96,6% từ sai có đáp án nằm trong ba gợi ý, với độ trễ dưới 150 mili giây.",
    # 11. Phát hiện đánh giá
    "Điểm em thấy quan trọng là cách đánh giá. Em không giao hết cho máy mà tự chấm 85 câu diễn đạt lại: máy cho đạt 87%, "
    "nhưng em chỉ chấp nhận 34%. Nghĩa là chỉ số tự động đánh giá quá cao, nên phần diễn đạt lại thực tế còn yếu. Em cũng luôn "
    "đặt điều kiện trước khi xem kết quả, và ghi lại trung thực cả những thử nghiệm không đạt.",
    # 12. Demo
    "Bây giờ em xin demo trực tiếp. (Chuyển sang trình duyệt, làm theo 5 bước trên slide. Nếu demo lỗi, quay lại các slide ảnh "
    "chụp ở phần phụ lục.)",
    # 13. Khó khăn
    "Trong quá trình làm, em gặp bảy khó khăn chính: máy chỉ có GPU 6 GB, dữ liệu ban đầu không giống tin nhắn, dữ liệu bị rò "
    "rỉ, ký tự lạ làm mô hình không tái tạo được câu, mô hình không sửa được gõ nhanh rồi lại sửa quá hăng, và chỉ số tự động "
    "chấm sai. Mỗi khó khăn em đều có cách xử lý như trong bảng.",
    # 14. Bài học
    "Từ đó em rút ra: luôn so với một mốc đơn giản, kiểm tra rò rỉ cả giữa các bộ dữ liệu, cải thiện một phía chưa đủ, không "
    "tin hoàn toàn vào chỉ số tự động, và chỗ nào mơ hồ thì để người dùng quyết định.",
    # 15. Kết luận
    "Tóm lại, hệ thống sửa lỗi tin nhắn khá tốt và gợi ý khi gõ đủ nhanh, chạy hoàn toàn trên máy cá nhân. Điều em tâm đắc nhất "
    "là đã tự nghĩ ra giải pháp kết hợp từ điển với mô hình, dù chưa hiệu quả như mong muốn, và tự chấm để biết kết quả thật. "
    "Hạn chế là phần diễn đạt lại còn yếu và câu bỏ hết dấu cần nhiều lần chọn. Hướng tới em muốn có dữ liệu diễn đạt theo văn "
    "phong tin nhắn và đóng gói thành bàn phím.",
    # 16. Tài liệu tham khảo
    "Đây là các tài liệu chính; danh sách đầy đủ nằm trong báo cáo.",
    # 17. Cảm ơn
    "Em xin cảm ơn thầy và các bạn đã lắng nghe. Em rất mong nhận được câu hỏi và góp ý.",
    # ---------------- phụ lục: chỉ dùng khi được hỏi ----------------
    # PL. Trang phân cách
    "(Phụ lục) Các slide sau chỉ dùng khi thầy hỏi thêm chi tiết.",
    # Kỹ thuật và công cụ
    "(Khi được hỏi về công cụ) Python, PyTorch, thư viện Transformers; mô hình ViT5-base 226 triệu tham số; lọc câu diễn đạt "
    "bằng mô hình nhúng câu MiniLM và mô hình NLI mDeBERTa-v3; chạy trên laptop RTX 3050 6 GB.",
    # Bộ dữ liệu
    "(Khi được hỏi về quy mô dữ liệu) 65.297 cặp câu thật để học, thêm 89.190 câu lỗi nhân tạo, và 91.566 cặp cho diễn đạt "
    "lại. Bảng bên phải là ví dụ một cặp câu của từng loại.",
    # Chuẩn bị dữ liệu
    "(Khi được hỏi về chia dữ liệu) Chia theo nhóm câu chuẩn và loại câu trùng giữa các tập; kiểm tra chéo không câu kiểm tra "
    "nào nằm trong dữ liệu học. ViSP ghi 1,18 triệu dòng nhưng thực chất 47 nghìn cụm nên chỉ lấy 2 cặp mỗi cụm. VEC trùng 83% "
    "ViLexNorm nên bỏ 8.665 dòng.",
    # Pipeline
    "(Khi được hỏi về quy trình) Năm bước: tải dữ liệu, tiền xử lý và chia tập, biểu diễn, huấn luyện hai giai đoạn, đánh giá.",
    # Thiết lập thực nghiệm
    "(Khi được hỏi về cấu hình huấn luyện) Batch 16 tích lũy 2, độ chính xác bf16, bộ tối ưu Adafactor để vừa GPU 6 GB. So "
    "sánh với mốc chép nguyên đầu vào, mô hình có sẵn BARTpho và các phiên bản ViT5.",
    # Kết quả so sánh
    "(Khi được hỏi so với mô hình khác) Mô hình có sẵn BARTpho học trên tin tức nên đổi tới 94% câu vốn đã đúng; bản của em "
    "đạt 3,74% từ sai trên tin nhắn và 1,16% trên văn bản trang trọng.",
    # Demo và phân tích lỗi
    "(Ảnh chụp dự phòng nếu demo trực tiếp lỗi) Hai lỗi tiêu biểu: viết tắt một chữ cái như “c” có thể là chị hoặc cậu; và "
    "sửa thành từ có thật làm đổi nghĩa như “tuấn hoàn” thành “kiệt quệ”.",
    # Chế độ văn bản
    "(Ảnh chụp dự phòng) Chế độ văn bản giống phần mềm soạn thảo: gõ nhiều đoạn, chỉ sửa chính tả, gợi ý dưới dòng đang gõ.",
    # Tiến độ
    "(Khi được hỏi về tiến độ) Khoảng năm tuần: khảo sát và dữ liệu tuần đầu, huấn luyện và demo cuối tháng 10, đánh giá có "
    "chấm tay, tháng 11 làm gợi ý khi gõ rồi hoàn thiện giao diện và báo cáo.",
]
