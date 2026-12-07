import glob, re
f = glob.glob('tai-lieu/DOC-18*.md')[0]
t = open(f, 'rb').read().decode('utf-8')
assert 'CR-009' not in t
nl = '\r\n' if '\r\n' in t else '\n'
L = t.split(nl)
i = next(k for k, l in enumerate(L) if re.match(r'\| *CR-008 +\|', l))
L.insert(i + 1, '| CR-009 | 2026-12-04 | Thêm ràng buộc: giao diện co giãn theo mọi cỡ màn hình | Thêm | Chủ quán | Proposed | | | C-007 | |')
i = next(k for k, l in enumerate(L) if l.startswith('## 4. Lịch sử'))
L[i:i] = [
    '### CR-009 — Thêm ràng buộc giao diện co giãn theo mọi cỡ màn hình', '',
    '| Trường | Nội dung |', '|---|---|',
    '| Đổi gì | Thêm một ràng buộc ở DOC-03 mục 8 (ID cấp khi áp): giao diện dùng được trên mọi cỡ màn hình. Khoảng thử đề xuất: rộng 320 px đến 1920 px |',
    '| Lý do | Chủ quán yêu cầu trong chat 2026-12-04 |',
    '| Ảnh hưởng | DOC-03 mục 8 (1.3 → 1.4); C-007 giữ nguyên; DOC-19 0.2 đã vẽ theo; DOC-06 và kiểm thử chưa viết |',
    '| Công, chi phí | Thêm công thử giao diện ở nhiều cỡ (chưa ước lượng); 0đ tiền ngoài |',
    '| Trạng thái | Proposed, chờ duyệt |', '', '']
open(f, 'wb').write(nl.join(L).encode('utf-8'))
print('xong')
