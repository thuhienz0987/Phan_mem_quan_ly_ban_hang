p = 'tai-lieu/DOC-18-change-request.md'
t = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
assert 'CR-012' not in t
lines = t.split(nl)
i = max(k for k, l in enumerate(lines) if l.startswith('| CR-011 |'))
lines.insert(i + 1, '| CR-012 | 2026-12-04 | Bổ sung theo trả lời DOC-19 câu 5–8 (tài khoản, ngưỡng chi, ảnh món) | Thêm | Chủ quán | Proposed |  |  | CA-BR-008, MENU-BR-008, MENU-BRD-007, CA-UC-001, CA-UC-003, TT-UC-001, MENU-UC-001 |  |')
t = nl.join(lines)
detail = '''### CR-012 — Bổ sung theo trả lời DOC-19 câu 5–8

| Trường | Nội dung |
|---|---|
| Đổi gì | (a) Tên tài khoản chỉ gồm chữ không dấu và số, không khoảng trắng; mật khẩu tối đa 50 ký tự (gồm mốc); sai 5 lần thì khoá; ô mật khẩu có nút con mắt để xem hoặc ẩn. (b) Nhân viên tự đổi được mật khẩu, không bắt đổi ở lần đăng nhập đầu. (c) Chủ quán cấu hình ngưỡng nhân viên được tự chi, mặc định 10.000.000đ. (d) Mỗi món tối đa 4 ảnh, ảnh lớn tự thu nhỏ, mỗi ảnh dưới 1 MB |
| Lý do | Chủ quán trả lời DOC-19 mục 7, câu 5–8 (2026-12-04) |
| Ảnh hưởng | CA-BR-008, MENU-BR-008, MENU-BRD-007, CA-UC-001, CA-UC-003, TT-UC-001, MENU-UC-001 (đang ok, sửa khi áp); cần thêm quy tắc và bước cho đổi mật khẩu, cấu hình ngưỡng chi; DOC-19 vẽ thêm đổi mật khẩu, cấu hình ngưỡng, nút con mắt, 4 ảnh |
| Còn thiếu | Khoá do sai 5 lần được mở thế nào (đề xuất: tự mở sau 15 phút, quản trị mở sớm được; để tài khoản chủ quán không bị khoá hẳn). Ngưỡng 10.000.000đ tính theo mỗi khoản (đề xuất) hay cộng dồn mỗi ca |
| Công, chi phí | Chưa ước lượng; 0đ tiền ngoài |
| Trạng thái | Proposed |
'''.replace('\n', nl)
mark = '## 4. Lịch sử baseline'
assert t.count(mark) == 1
t = t.replace(mark, detail + nl + mark)
open(p, 'w', encoding='utf-8', newline='').write(t)

def add(p, s):
    open(p, 'a', encoding='utf-8').write(s)
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán trả lời và ok DOC-19 câu 2–8; câu 1 chưa ok. Lập CR-012 (Proposed) cho câu 5–8.\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- CR-012 Proposed. DOC-19.md đã sửa tay: không chạy sinh-doc19.py trước khi chép mục 7 vào script.\n')
add('bang-chung/BA-05/README.md', '\n## Rà trả lời của chủ quán (2026-12-04)\n- Câu 2–8 ok; câu 1, ý chính 1–4, 19 dòng màn hình, cổng chốt còn trống. Bản đã trả lời: DOC-19-chu-quan-tra-loi.md. CR-012 Proposed (them-cr012.py). Prototype chưa vẽ theo câu 5–8.\n')
