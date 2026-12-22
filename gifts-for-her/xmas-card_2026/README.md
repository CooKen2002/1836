# xmas-card_2026

- Trạng thái: đang làm
- Ngày tặng: chưa có

## Ý tưởng
Ngôi nhà trong tuyết với bốn ô cửa sổ tối. Người nhận chạm từng ô để thắp đèn và đọc một lời nhắn, mỗi ô gọi một biệt danh. Đủ bốn ô thì cửa mở ra một lá thư. Cảm xúc chính: ấm áp, như được về nhà.

## Nền tảng và công nghệ
- Web, ưu tiên màn hình điện thoại.
- Một file HTML/CSS/JS thuần, không framework, không server.
- Nhạc: SoundCloud Widget, bài https://soundcloud.com/tranhuuthengoc/giang-sinh-nay-to-chi-mong-co-cau
- Python (thư viện chuẩn) để ghép nội dung riêng tư vào thiệp.

## Cách triển khai
- Phát triển tiếp từ bản thiệp thắp đèn đã làm trước đó.
- `index.html` (trên git): giao diện và logic, nội dung chỉ là chỗ trống như `{ten_nguoi_nhan}`, `{ten_nguoi_tang}`, `{xung_ho}`.
- `build.py` (trên git): ghép `index.html` với nội dung trong `private/`, xuất ra một file HTML hoàn chỉnh cũng trong `private/`.
- `private/` (git bỏ qua): `info.js` (nội dung hiện trên thiệp), `info.md` (ghi chú), `thiep.html` (bản hoàn chỉnh để gửi). Sửa `info.js` xong thì chạy `python build.py`.
- Thiệp cần được đưa lên web (có link https) và có mạng để phát nhạc.

## Logic
1. Mở trang: nhà tối, tuyết rơi, gợi ý chạm vào ô cửa.
2. Chạm một ô: đèn sáng, hiện biệt danh và lời nhắn, cập nhật số ô còn lại. Chạm lại ô đã sáng thì đọc lại lời nhắn.
3. Nhạc: tự phát sau khi mở trang 1 giây (hoặc ngay khi SoundCloud tải xong nếu lâu hơn), lặp liên tục. Trình duyệt chặn tự phát thì lần chạm đầu tiên ở bất cứ đâu trên thiệp sẽ bật nhạc, hoặc bấm nút phát trên thanh nhạc. Không tải được nhạc thì thiệp vẫn chạy bình thường.
4. Đủ bốn ô: cây thông lên đèn, cửa mở được.
5. Chạm cửa: hiện lá thư, có nút gấp lại.
6. Không lưu trạng thái: tải lại trang thì bắt đầu từ đầu.

## Việc cần làm
- [x] Đưa bản thiệp cũ vào `index.html`, thay nội dung bằng chỗ trống
- [x] Thêm biệt danh cho từng ô cửa
- [x] Thêm thanh nhạc SoundCloud, thử nhúng
- [x] Viết `build.py`
- [x] Kiểm tra trên cỡ màn hình điện thoại và máy tính (giả lập)
- [ ] Thử cả thiệp và nhạc trên điện thoại thật, sau khi có link https

## Nhật ký thực thi
- 2026-12-22: dựng `index.html` và `build.py`. Đã chạy thử bằng Chromium ở 360x640, 390x844 và 1280x800: thắp đèn, mở thư, gấp thư đều chạy, không lỗi JS; thiếu `info.js` hoặc mất mạng thì thiệp vẫn chạy. Bài SoundCloud nhúng và phát được bằng lệnh khi thử riêng. Chưa thử nhạc trong thiệp hoàn chỉnh và trên điện thoại thật.
- 2026-12-22: sửa lỗi thanh nhạc tự ẩn khi SoundCloud phản hồi chậm quá 15 giây; chưa sẵn sàng lúc chạm thì tải lại thanh nhạc ở chế độ tự phát (nhánh này chưa thử với SoundCloud thật). Đã thử cả thiệp trong trình duyệt máy tính: chạm ô cửa đầu tiên thì nhạc chạy.
- 2026-12-22: nhạc tự phát sau 1 giây và lặp liên tục. Đã thử với SoundCloud thật trong trình duyệt của app Claude. Trường hợp trình duyệt chặn tự phát mới thử với SoundCloud giả lập.
