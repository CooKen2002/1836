---
name: idea
description: Phỏng vấn Ken và lập kế hoạch cho một món quà mới, chưa viết code. Dùng khi Ken gọi /idea hoặc nêu ý tưởng quà mới.
argument-hint: "<tên-tiếng-anh> <mã số>"
---

Đầu vào: $ARGUMENTS

Lệnh này chỉ tạo kế hoạch, không viết code món quà. Theo quy tắc riêng tư và git trong `CLAUDE.md`.

## Chuẩn bị

1. Chốt tên folder `<tên-tiếng-anh>_<mã số>`, ví dụ `christmas-card_2026`. Tên viết thường, nối bằng gạch ngang. Mã số là năm (`2026`) hoặc ngày tháng năm (`24122026`). Thiếu tên hoặc mã số thì gợi ý một phương án và hỏi Ken. Tên folder không được chứa tên người.
2. Folder hoặc nhánh đã tồn tại thì dừng lại hỏi Ken.
3. Còn thay đổi chưa commit thì hỏi Ken trước khi chuyển nhánh. Sau đó tạo nhánh `idea/<tên folder>` từ bản mới nhất của nhánh mặc định trên GitHub.
4. Vào plan mode. Phiên không có plan mode thì vẫn phỏng vấn như dưới đây và không tạo file nào cho đến khi Ken duyệt kế hoạch.

## Phỏng vấn

Hỏi lần lượt từng phase, chờ Ken trả lời rồi mới sang phase sau. Bỏ qua điều Ken đã nói.

**Phase 1: Món quà**
- Nền tảng: web, app iOS, app Android, hay hình thức khác.
- Tên người tặng, tên người nhận và cách xưng hô.
- Ý tưởng cụ thể. Gợi ý 2-3 ý tưởng kèm cảm xúc mỗi ý tưởng mang lại, hoặc để Ken tự nhập.

**Phase 2: Cách làm**
- Công nghệ: đề xuất một phương án và lý do ngắn.
- Cách triển khai: chọn cách đơn giản và dễ nhất đáp ứng được ý tưởng.
- Logic code, nếu có: các màn hình, trạng thái, luồng tương tác.

**Phase 3: Làm rõ**
- Hỏi thêm những điểm còn mơ hồ. Đã rõ hết thì bỏ qua phase này.

## Chốt kế hoạch

1. Trình bày kế hoạch và chờ Ken duyệt.
2. Sau khi duyệt, thoát plan mode và tạo `gifts-for-her/<tên folder>/README.md` theo mẫu dưới.
3. Lưu tên và cách xưng hô vào `gifts-for-her/<tên folder>/private/info.md`. Chạy `git check-ignore` để chắc chắn git bỏ qua file này.
4. Thêm một dòng vào `gifts-for-her/README.md`, trạng thái `đã lên kế hoạch`.
5. Cho Ken xem các file và nội dung commit dự kiến. Chỉ commit, push khi Ken ra lệnh.
6. Nhắc bước tiếp theo: `/execute <tên folder>`.

## Mẫu README.md

```markdown
# <tên folder>

- Trạng thái: đã lên kế hoạch
- Ngày tặng: chưa có

## Ý tưởng
## Nền tảng và công nghệ
## Cách triển khai
## Logic
## Việc cần làm
- [ ] ...

## Nhật ký thực thi
Chưa có.
```

README này nằm trên git: dùng `{ten_nguoi_nhan}`, `{ten_nguoi_tang}`, `{xung_ho}` thay cho thông tin thật.
