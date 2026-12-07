def add(p, t):
    with open(p, 'a', encoding='utf-8') as f:
        f.write(t)
add('bang-chung/BA-05/README.md', '\n## Bản 0.3 (2026-12-04)\n- Theo chat: ô chọn tô nổi, hộp chọn riêng từng món (DON-SCR-004), cấu hình tuỳ chọn theo món, hộp nổi, hàng chờ và cách pha hai khung, ảnh món. v03.py, sua-0.3.py; bản 0.2 lưu DOC-19-0.2.md, prototype-0.2.html.\n- Thử: thêm 2 món với lựa chọn khác nhau ra 60.000đ, mở lại dòng giữ đúng lựa chọn; ảnh 16,06 MB lưu thành 0,80 MB; file hỏng báo lỗi; 19 màn không tràn ngang ở 320, 768, 1024 px; không lỗi console.\n- Chưa thử: 1920 px, máy thật, thêm / bỏ nhóm tuỳ chọn bằng tay. Ảnh chỉ giữ trong trình duyệt, tải lại là mất.\n')
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán yêu cầu giao diện gọn, ô chọn tô nổi, tuỳ chọn riêng từng món do quản trị cấu hình, hộp nổi thay đổi tab, cách pha hai khung, ảnh món dưới 1 MB. DOC-19 0.3, CR-010 (Proposed).\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- 2026-12-04: DOC-19 0.3 (19 màn); CR-009, CR-010 chờ duyệt.\n')
