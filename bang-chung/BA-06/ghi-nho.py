import re
def add(p, s):
    open(p, 'a', encoding='utf-8').write(s)
p = 'ghi-chu/nhanh/BA/dang-lam.md'
t = open(p, encoding='utf-8', newline='').read()
def f(m):
    c = m[0].split('|')
    c[3] = ' xong '
    c[6] = ' Opus; tai-lieu/DOC-06-srs.md 0.1; bằng chứng: bang-chung/BA-06/; chờ duyệt, 13 câu hỏi ở mục 7 '
    return '|'.join(c)
t, n = re.subn(r'(?m)^\| BA-06 \|[^\r\n]*', f, t)
assert n == 1
open(p, 'w', encoding='utf-8', newline='').write(t)
add('ghi-chu/chung/no-tai-lieu.md', '- DOC-06 mục 8 phê duyệt / baseline: chế độ mvp (mục 1.1, 2, 4 viết gọn)\n')
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-05: BA-06 viết xong DOC-06 0.1 (193 FR, 16 NFR), chờ duyệt; 13 câu hỏi, câu 1–5 do tài liệu trước mâu thuẫn / thiếu.\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- 2026-12-05: DOC-06 0.1 chờ duyệt. Câu 1–5 mục 7 trả lời xong thì mở CR (từ CR-013).\n')
add('bang-chung/BA-06/README.md', '\n## Phiên chính\n- Đã thêm dòng nợ tài liệu, nhật ký, tóm tắt, bảng việc (ghi-nho.py). Kiểm lại truy-vet: 3 lỗi có từ trước. Phiên chính không đọc toàn văn 193 FR.\n')
