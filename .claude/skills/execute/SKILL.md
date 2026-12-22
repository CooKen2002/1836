---
name: execute
description: Viết code cho một món quà đã có kế hoạch, đúng phạm vi Ken yêu cầu. Chỉ dùng khi Ken gọi /execute hoặc ra lệnh triển khai rõ ràng.
argument-hint: "<tên folder> [prompt]"
---

Đầu vào: $ARGUMENTS

Từ đầu tiên là tên folder trong `gifts-for-her/`, phần còn lại là prompt.

## Kiểm tra trước

1. Thiếu tên folder, không thấy folder hoặc folder chưa có `README.md` thì dừng lại hỏi Ken. Chưa có kế hoạch thì gợi ý `/idea`.
2. Đọc `README.md` của folder, gồm cả mục "Nhật ký thực thi".
3. Làm trên nhánh `idea/<tên folder>`. Đang ở nhánh khác thì chuyển sang. Nhánh không còn, hoặc còn thay đổi chưa commit, thì hỏi Ken.

## Xác định phạm vi

- **Có prompt:** chỉ làm đúng phạm vi của prompt. Thấy việc khác nên làm thì ghi lại để báo Ken, không tự làm.
- **Prompt mơ hồ, hoặc trái quy tắc trong `CLAUDE.md`:** hỏi lại cho rõ trước khi sửa file.
- **Không có prompt, nhật ký còn trống và chưa có code:** đây là folder mới xong `/idea`. Triển khai theo mục "Việc cần làm".
- **Không có prompt nhưng đã có nhật ký hoặc code:** dừng lại, tóm tắt những gì đã làm và hỏi Ken muốn làm gì tiếp.

## Triển khai

1. Viết code trong đúng folder của món quà.
2. Tên và cách xưng hô chỉ nằm trong `private/`. Code đọc từ đó, và hiện chỗ trống `{trong ngoặc nhọn}` khi không có file. Với trang web, dùng `private/info.js` nạp bằng thẻ `<script>` để mở trực tiếp vẫn chạy.
3. Phiên mới có thể không có `private/` vì git bỏ qua thư mục này. Khi đó hỏi lại Ken, không đoán.
4. Chạy thử. Không chạy được thì nói rõ là chưa kiểm tra.

## Kết thúc

1. Đánh dấu việc đã xong trong "Việc cần làm", thêm một dòng vào "Nhật ký thực thi" gồm ngày, việc đã làm và kết quả kiểm tra.
2. Trạng thái trong hai file README là `đang làm`.
3. Báo Ken: đã làm gì, cách mở, điều cần xác nhận, nội dung commit dự kiến. Chỉ commit, push hoặc merge khi Ken chấp thuận.
