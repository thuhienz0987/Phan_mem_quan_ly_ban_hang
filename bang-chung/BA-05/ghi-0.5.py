def add(p, t):
    with open(p, 'a', encoding='utf-8') as f:
        f.write(t)
add('bang-chung/BA-05/README.md', '\n## Bản 0.5 (2026-12-04)\n- Đăng nhập tài khoản + mật khẩu thay PIN (CR-011, Proposed). v05.py; bản 0.4 lưu DOC-19-0.4.md, prototype-0.4.html; DOC-04, 05, 18 trước sửa ở truoc-cr011/.\n- Đánh hỏi lại: CA-BR-002, CA-BR-007 (DOC-04); CA-UC-001, 002, 003, TT-UC-001 (DOC-05).\n- Thử: nút mở ca và tạo tài khoản chỉ mở khi đủ độ dài; tên tự viết hoa; 19 màn không tràn ở 320 px; không lỗi console. Sửa lỗi ô tích bị phóng to (có từ 0.3).\n')
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán đổi đăng nhập: quản trị tạo tài khoản, tài khoản viết hoa 4-20 ký tự, mật khẩu từ 6 ký tự, thay PIN. CR-011 Proposed; 6 mục đánh hỏi lại. DOC-19 0.5.\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- 2026-12-04: DOC-19 0.5; CR-009, 010, 011 chờ duyệt.\n')
