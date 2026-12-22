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

Mở Claude ngay tại thư mục gốc của repo và chọn tin tưởng thư mục khi được hỏi. Plugin chỉ tự nạp khi có đủ hai điều kiện này. Gõ `/plugin` để kiểm tra, trong danh sách phải có `qua-tang`.

## Các lệnh

| Lệnh | Việc làm |
|---|---|
| `/qua-tang:y-tuong-moi <ý tưởng>` | Hỏi rõ cảm xúc, phác thảo để chốt hướng, rồi dựng món quà |
| `/qua-tang:hoan-thien <số hoặc tên quà>` | Rà lại món quà, xác nhận chi tiết, cập nhật ghi chú và danh sách |

Không cần nhớ lệnh: cứ mô tả ý tưởng bằng lời, Claude vẫn theo quy tắc trong `CLAUDE.md`.

## Cấu trúc

```
1836/
├── README.md
├── CLAUDE.md                  # quy tắc, Claude tự đọc mỗi phiên
├── .claude/skills/qua-tang/   # plugin chứa hai lệnh ở trên
└── gifts-for-her/
    ├── README.md              # danh sách quà và trạng thái
    ├── 001-ten-y-tuong/
    │   ├── index.html
    │   ├── assets/            # ảnh, nhạc, font riêng (nếu có)
    │   └── NOTES.md
    └── shared/                # chỉ tạo khi từ 2 món quà dùng chung
```

## Sửa quy tắc

- Quy tắc chung: sửa `CLAUDE.md`.
- Các bước của từng lệnh: sửa `SKILL.md` trong `.claude/skills/qua-tang/skills/`, rồi gõ `/reload-plugins` hoặc mở phiên mới.

Commit và push để các máy khác nhận được khi `git pull`.
