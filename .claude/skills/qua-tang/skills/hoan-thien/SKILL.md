---
name: hoan-thien
description: Rà lại và chốt một món quà đang làm. Dùng khi Ken nói món quà đã ổn, muốn hoàn thiện, hoặc đã tặng.
argument-hint: "<tên folder>"
---

Món quà: $ARGUMENTS

Nếu không ghi rõ, chọn món đang làm trong `gifts-for-her/README.md`. Có nhiều món thì hỏi Ken.

1. Tìm chỗ còn `{trong ngoặc nhọn}`, đường dẫn hỏng, file nằm ngoài thư mục món quà, và lỗi chính tả.
2. Liệt kê tên, ngày, ảnh, kỷ niệm đang dùng để Ken xác nhận. Dừng lại chờ. Chưa xác nhận thì chưa ghi là xong.
3. Cập nhật trạng thái (`xong` hoặc `đã tặng`) và ngày tặng nếu có, trong `README.md` của món quà và `gifts-for-her/README.md`.
4. Theo quy tắc riêng tư và git trong `CLAUDE.md`. Chỉ commit, push hoặc merge khi Ken chấp thuận.
