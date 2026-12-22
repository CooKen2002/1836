# 1836

Nơi biến những ý tưởng nhỏ thành món quà cụ thể: trang web nhỏ, thiệp tương tác, công cụ vui, mini game. Repo có sẵn quy tắc và workflow cho Claude Code, clone về máy nào cũng dùng được như nhau.

Danh sách quà nằm ở [gifts-for-her/README.md](gifts-for-her/README.md).

## Dùng trên máy mới

Cần có Git và [Claude Code](https://code.claude.com/docs/en/overview).

```bash
git clone https://github.com/CooKen2002/1836.git
cd 1836
claude
```

Mở Claude ngay tại thư mục gốc của repo và chọn tin tưởng thư mục khi được hỏi. Gõ `/` để kiểm tra, trong danh sách phải có `idea`, `execute` và `deploy`.

## Quy trình

| Bước | Lệnh | Việc làm |
|---|---|---|
| 1 | `/idea <tên-tiếng-anh> <mã số>` | Phỏng vấn qua ba phase trong plan mode, viết kế hoạch vào README của folder |
| 2 | `/execute <tên folder> [prompt]` | Viết code theo kế hoạch, hoặc đúng phạm vi của prompt |
| 3 | `/deploy <tên folder>` | Đưa ra các cách deploy đơn giản để chọn |

Ví dụ:

```
/idea christmas-card 2026
/execute christmas-card_2026
/execute christmas-card_2026 đổi nền sang màu xanh đậm
/deploy christmas-card_2026
```

Ba phase của `/idea`:

1. **Món quà:** nền tảng, tên và cách xưng hô, ý tưởng cụ thể.
2. **Cách làm:** công nghệ, cách triển khai đơn giản nhất, logic code nếu có.
3. **Làm rõ:** hỏi thêm nếu còn điểm mơ hồ.

Khi món quà đã ổn hoặc đã tặng, `/qua-tang:hoan-thien <tên folder>` rà lại và cập nhật trạng thái.

## Riêng tư và git

- Tên và cách xưng hô chỉ nằm trong `private/` của từng món quà. Git bỏ qua thư mục này, nên khi đổi máy cần tự chép sang.
- Mỗi ý tưởng có nhánh riêng `idea/<tên folder>`.
- Claude chỉ commit, push, merge khi được chấp thuận. Commit viết bằng tiếng Anh, không có dòng co-author.

## Cấu trúc

```
1836/
├── README.md
├── CLAUDE.md                    # quy tắc, Claude tự đọc mỗi phiên
├── .claude/
│   ├── settings.json            # tắt dòng co-author trong commit
│   └── skills/                  # idea, execute, deploy, qua-tang
└── gifts-for-her/
    ├── README.md                # danh sách quà và trạng thái
    ├── christmas-card_2026/     # ví dụ
    │   ├── README.md            # kế hoạch, trạng thái, nhật ký thực thi
    │   ├── index.html
    │   ├── assets/              # ảnh, nhạc, font riêng (nếu có)
    │   └── private/             # tên, cách xưng hô, không lên git
    └── shared/                  # chỉ tạo khi từ 2 món quà dùng chung
```

## Sửa quy tắc

- Quy tắc chung: sửa `CLAUDE.md`.
- Các bước của từng lệnh: sửa `SKILL.md` tương ứng trong `.claude/skills/`, rồi mở phiên mới.

Commit và push để các máy khác nhận được khi `git pull`.
