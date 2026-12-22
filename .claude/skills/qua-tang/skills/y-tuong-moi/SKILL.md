---
name: y-tuong-moi
description: Bắt đầu một món quà mới từ ý tưởng ngắn. Dùng khi Ken nêu ý tưởng quà, thiệp, trang web nhỏ hay mini game để tặng người yêu.
argument-hint: "<ý tưởng>"
---

Ý tưởng: $ARGUMENTS

Nếu chưa có ý tưởng, hỏi Ken muốn làm gì. Theo các quy tắc trong `CLAUDE.md`.

1. **Làm rõ.** Hỏi 1-2 câu còn thiếu quan trọng nhất, ưu tiên cảm xúc hoặc thông điệp, sau đó là chi tiết cá nhân và hình thức. Bỏ qua điều Ken đã nói. Dừng lại chờ trả lời.
2. **Phác thảo.** Tả trong một đoạn: người nhận thấy gì, làm gì, khoảnh khắc đáng nhớ là gì. Gợi ý thêm 1-2 chi tiết cá nhân hóa. Dừng lại chờ Ken chốt.
3. **Dựng.** Tạo `gifts-for-her/NNN-ten-ngan-khong-dau/`, NNN là số lớn nhất hiện có cộng 1.
   - Mặc định là một `index.html` tự chạy, CSS và JS nằm trong file, xem tốt trên điện thoại.
   - Gom lời nhắn, tên, ngày tháng vào một khối ở đầu script để Ken dễ sửa.
   - Thông tin chưa biết để `{trong ngoặc nhọn}`, không bịa.
   - Tạo `NOTES.md` gồm ý tưởng ban đầu, trạng thái `đang làm`, ngày tặng.
   - Thêm một dòng vào bảng trong `gifts-for-her/README.md`.
4. **Kiểm tra.** Mở thử nếu có trình duyệt. Nếu không mở được thì nói rõ là chưa xem thử.
5. **Báo lại.** Nêu cách mở, những chỗ còn trống và điều Ken cần xác nhận.
