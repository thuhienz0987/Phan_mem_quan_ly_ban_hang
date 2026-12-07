import shutil
p = 'tai-lieu/DOC-18-change-request.md'
t = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
assert 'CR-025' not in t
shutil.copy(p, 'bang-chung/BA-05/DOC-18-truoc-cr025.md')
lines = t.split(nl)
i = max(k for k, l in enumerate(lines) if l.startswith('| CR-024 |'))
lines.insert(i + 1, '| CR-025 | 2026-12-07 | Xem bàn nào có khách và tổng quan tình hình quán trên một màn | Sửa | Chủ quán | Proposed |  |  | DON-BRD-003, DON-UC-003, DON-FR-040, DON-FR-041, DON-FR-042, DON-SCR-001, DON-SCR-006 |  |')
t = nl.join(lines)
detail = '''### CR-025 — Xem bàn nào có khách và tổng quan tình hình quán trên một màn

| Trường | Nội dung |
|---|---|
| Đổi gì | (1) Nâng DON-BRD-003 và DON-UC-003 (theo dõi trạng thái bàn) từ Should lên Must, đợt 1; DON-FR-040, 041, 042 theo đó lên Must. (2) Thêm yêu cầu "Tổng quan quán": một màn chỉ xem, hiện cùng lúc 12 bàn (trống hay có khách, giờ vào, thời gian ngồi, tiền các đơn của bàn), đơn chờ pha, đơn chưa thu, ca đang mở và tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết. (3) Màn Bán hàng tô màu bàn đang có khách và ghi số phút. Ghi đơn tại quán cho bàn trống thì bàn tự chuyển Có khách |
| Lý do | Chủ quán nhắn trong chat 2026-12-07: chưa thấy bàn nào đang có khách, cần nắm mọi tình hình trong quán qua hệ thống |
| ID phải đổi | DOC-03: DON-BRD-003 (Should → Must) và một BRD mới cho tổng quan (ID cấp khi áp). DOC-05: DON-UC-003 (rút gọn → đầy đủ, Must) và một UC mới "Xem tổng quan quán" (ID cấp khi áp). DOC-04: có thể thêm BR cho dữ liệu tổng quan. DOC-06: DON-FR-040, 041, 042 → Must (có chi tiết ở mục 3.3); thêm FR cho màn tổng quan. DOC-19: DON-SCR-006 (đã vẽ ở 0.8, ghi "đề xuất nâng Must"), DON-SCR-001 (bàn tô màu, nút Tổng quan) |
| Liên quan | CR-024 (nhiều nhóm ngồi chung bàn) cùng sửa DON-UC-003; nên duyệt cùng nhau. Nguyên liệu sắp hết dùng KHO-UC-005 (Should, đợt 2); chưa có thì ô đó để trống |
| Công, chi phí | Sửa tài liệu khoảng 0,3 ngày (ước lượng); công lập trình chưa ước lượng |
| Rủi ro | Quên đánh dấu khách về thì trạng thái bàn sai; màn tổng quan cần dữ liệu từ nhiều module, dễ làm chậm nếu đợt 1 chưa có kho |
| Trạng thái | Proposed (chờ chủ quán duyệt) |
'''.replace('\n', nl)
mark = '## 4. Lịch sử baseline'
assert t.count(mark) == 1
t = t.replace(mark, detail + nl + mark)
open(p, 'w', encoding='utf-8', newline='').write(t)

def add(p, s):
    open(p, 'a', encoding='utf-8').write(s)
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-07: Chủ quán muốn thấy bàn nào có khách và tổng quan quán; vẽ DON-SCR-006 (DOC-19 0.8); lập CR-025 Proposed.\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- CR-025 Proposed (bàn có khách, tổng quan quán); nên duyệt cùng CR-024.\n')
add('bang-chung/BA-05/README.md', '\n## Màn Tổng quan quán (2026-12-07)\n- v09.py, them-cr025.py. DON-SCR-006: 12 bàn trống / có khách, số phút, tiền; số liệu nhanh; cần chú ý; bấm bàn để ghi thêm đơn hoặc đánh dấu trống. Màn Bán hàng tô màu bàn có khách. Ưu tiên đang Should, đề xuất Must (CR-025).\n- Thử: đánh dấu trống giảm số bàn; thu tiền ở bàn trống thì bàn thành có khách; 24 màn không tràn ở 390 px; không lỗi console. Dữ liệu bàn là dữ liệu giả.\n')
