"""Ghép index.html với private/info.js thành một file để gửi: private/thiep.html"""
from pathlib import Path

here = Path(__file__).resolve().parent
tag = '<script src="private/info.js"></script>'
html = (here / "index.html").read_text(encoding="utf-8")
info = here / "private" / "info.js"

if not info.exists():
    raise SystemExit("Chưa có private/info.js nên chưa ghép được.")
if html.count(tag) != 1:
    raise SystemExit("Không tìm thấy thẻ nạp info.js trong index.html.")

content = info.read_text(encoding="utf-8").replace("</script", "<\\/script")
out = here / "private" / "thiep.html"
out.write_text(html.replace(tag, f"<script>\n{content}</script>"), encoding="utf-8")
print(f"Xong: {out}")
