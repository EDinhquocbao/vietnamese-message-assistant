"""Nội dung chữ cho slide: bảng thuật ngữ và lời thoại người trình bày (speaker notes), theo đúng thứ tự 31 slide.

Lời thoại hiện ở chế độ Presenter của PowerPoint (người nghe không thấy). Số liệu khớp báo cáo và docs/improvement_plan.md.
"""

GLOSSARY_MODEL = [
    ("Fine-tune (tinh chỉnh)", "Lấy mô hình đã học sẵn trên kho văn bản lớn rồi huấn luyện thêm trên dữ liệu của bài toán, "
                               "không huấn luyện từ đầu"),
    ("Transformer", "Kiến trúc mạng nơ-ron dùng cơ chế chú ý: mỗi từ “nhìn” được mọi từ khác trong câu"),
    ("Seq2seq", "Mô hình đọc một câu và sinh ra một câu khác, ví dụ câu có lỗi → câu đúng"),
    ("ViT5", "Mô hình T5 huấn luyện sẵn cho tiếng Việt (226 triệu tham số), dùng cho cả sửa lỗi và diễn đạt lại"),
    ("Token, tokenizer", "Mảnh chữ mà mô hình xử lý; tokenizer là bộ cắt câu thành các token"),
    ("Beam search, N-best", "Cách sinh câu giữ nhiều phương án tốt cùng lúc; N-best là N câu tốt nhất để người dùng chọn"),
    ("Telex, teencode", "Telex: gõ dấu bằng chữ cái (nguowif → người). Teencode: cách viết tắt (ko, dc, kcj)"),
    ("Train / val / test", "Tập để học / để chọn tham số / để chấm cuối cùng; tập test không bao giờ dùng khi huấn luyện"),
]

GLOSSARY_EVAL = [
    ("WER, CER", "Tỉ lệ từ sai (WER) và ký tự sai (CER) so với câu chuẩn; càng thấp càng tốt"),
    ("Câu đúng hết (EM)", "Tỉ lệ câu mà hệ thống sửa ra khớp hoàn toàn với câu chuẩn"),
    ("Precision, Recall, F0.5", "Tỉ lệ chỗ sửa đúng, tỉ lệ lỗi được sửa; F0.5 ưu tiên sửa đúng hơn sửa nhiều"),
    ("Sửa quá tay", "Câu vốn đã đúng mà hệ thống vẫn đổi; đo bằng cách đưa thẳng câu chuẩn vào hệ thống"),
    ("BLEU, iBLEU", "Đo độ trùng từ với câu tham chiếu; iBLEU trừ điểm khi chỉ chép lại câu gốc"),
    ("Embedding, cosine", "Biểu diễn câu thành vectơ số; cosine càng gần 1 thì hai câu càng giống nghĩa"),
    ("NLI", "Mô hình cho biết câu A có suy ra câu B không; dùng để loại câu diễn đạt bị đổi nghĩa"),
    ("Rò rỉ dữ liệu", "Câu của tập test lọt vào dữ liệu huấn luyện, làm kết quả đẹp giả tạo"),
]

