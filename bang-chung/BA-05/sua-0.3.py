# Nối v03.py vào sinh-doc19.py và sửa phần chữ của DOC-19 lên 0.3. Chạy một lần.
import shutil, re, glob
shutil.copy('tai-lieu/DOC-19-prototype.md', 'bang-chung/BA-05/DOC-19-0.2.md')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/prototype-0.2.html')
p = 'bang-chung/BA-05/sinh-doc19.py'
shutil.copy(p, 'bang-chung/BA-05/sinh-doc19-0.2.py')
s = open(p, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

# lựa chọn dạng ô thay cho danh sách thả
a = s.index('def sel(l, *o):'); b = s.index('\n', a)
s = s[:a] + '''def sel(l, *o): return f'<fieldset><legend>{l}</legend><span class="boxes">' + ''.join(f'<label class="box"><input type="radio" name="{l}" value="{x}"{" checked" if k == 0 else ""}><span>{x}</span></label>' for k, x in enumerate(o)) + '</span></fieldset>\'''' + s[b:]
s = s.replace("'<select><option>(chọn)</option><option>Đổ vỡ</option></select>'", """'<span class="boxes"><label class="box"><input type="checkbox"><span>Đổ vỡ</span></label><label class="box"><input type="checkbox"><span>Hết hạn</span></label></span>'""")

# thay phần dựng HTML cũ bằng v03.py
a = s.index('IDS = [s['); n0 = s.index('NHOM = [', a); n1 = s.index('# ---------- HTML', n0)
nhom = s[n0:n1]
c = s.index('# ---------- bảng phủ')
s = s[:a] + nhom + "exec(open('bang-chung/BA-05/v03.py', encoding='utf-8').read())\n\n" + s[c:]

rep("for s in S if s['i'] != 'DON-SCR-002'", "for s in S if s['i'] not in ('DON-SCR-002', 'DON-SCR-004')")
rep("'0.2', '2026-12-04', 'Draft', 'BA-05'", "'0.3', '2026-12-04', 'Draft', 'BA-05'")
rep("'Dùng được trên mọi cỡ màn hình; màn rộng có menu bên trái, màn hẹp có nút Menu; thu tiền là hộp nổi'",
    "'Mọi cỡ màn hình; bố cục dày thông tin; lựa chọn là ô tô nổi; thao tác phụ là hộp nổi trên cùng màn hình; xem cách pha chia hai khung'")
rep("DON-SCR-002 là hộp nổi trên DON-SCR-001; đóng bằng Quay lại, phím Esc hoặc bấm ra ngoài.\\n",
    "Yêu cầu của chủ quán (chat 2026-12-04): hạn chế chuyển màn, dùng hộp nổi trên cùng màn hình (đóng bằng nút Đóng, phím Esc hoặc bấm ra ngoài); giao diện gọn, nhiều thông tin; lựa chọn là ô bấm có tô nổi; mỗi dòng món chọn riêng đường, đá, topping theo cấu hình của quản trị; xem cách pha hai khung trái phải (từ 600 px trở xuống thì xếp trên dưới); ảnh món tải lên lưu dưới 1 MB (CR-010).\\n")
rep("'Có cần hiện hàng chờ pha ngay trên màn Bán hàng không?', 'DON-SCR-001, DON-SCR-003', 'Có', 'Chủ quán', 'Trước khi chốt', '', ''",
    "'Có cần hiện hàng chờ pha ngay trên màn Bán hàng không?', 'DON-SCR-001, DON-SCR-003', 'Có', 'Chủ quán', 'Trước khi chốt', 'Bản 0.3 để nút Chờ pha mở hộp nổi, theo yêu cầu hạn chế đổi tab', ''")
rep("'CA-SCR-001, CA-SCR-002, TT-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', '']",
    "'CA-SCR-001, CA-SCR-002, TT-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', ''],\n    [6, 'Ảnh món lớn hơn 1 MB: tự thu nhỏ (đề xuất) hay từ chối? Mỗi món mấy ảnh (đề xuất 1)?', 'MENU-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', '']")
open(p, 'w', encoding='utf-8').write(s)

# CR-010
f = glob.glob('tai-lieu/DOC-18*.md')[0]
t = open(f, 'rb').read().decode('utf-8')
assert 'CR-010' not in t
nl = '\r\n' if '\r\n' in t else '\n'
L = t.split(nl)
i = next(k for k, l in enumerate(L) if re.match(r'\| *CR-009 +\|', l))
L.insert(i + 1, '| CR-010 | 2026-12-04 | Thêm yêu cầu ảnh món, lưu dưới 1 MB | Thêm | Chủ quán | Proposed | | | MENU-BRD-001 | |')
i = next(k for k, l in enumerate(L) if l.startswith('## 4. Lịch sử'))
L[i:i] = ['### CR-010 — Thêm yêu cầu ảnh món, lưu dưới 1 MB', '', '| Trường | Nội dung |', '|---|---|',
    '| Đổi gì | Thêm một BRD module MENU (ID cấp khi áp): món có ảnh do người có quyền tải lên; file lưu nhỏ hơn 1 MB (đề xuất: ảnh lớn hơn tự thu nhỏ) |',
    '| Lý do | Chủ quán yêu cầu trong chat 2026-12-04 |',
    '| Ảnh hưởng | DOC-03 mục 6; DOC-04, DOC-05 (MENU-UC-001) cần thêm quy tắc và bước; DOC-19 0.3 đã vẽ; DOC-06 chưa viết |',
    '| Công, chi phí | Thêm lưu trữ và thu nhỏ ảnh (chưa ước lượng); 0đ tiền ngoài |',
    '| Trạng thái | Proposed, chờ duyệt |', '', '']
open(f, 'wb').write(nl.join(L).encode('utf-8'))
print('xong')
