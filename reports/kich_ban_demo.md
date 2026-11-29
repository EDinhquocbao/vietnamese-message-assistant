# Kịch bản demo trực tiếp (khoảng 2–3 phút)

Đã chạy thử toàn bộ kịch bản trên laptop ngày 29/11/2026. Kết quả bên dưới là kết quả thật lúc chạy thử.

## Trước giờ trình bày (làm trước 5–10 phút)

1. Tắt mọi thứ đang dùng GPU: cửa sổ Streamlit cũ, notebook, game.
2. Mở PowerShell ở thư mục dự án rồi chạy:

   ```powershell
   cd D:\Students\NLP\Final_NLP_Project\vietnamese-message-assistant
   ```

   ```powershell
   .venv\Scripts\python.exe -X utf8 -m app.realtime.server
   ```

3. Chờ khoảng **1 phút**, đến khi cửa sổ in ra dòng báo sẵn sàng. Không đóng cửa sổ này.
4. Mở trình duyệt vào **http://localhost:8765**.
5. **Làm nóng:** gõ `xin chao` rồi bấm **Gửi** một lần. Lần gửi đầu mất khoảng 8 giây, các lần sau chỉ khoảng 1 giây.
   Sau đó tải lại trang (F5) để khung trống.
6. Mở file slide, bấm **Alt+F5** (Trình chiếu ở chế độ Presenter): màn chiếu chỉ hiện slide, màn laptop hiện thêm lời thoại.

## Trong lúc demo (ở slide 12 "Demo trực tiếp")

Gõ **đúng như dưới**, mỗi câu xong thì bấm thêm **dấu cách** để hiện gợi ý. Xong một bước thì tải lại trang (F5) hoặc
xóa hết khung trước khi sang bước sau.

| Bước | Gõ vào khung | Sẽ thấy | Nói gì |
|---|---|---|---|
| 1 | `con yeu qua nguowif hok ` | "nguowif" tự đổi thành **người**. Danh sách 3 câu: "con yêu quá người không", "con yêu qua người không", "con yêu quá người học" | "Gõ Telex sai được tự sửa ngay. Chữ 'qua' mơ hồ nên hệ thống đưa nhiều phương án để em chọn." |
| 2 | `chieuf nay ban co ranhx khong ` | "chieuf" thành **chiều**, "ranhx" thành **rãnh**, nhưng danh sách gợi ý ra đúng "chiều nay bạn có **rảnh** không" | "Bấm sai dấu (x thay vì r) thì từ điển vẫn tìm ra từ đúng theo ngữ cảnh." Bấm vào dòng đó để chọn. |
| 3 | `hom nay troi mua to qua nen e den tre` rồi bấm **Gửi** | Câu đã sửa: "hôm nay trời mưa to quá nên em đến trễ". Câu diễn đạt lại: "Em đã đến trễ vì mưa to quá hôm nay." | "Bấm Gửi thì mô hình sửa cả câu, rồi thêm một câu diễn đạt lại giữ nguyên ý." |
| 4 | `toi nay di an lau ko m` rồi bấm **Gửi** | Phương án 1 chưa có "lẩu", phương án 2 có chữ **lẩu** | "'lau' có thể là lâu, lau, lẩu. Chỗ mơ hồ thì người dùng chọn, hệ thống không đoán bừa." |
| 5 | Bấm biểu tượng **trang giấy** ở góc trên bên trái, gõ 2 dòng: `Hom nay e gui bao cao do an cho thay.` (Enter) `he thong nay sua loi chinh ta cho tin nhan va van ban ` | Mỗi dòng là một câu riêng; gợi ý hiện ngay dưới dòng đang gõ | "Chế độ văn bản giống Word: chỉ sửa chính tả, không có Gửi." |

Có thời gian thêm thì gõ `cam on ban nhieu nha. kcj ` : sau dấu chấm, gợi ý chuyển sang câu mới, và "kcj" ra **"không có gì"**.

## Câu KHÔNG nên dùng khi demo

| Câu | Vì sao |
|---|---|
| `a oi e gui bai tap r a, a xem giup e vs` | Sửa đúng nhưng câu diễn đạt lại không hay |
| `Mình đã chuyễn khoản 200k rồi nha` | Câu diễn đạt lại bị sai nghĩa |
| Câu dài hơn 2 dòng, câu có emoji | Chậm hơn, dễ ra kết quả lạ |

Nếu thầy tự gõ câu khác mà kết quả sai, nói thật: "Đây đúng là phần hạn chế em đã nêu ở slide Kết luận: diễn đạt lại
mới đạt khoảng 35%, viết tắt một chữ cái thì hay mơ hồ."

## Nếu demo lỗi

| Hiện tượng | Cách xử lý |
|---|---|
| Trang không mở được | Kiểm tra cửa sổ PowerShell còn chạy không; chạy lại lệnh ở bước 2 và chờ 1 phút |
| Bấm Gửi chờ lâu | Lần đầu mất khoảng 8 giây là bình thường; chờ thêm |
| Báo lỗi bộ nhớ GPU (CUDA out of memory) | Đóng Streamlit/notebook khác rồi chạy lại server |
| Vẫn không chạy | Bỏ demo, chuyển sang phụ lục: slide "Demo và phân tích lỗi" và "Chế độ văn bản" có ảnh chụp sẵn |

Xong buổi: bấm **Ctrl+C** trong cửa sổ PowerShell để tắt server.