NOTES = [
    # 1. Bìa
    "Em chào thầy và các bạn. Em là Đinh Quốc Bảo, lớp 24DAI. Hôm nay em xin trình bày đồ án môn Xử lý ngôn ngữ tự nhiên "
    "với đề tài “Hệ thống sửa lỗi chính tả và gợi ý diễn đạt cho tin nhắn tiếng Việt”, dưới sự hướng dẫn của thầy Trần Hàm Dương.",
    # 2. Nội dung trình bày
    "Bài trình bày gồm năm phần: giới thiệu bài toán; cơ sở lý thuyết và các thuật ngữ; dữ liệu và phương pháp; thực nghiệm "
    "và kết quả; cuối cùng là quá trình thực hiện, bài học và kết luận.",
    # 3. Mở phần 01
    "Đầu tiên em xin giới thiệu bài toán mà đồ án giải quyết.",
    # 4. Lý do chọn đề tài
    "Khi nhắn tin trên điện thoại, chúng ta thường gõ nhanh, bỏ dấu, viết tắt như “ko”, “dc”, hay gõ Telex chưa chuyển như "
    "“nguowif”. Khó khăn lớn là tiếng Việt bỏ dấu rất mơ hồ: “con yeu qua” có thể là “con yêu quá” hoặc “còn yêu quá”. Nếu "
    "hệ thống tự sửa sai thì còn tệ hơn không sửa, vì nó đổi ý người viết. Vì vậy bài toán của em là: đầu vào là một tin nhắn "
    "có lỗi, đầu ra là câu đã sửa, tối đa ba phương án, kèm một câu diễn đạt lại; ngoài ra hệ thống gợi ý ngay trong lúc gõ.",
    # 5. Mục tiêu và phạm vi
    "Mục tiêu gồm ba ý: sửa lỗi tin nhắn tốt hơn mốc so sánh, gợi ý khi gõ đủ nhanh, và diễn đạt lại mà vẫn giữ nghĩa. Phạm "
    "vi là tin nhắn ngắn, chạy được trên laptop có GPU 6 GB; em không làm hội thoại nhiều lượt và không huấn luyện mô hình "
    "từ đầu. Về phương pháp, em tinh chỉnh mô hình ViT5, thêm dữ liệu lỗi nhân tạo, kết hợp từ điển, và đặc biệt chú ý chia "
    "dữ liệu sao cho không bị rò rỉ.",
    # 6. Mở phần 02
    "Phần thứ hai là cơ sở lý thuyết: các kỹ thuật, công cụ và những thuật ngữ sẽ dùng trong bài.",
    # 7. Kỹ thuật và công cụ
    "Về tiền xử lý, em chỉ chuẩn hóa Unicode và khoảng trắng, không hạ chữ thường hay bỏ dấu vì lỗi dấu chính là thứ cần sửa. "
    "Mô hình chính là ViT5-base, một mô hình Transformer tiếng Việt; để lọc câu diễn đạt em dùng thêm mô hình nhúng câu "
    "MiniLM và mô hình suy diễn NLI. Toàn bộ viết bằng Python với PyTorch và thư viện Transformers, chạy trên laptop RTX 3050 6 GB.",
    # 8. Thuật ngữ mô hình
    "Trước khi vào phần chính, em xin giải thích nhanh một số thuật ngữ. Tinh chỉnh nghĩa là lấy mô hình đã học sẵn rồi học "
    "thêm trên dữ liệu của mình. Seq2seq là mô hình đọc một câu và sinh ra câu khác, ở đây là câu lỗi thành câu đúng. Beam "
    "search giữ nhiều phương án cùng lúc, nhờ đó em có N-best để người dùng chọn. Telex là cách gõ dấu bằng chữ cái, còn "
    "teencode là kiểu viết tắt. Và train, val, test là ba tập dữ liệu tách biệt, tập test chỉ dùng để chấm cuối cùng.",
    # 9. Thuật ngữ đánh giá
    "Về đánh giá: WER là tỉ lệ từ sai, càng thấp càng tốt. Câu đúng hết là tỉ lệ câu sửa khớp hoàn toàn. F0.5 ưu tiên sửa "
    "đúng hơn sửa nhiều, vì sửa sai câu của người dùng tệ hơn bỏ sót một lỗi. Sửa quá tay là khi câu đã đúng mà hệ thống vẫn "
    "đổi. BLEU đo độ trùng từ, còn iBLEU phạt việc chép lại câu gốc. NLI kiểm tra hai câu có suy ra nhau không. Và rò rỉ dữ "
    "liệu là khi câu test lọt vào dữ liệu học, làm kết quả đẹp giả tạo.",
    # 10. Mở phần 03
    "Phần thứ ba là dữ liệu và phương pháp.",
    # 11. Bộ dữ liệu
    "Đồ án dùng khoảng 65 nghìn cặp câu thật để huấn luyện sửa lỗi, cộng thêm gần 90 nghìn câu lỗi nhân tạo, và hơn 91 nghìn "
    "cặp câu cho diễn đạt lại. Bảng bên phải là ví dụ: một câu bình luận viết tắt, một câu văn bản có lỗi dấu, và một câu nhân "
    "tạo kiểu gõ nhanh, kèm câu chuẩn tương ứng.",
    # 12. Tổng quan 4 bộ dữ liệu
    "Em dùng bốn bộ dữ liệu, mỗi bộ một vai trò. VSEC là văn bản trang trọng như luận văn, lỗi do người viết thật. ViLexNorm "
    "là bình luận mạng xã hội, giống tin nhắn nhất, do người gán nhãn, nên em dùng làm tập test chính. VEC lớn nhất nhưng nhãn "
    "do mô hình ngôn ngữ lớn sinh ra nên có nhiễu, em chỉ dùng để bổ sung dữ liệu học. ViSP dùng cho diễn đạt lại. Mỗi dòng "
    "đều là một cặp câu nguồn và câu đích; sau khi làm sạch em đưa về chung hai cột source và target.",
    # 13. Chuẩn bị dữ liệu
    "Khi khảo sát dữ liệu em phát hiện hai vấn đề. Thứ nhất, ViSP ghi 1,18 triệu dòng nhưng thực chất chỉ khoảng 47 nghìn cụm "
    "câu đồng nghĩa, mỗi cụm liệt kê mọi cặp, nên em chỉ lấy hai cặp mỗi cụm. Thứ hai, VEC chứa sẵn 83% câu của ViLexNorm; nếu "
    "giữ nguyên thì mô hình đã thấy trước tập test, nên em bỏ 8.665 dòng trùng. Em chia tập theo nhóm câu chuẩn và kiểm tra "
    "chéo: không câu test nào nằm trong dữ liệu học. Ngoài ra em sinh tự động gần 90 nghìn câu lỗi nhân tạo từ tập train, và "
    "chuẩn bị bộ stress test 8 kiểu lỗi cùng tập kiểm thử 41 tin nhắn.",
    # 14. Pipeline
    "Quy trình gồm năm bước: tải dữ liệu, tiền xử lý và chia tập, biểu diễn bằng tokenizer của ViT5 và từ điển, huấn luyện "
    "theo hai giai đoạn, rồi đánh giá trên ba tập test, stress test và chấm thủ công.",
    # 15. Kiến trúc
    "Đây là kiến trúc hệ thống. Giao diện chạy trên trình duyệt, nói chuyện với máy chủ Python qua WebSocket. Khi người dùng "
    "đang gõ, tầng từ điển đề xuất ứng viên rất nhanh, rồi mô hình ViT5 chấm lại khi người dùng dừng tay. Khi bấm Gửi, mô hình "
    "sửa cả câu, sau đó mô hình diễn đạt lại sinh 8 ứng viên và bộ lọc chỉ giữ câu không làm mất số, tên riêng hay phủ định.",
    # 16. Gợi ý khi gõ
    "Đây là tính năng gợi ý khi gõ. Gõ xong một từ, từ điển đưa ứng viên trong chưa tới một mili giây. Dừng tay khoảng 350 mili "
    "giây thì ViT5 chấm lại cả câu, mất khoảng 60 đến 120 mili giây. Danh sách hiện tối đa ba câu hoàn chỉnh, từ được sửa in "
    "đậm. Khi gõ dấu chấm hoặc xuống dòng, gợi ý chuyển sang câu mới; muốn sửa câu cũ thì bấm vào câu đó.",
    # 17. Mở phần 04
    "Phần thứ tư là thực nghiệm và kết quả.",
    # 18. Kết quả nổi bật
    "Đây là bốn con số chính. Tỉ lệ từ sai trên tin nhắn thật giảm từ 16,9% khi không sửa xuống còn 3,74%. Câu gõ nhanh được "
    "sửa đúng hoàn toàn tăng từ 6,5% lên 26,5%. Khi gõ, 96,6% từ sai có đáp án nằm trong ba gợi ý. Và độ trễ dưới 150 mili "
    "giây. Phần còn yếu là diễn đạt lại, em sẽ nói rõ ở các slide sau.",
    # 19. Thiết lập thực nghiệm
    "Mô hình là ViT5-base. Vì GPU chỉ có 6 GB, em dùng batch 16 với tích lũy gradient 2, độ chính xác bf16 và bộ tối ưu "
    "Adafactor. Em so sánh với bốn nhóm: mốc chép nguyên đầu vào, một mô hình có sẵn dựa trên BARTpho, các phiên bản ViT5 của "
    "em, và các cách kết hợp với từ điển.",
    # 20. Huấn luyện 2 giai đoạn
    "Đây là lý do em huấn luyện hai giai đoạn. Bản đầu v1 chỉ học dữ liệu thật nên gần như không sửa được câu gõ nhanh, chỉ "
    "6,5%. Giai đoạn 1 em thêm 89 nghìn câu lỗi nhân tạo: câu gõ nhanh tăng lên 26,8%, nhưng mô hình bắt đầu sửa hăng, ví dụ "
    "đổi “hường phấn” thành “hưởng phấn”, nên lỗi trên tin nhắn thật tăng lên 5%. Giai đoạn 2 em cho học lại riêng dữ liệu "
    "thật một epoch với tốc độ học nhỏ: lỗi trên tin nhắn thật trở về 3,74% như v1, mà vẫn giữ được 26,5% ở câu gõ nhanh.",
    # 21. Kết quả so sánh
    "Bảng này so sánh các hệ thống. Mô hình có sẵn dựa trên BARTpho học trên tin tức nên không hợp với tin nhắn: nó thay đổi tới "
    "94% câu vốn đã đúng. Bản cuối của em đạt WER 3,74% trên tin nhắn và 1,16% trên văn bản trang trọng. Biểu đồ bên phải cho "
    "thấy rõ tiến bộ ở câu gõ nhanh qua các phiên bản.",
    # 22. Phát hiện về cách đánh giá
    "Đây là phát hiện em thấy quan trọng nhất. Em tự chấm 85 câu diễn đạt lại: máy chấm bằng cosine và NLI cho đạt 87%, nhưng "
    "người chấm chỉ chấp nhận 34%, tức máy đánh giá cao gấp khoảng 2,5 lần. Tương tự, BLEU thưởng cho việc chép câu: chép "
    "nguyên câu gốc được điểm cao hơn cả câu do người viết. Cuối cùng, em luôn đặt điều kiện giữ trước khi xem kết quả test; "
    "hai cách ghép từ điển không đạt điều kiện nên em giữ mô hình cũ và báo cáo trung thực kết quả âm này.",
    # 23. Demo và phân tích lỗi
    "Đây là demo ở chế độ tin nhắn: sau khi gửi, hệ thống đưa ba câu đã sửa và một câu diễn đạt; chữ trong khung giữ nguyên để "
    "người dùng tự quyết định. Bên phải là hai lỗi tiêu biểu: viết tắt một chữ cái như “c” có thể là chị hoặc cậu, cần ngữ "
    "cảnh hội thoại; và lỗi sửa thành từ có thật làm đổi nghĩa, như “tuấn hoàn” thành “kiệt quệ”. Đó là lý do hệ thống luôn "
    "để người dùng chọn.",
    # 24. Chế độ văn bản
    "Ngoài khung tin nhắn, em làm thêm chế độ văn bản giống phần mềm soạn thảo: gõ nhiều đoạn, chỉ sửa chính tả, gợi ý hiện "
    "ngay dưới dòng đang gõ. Chế độ này cho thấy hệ thống có thể dùng trong các phần mềm soạn văn bản, không chỉ trong ô "
    "nhắn tin.",
    # 25. Mở phần 05
    "Phần cuối, em xin chia sẻ quá trình thực hiện, những khó khăn, bài học và kết luận.",
    # 26. Tiến độ
    "Đồ án kéo dài khoảng năm tuần. Tuần đầu em khảo sát và xử lý dữ liệu, sau đó huấn luyện mô hình và tích hợp demo đầu tiên "
    "vào cuối tháng 10. Tiếp theo là giai đoạn đánh giá, có chấm thủ công. Tháng 11 em làm tính năng gợi ý khi gõ, rồi hoàn "
    "thiện giao diện và báo cáo. Mỗi giai đoạn em đều ghi lại kết quả, kể cả các thử nghiệm không thành công.",
    # 27. Khó khăn
    "Đây là các khó khăn chính. Phần cứng hạn chế, em giải quyết bằng các kỹ thuật tiết kiệm bộ nhớ. Dữ liệu ban đầu không giống "
    "tin nhắn, em bổ sung dữ liệu mạng xã hội. Phát hiện rò rỉ dữ liệu, em loại bỏ phần trùng. Mô hình không sửa được lỗi gõ "
    "nhanh, em sinh dữ liệu nhân tạo; sau đó mô hình sửa quá hăng, em thêm giai đoạn 2. Và khi chỉ số tự động không đáng tin, "
    "em chấm thủ công.",
    # 28. Bài học
    "Qua đồ án, em rút ra sáu bài học: luôn so với một mốc đơn giản; kiểm tra rò rỉ cả giữa các bộ dữ liệu khác nhau; cải thiện "
    "một phía chưa đủ mà phải đo cả hai phía; chỉ số tự động có thể sai nên cần người chấm; đặt điều kiện trước khi xem kết "
    "quả test; và với những chỗ mơ hồ thì nên để người dùng quyết định.",
    # 29. Kết luận
    "Tóm lại, hệ thống giảm tỉ lệ từ sai trên tin nhắn thật từ 16,9% xuống 3,74%, gợi ý khi gõ đủ nhanh và chạy hoàn toàn trên "
    "máy cá nhân. Hạn chế là diễn đạt lại còn yếu, câu bỏ hết dấu cần nhiều lần chọn, và đánh giá thủ công mới có một người "
    "chấm. Hướng phát triển là xây dữ liệu diễn đạt theo văn phong tin nhắn, gợi ý theo từng ký tự và đóng gói thành bàn phím.",
    # 30. Tài liệu tham khảo
    "Đây là các tài liệu tham khảo chính; danh sách đầy đủ 35 tài liệu theo chuẩn IEEE nằm trong báo cáo.",
    # 31. Kết thúc
    "Em xin cảm ơn thầy và các bạn đã lắng nghe. Em rất mong nhận được câu hỏi và góp ý. Nếu thầy muốn, em có thể chạy demo "
    "trực tiếp.",
]
