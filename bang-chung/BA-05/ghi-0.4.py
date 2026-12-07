def add(p, t):
    with open(p, 'a', encoding='utf-8') as f:
        f.write(t)
add('bang-chung/BA-05/README.md', '\n## Bản 0.4 (2026-12-04)\n- Ô chọn lý do + ô Khác, nút mở khi đủ; danh sách theo CA-SCR-005 (theo CA-BR-005, không thêm quy tắc). v04.py; bản 0.3 lưu DOC-19-0.3.md, prototype-0.3.html.\n- Thử: làm lại (Khác chưa nhập thì nút mờ), lệch quỹ, tặng (thiếu lý do không thêm được), thêm lý do mới hiện ở màn ghi chi, trả sau; 19 màn không tràn ở 320 px; không lỗi console. Chưa bấm thử huỷ đơn, tiền đầu ca, đối soát, thiếu nguyên liệu.\n')
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán yêu cầu lý do chọn bằng ô, trường hợp khác thì nhập, nút linh động. DOC-19 0.4.\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- 2026-12-04: DOC-19 0.4 (ô chọn lý do).\n')
