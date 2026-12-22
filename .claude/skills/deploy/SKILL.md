---
name: deploy
description: Đưa ra các cách deploy đơn giản cho một món quà. Dùng khi Ken gọi /deploy hoặc hỏi cách gửi món quà đi.
argument-hint: "<tên folder>"
---

Folder: $ARGUMENTS

Lệnh này chỉ đưa ra lựa chọn. Không tự deploy khi Ken chưa chọn.

1. Thiếu tên folder hoặc không thấy folder thì hỏi Ken. Đọc `README.md` và code để biết nền tảng. Chưa có code thì gợi ý `/execute`.
2. Nêu những gì còn thiếu trước khi gửi: chỗ trống `{trong ngoặc nhọn}`, đường dẫn hỏng, việc chưa xong.
3. Đưa ra 2-3 cách đơn giản nhất và đề xuất một cách. Tra tài liệu hiện hành trước khi nêu giá hoặc giới hạn miễn phí. Gợi ý theo nền tảng:
   - **Web:** gửi thẳng file, kéo thả folder lên Netlify Drop, Cloudflare Pages, GitHub Pages.
   - **Android:** gửi file APK, hoặc làm web thêm vào màn hình chính.
   - **iOS:** web thêm vào màn hình chính, hoặc TestFlight (cần tài khoản Apple Developer).
4. Với mỗi cách, nêu các bước, chi phí, và **ai xem được tên và cách xưng hô**:
   - Deploy từ git (như GitHub Pages) sẽ không có `private/`, nên trang chỉ hiện chỗ trống. Không commit `private/` để chữa việc này.
   - Kéo thả folder từ máy thì có `private/`, nhưng ai có link đều xem được.
5. Ken chọn cách nào thì hướng dẫn hoặc làm theo cách đó. Sau khi xong, ghi cách deploy vào `README.md` của folder. Không ghi link nếu trang chứa thông tin cá nhân.
