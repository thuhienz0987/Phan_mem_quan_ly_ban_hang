# BA-06 bước 12: áp CR-026 vào DOC-03, DOC-04, DOC-05, DOC-06 và ghi Approved ở DOC-18.
# Đọc bản sao lưu ở bang-chung/BA-06/12-truoc/, ghi ra tai-lieu/ (chạy lại được nhiều lần).
import re, os

GOC = os.path.dirname(os.path.abspath(__file__))
TRUOC = os.path.join(GOC, '12-truoc')
TL = os.path.join(GOC, '..', '..', 'tai-lieu')
LY = 'CR-026'


def doc(ten):
    with open(os.path.join(TRUOC, ten), encoding='utf-8', newline='') as f:
        return f.read()


def ghi(ten, s):
    with open(os.path.join(TL, ten), 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def rep(s, cu, moi, n=1):
    c = s.count(cu)
    assert c == n, f'{c} lần (cần {n}): {cu[:90]!r}'
    return s.replace(cu, moi)


def vung(lines, bat_dau, ket_thuc):
    a = 0
    if bat_dau:
        a = next(i for i, l in enumerate(lines) if l.startswith(bat_dau))
    b = len(lines)
    if ket_thuc:
        b = next(i for i in range(a + 1, len(lines)) if lines[i].startswith(ket_thuc))
    return a, b


def dong(s, rid, fn, bat_dau=None, ket_thuc=None):
    """Sửa một dòng bảng bắt đầu bằng | rid |; fn nhận list ô (đã strip), trả list ô."""
    nl = '\r\n' if '\r\n' in s else '\n'
    lines = s.split(nl)
    a, b = vung(lines, bat_dau, ket_thuc)
    hit = [i for i in range(a, b) if re.match(r'\|\s*' + re.escape(rid) + r'\s*\|', lines[i])]
    assert len(hit) == 1, f'{rid}: {len(hit)} dòng'
    i = hit[0]
    o = [c.strip() for c in lines[i].split('|')[1:-1]]
    o = fn(o)
    lines[i] = '| ' + ' | '.join(o) + ' |'
    return nl.join(lines)


def chen_sau(s, rid, dong_moi, bat_dau=None, ket_thuc=None):
    nl = '\r\n' if '\r\n' in s else '\n'
    lines = s.split(nl)
    a, b = vung(lines, bat_dau, ket_thuc)
    hit = [i for i in range(a, b) if re.match(r'\|\s*' + re.escape(rid) + r'\s*\|', lines[i])]
    assert len(hit) == 1, f'{rid}: {len(hit)} dòng'
    them = dong_moi if isinstance(dong_moi, list) else [dong_moi]
    lines[hit[0] + 1:hit[0] + 1] = them
    return nl.join(lines)


def xoa_dong(s, mau, bat_dau=None, ket_thuc=None):
    nl = '\r\n' if '\r\n' in s else '\n'
    lines = s.split(nl)
    a, b = vung(lines, bat_dau, ket_thuc)
    hit = [i for i in range(a, b) if lines[i].startswith(mau)]
    assert len(hit) == 1, f'{mau}: {len(hit)}'
    del lines[hit[0]]
    return nl.join(lines)


def hoi_lai(ly_do):
    return f'hỏi lại ({LY}: {ly_do})'


def dat_duyet(ly_do):
    def f(o):
        assert o[-1] != '', 'mục chưa ok thì không đổi sang hỏi lại'
        o[-1] = hoi_lai(ly_do)
        return o
    return f


def ghep(*fs):
    def f(o):
        for g in fs:
            o = g(o)
        return o
    return f


def cot(i, gia_tri):
    def f(o):
        o[i] = gia_tri(o[i]) if callable(gia_tri) else gia_tri
        return o
    return f


# ============================================================ DOC-03
s = doc('DOC-03-brd.md')
s = rep(s, '| 1.7 | 2026-12-07 | Draft | BA-06 | mvp |', '| 1.8 | 2026-12-07 | Draft | BA-06 | mvp |')
s = rep(s, '> Bản 1.7 (2026-12-07):',
        '> Bản 1.8 (2026-12-07): áp CR-026 (DOC-18, Approved 2026-12-07; chủ quán duyệt trong chat: "Duyệt, áp luôn"). Thêm KHO-BRD-009 (nhân viên đối soát theo số lượng mỗi lần chốt ca, Must, đợt 1); đăng ký CA-BR-010, KHO-BR-019 ở mục 7; mục 3.1: nhập hàng, trừ kho theo công thức, hao hụt, làm lại, đối soát, nguyên liệu tự kiểm soát (gồm trà ủ) chuyển sang đợt 1; sửa CA-BRD-003, MENU-BRD-003, KHO-BRD-004 (tiền vốn chỉ quản trị và người được cấp quyền xem tiền vốn), KHO-BRD-001, 002, 005, 008 (đợt 1), C-001 (cân điện tử); tên DON-BR-006 đổi chữ "giá gốc" thành "giá niêm yết" (biên tập, giữ `ok`); mục 1, 11; câu 2 mục 12 → `hỏi lại`. Mục `ok` có nội dung đổi → `hỏi lại` kèm lý do (`bang-chung/BA-06/12-ap-cr026.md`).\n> Bản 1.7 (2026-12-07):')
s = rep(s, 'Đề xuất làm 3 đợt: bán hàng trước, kho và đối soát tiếp, gọi món QR và tích điểm sau.',
        'Làm 3 đợt: đợt 1 bán hàng cùng nhập hàng, trừ kho và đối soát theo số lượng khi chốt ca; đợt 2 giá vốn, bán thành phẩm, cảnh báo sắp hết, đồ dùng lại; đợt 3 gọi món QR và tích điểm (CR-026).\nSố tiền vốn (giá nhập, giá vốn, lãi gộp, tiền nguyên liệu) chỉ quản trị và người được cấp quyền xem tiền vốn thấy (CR-026).')
s = rep(s, 'và tổng quan quán trên một màn (DON-BRD-007).',
        'và tổng quan quán trên một màn (DON-BRD-007); nhập hàng ghi số lượng và tổng tiền (KHO-BRD-001), trừ kho theo công thức khi pha xong (KHO-BRD-002), hao hụt, ly làm lại, món tặng (KHO-BRD-004), đối soát (KHO-BRD-005), nguyên liệu nhân viên tự kiểm soát, gồm trà ủ (KHO-BRD-008), đối soát theo số lượng mỗi lần chốt ca (KHO-BRD-009) (CR-026).')
s = rep(s, '- Đợt 2: nhập hàng, tồn kho, bán thành phẩm, đối soát, đồ dùng lại.',
        '- Đợt 2: bán thành phẩm theo mẻ (KHO-BRD-003), đồ dùng lại (KHO-BRD-007), cảnh báo sắp hết (KHO-BRD-006), màn xem danh sách riêng (KHO-UC-007), giá vốn và báo cáo tiền vốn (MENU-BRD-003) (CR-026).')

B6, E6 = '## 6.', '## 7.'
s = dong(s, 'MENU-BRD-003', ghep(
    cot(1, 'Quản trị cần biết giá vốn từng món theo giá mua nguyên liệu; trừ nguyên liệu nhân viên tự kiểm soát; chỉ quản trị và người được cấp quyền xem tiền vốn thấy'),
    cot(3, 'Mỗi món có giá vốn và lãi gộp; người không có quyền xem tiền vốn không thấy giá vốn, lãi gộp'),
    cot(4, 'ND; Chủ quán (CR-026)'),
    dat_duyet('giá vốn, lãi gộp chỉ quản trị và người có quyền xem tiền vốn')), B6, E6)
s = dong(s, 'CA-BRD-003', ghep(
    cot(3, lambda v: v + '; số tiền vốn (giá nhập, giá vốn, lãi gộp, tiền nguyên liệu) chỉ quản trị và người được cấp quyền xem tiền vốn thấy'),
    cot(4, 'ND; Chủ quán (CR-026)'),
    dat_duyet('tiêu chí thêm: tiền vốn chỉ quản trị và người được cấp quyền xem tiền vốn')), B6, E6)
s = dong(s, 'KHO-BRD-001', ghep(
    cot(1, 'Quản trị (hoặc nhân viên được cấp quyền nhập hàng) cần ghi hàng nhập theo đơn vị mua (trái, kg, túi, lít, cái, ly, ống) với số lượng và tổng tiền đã trả'),
    cot(3, 'Quy đổi đúng về đơn vị dùng; người nhập không có quyền xem tiền vốn thì không thấy đơn giá tính ra, giá vốn, lãi'),
    cot(4, 'ND; Chủ quán (CR-026)'),
    dat_duyet('đợt 2 → đợt 1; người nhập ghi số lượng và tổng tiền')), B6, E6)
s = dong(s, 'KHO-BRD-002', ghep(cot(4, 'ND; Chủ quán (CR-026: đợt 1)'), dat_duyet('đợt 2 → đợt 1 (mục 3.1)')), B6, E6)
s = dong(s, 'KHO-BRD-004', ghep(
    cot(1, lambda v: rep(v, 'cả hai trừ kho và tính tiền nguyên liệu', 'cả hai trừ kho và tính tiền nguyên liệu; tiền nguyên liệu chỉ quản trị và người được cấp quyền xem tiền vốn thấy')),
    cot(4, 'ND; Chủ quán (CR-026)'),
    dat_duyet('tiền nguyên liệu chỉ người có quyền xem tiền vốn; đợt 2 → đợt 1')), B6, E6)
s = dong(s, 'KHO-BRD-005', ghep(cot(4, lambda v: v + '; Chủ quán (CR-026: đợt 1)'), dat_duyet('đợt 2 → đợt 1 (mục 3.1)')), B6, E6)
s = dong(s, 'KHO-BRD-008', ghep(
    cot(1, lambda v: rep(v, '(ví dụ đá mua theo bao)', '(ví dụ đá mua theo bao; trà ủ cũng theo dõi theo cách này, CR-026)')),
    cot(4, lambda v: v + '; Chủ quán (CR-026: đợt 1, trà ủ)'),
    dat_duyet('đợt 2 → đợt 1; trà ủ là nguyên liệu tự kiểm soát')), B6, E6)
s = chen_sau(s, 'KHO-BRD-008', '| KHO-BRD-009 | Nhân viên cần đối soát theo số lượng mỗi lần chốt ca: xem số bán ra theo món, số đã dùng và số còn lại theo hệ thống của từng nguyên liệu, đếm thực, nhập số còn và thấy lượng chênh; không thấy số tiền vốn | Must | Mỗi ca đã chốt có bảng số lượng (bán ra, đã dùng, còn lại, số đếm, chênh, lý do khi chênh); nguyên liệu chưa đếm được nhắc, không chặn chốt ca; tồn chỉ điều chỉnh theo số đếm sau khi người có quyền đối soát xác nhận | Chủ quán (CR-026) | BO-002 | |', B6, E6)

TEN_KHO019 = 'Đối soát số lượng khi chốt ca: nhân viên đếm mọi nguyên liệu, nhập số còn; chênh = số đếm − còn lại theo hệ thống; chênh khác 0 ghi lý do; chưa đếm chỉ nhắc; số đếm chờ người có quyền đối soát xác nhận mới điều chỉnh tồn'
TEN_CA010 = 'Số tiền vốn (giá nhập đã lưu, giá vốn món, lãi gộp, tiền nguyên liệu, báo cáo tiền vốn) chỉ quản trị và người được cấp việc 14 "xem tiền vốn" xem; người khác thấy lượng, không thấy số tiền đó'
B7, E7 = '## 7.', '## 8.'
s = chen_sau(s, 'KHO-BR-018', f'| KHO-BR-019 | {TEN_KHO019} | Chủ quán (CR-026; câu D, D1, D2) | KHO-BRD-009, KHO-BRD-005 | |', B7, E7)
s = chen_sau(s, 'CA-BR-009', f'| CA-BR-010 | {TEN_CA010} | Chủ quán (CR-026) | CA-BRD-003, MENU-BRD-003, KHO-BRD-004 | |', B7, E7)
s = dong(s, 'DON-BR-006', cot(1, lambda v: rep(v, 'ghi giá gốc', 'ghi giá niêm yết')), B7, E7)
s = dong(s, 'C-001', ghep(
    cot(1, 'Vốn quán đang vượt trần 100 triệu; ưu tiên thiết bị sẵn có; đợt 1 cần thêm máy in phiếu (giá chưa báo); cân điện tử để đếm theo g khi đối soát, có thể bổ sung sau (giá chưa báo)'),
    cot(3, 'Dự án quán; Chủ quán (CR-019); Chủ quán (CR-026, câu F)'),
    dat_duyet('thêm cân điện tử, chưa báo giá')), '## 8.', '## 9.')
s = rep(s, '| Tiền mặt dự kiến | Tiền mặt phải có trong quỹ của ca đang mở tại lúc xem: đầu ca + thu tiền mặt − chi tiền mặt (TT-BR-004) |',
        '| Tiền mặt dự kiến | Tiền mặt phải có trong quỹ của ca đang mở tại lúc xem: đầu ca + thu tiền mặt − chi tiền mặt (TT-BR-004) |\n'
        '| Tiền vốn | Số tiền bỏ ra cho nguyên liệu: giá nhập đã lưu (đơn giá theo đơn vị gốc, giá lô, tiền của phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu của ly tặng, ly làm lại, hao hụt, dùng ngoài công thức, chênh đối soát quy ra tiền, báo cáo tiền vốn; chỉ quản trị và người được cấp quyền "xem tiền vốn" thấy (CR-026) |\n'
        '| Bảng số lượng | Phần của chốt ca: số bán ra theo món; với từng nguyên liệu: đã dùng, còn lại theo hệ thống, số đếm, chênh; chỉ có lượng, không có tiền (CR-026) |\n'
        '| Giá niêm yết | Giá bán theo menu của món tại lúc bán, gồm giá cộng thêm của tuỳ chọn; món tặng ghi giá này rồi giảm về 0đ. Trước bản 1.8 gọi là "giá gốc" (CR-026) |\n'
        '| Đơn giá theo đơn vị gốc | Giá nhập của lô chia lượng gốc của lô (đ trên 1 g, 1 ml, 1 cái); dùng tính giá vốn; là tiền vốn (CR-026) |')
s = dong(s, '2', cot(7, 'hỏi lại (CR-026: phần kho chuyển đợt 2 → đợt 1, đợt 1 nặng hơn khoảng 26%; chủ quán đã chấp nhận lùi ngày dùng phần mềm, câu G, chat 2026-12-07)'), '## 12.', '## 13.')
ghi('DOC-03-brd.md', s)

# ============================================================ DOC-04
s = doc('DOC-04-business-rules.md')
s = rep(s, '| 0.8 | 2026-12-07 | Draft | BA-06 | mvp |', '| 0.9 | 2026-12-07 | Draft | BA-06 | mvp |')
s = rep(s, '- Dựa trên: DOC-03 phiên bản 1.7,', '- Dựa trên: DOC-03 phiên bản 1.8,')
s = rep(s, '- Mới ở 0.8 (2026-12-07):',
        '- Mới ở 0.9 (2026-12-07): áp CR-026 (DOC-18, Approved 2026-12-07; chủ quán duyệt trong chat: "Duyệt, áp luôn"). Thêm CA-BR-010 (tiền vốn chỉ quản trị và người có việc 14 xem) và KHO-BR-019 (đối soát số lượng khi chốt ca), đã đăng ký ở DOC-03 1.8 mục 7. Sửa CA-BR-003 (việc 14 thành "xem tiền vốn", vẫn 17 việc; việc 9, 11, 16), CA-BR-005 (thêm loại "chênh số đếm khi chốt ca" và "mở lại nhóm khách"), CA-BR-006 (bỏ "đề xuất": tài khoản mới chưa có quyền nào), MENU-BR-004, DON-BR-006 (tiền nguyên liệu chỉ người có việc 14), KHO-BR-008 (người không có việc 14 chỉ thấy lượng), TT-BR-006 (nhân viên xem số lượng đã bán và doanh thu, câu E). Hiệu lực đợt 2 → đợt 1: KHO-BR-001, 002, 004 … 008, 011, 012, 015 … 018 và phần trừ kho của MENU-BR-006, DON-BR-006, 007, 008. Đổi chữ "giá gốc" thành "giá niêm yết" (món tặng) và "đơn giá theo đơn vị gốc" (kho); ở MENU-BR-001 chỉ đổi chữ, giữ `ok`. Thêm câu 46–48. Mục `ok` có nội dung đổi → `hỏi lại` kèm lý do (`bang-chung/BA-06/12-ap-cr026.md`).\n- Mới ở 0.8 (2026-12-07):')

B2, E2 = '## 2.', '## 3.'
DOI_DOT = ['KHO-BR-001', 'KHO-BR-002', 'KHO-BR-004', 'KHO-BR-005', 'KHO-BR-006', 'KHO-BR-007', 'KHO-BR-011',
           'KHO-BR-012', 'KHO-BR-015', 'KHO-BR-016', 'KHO-BR-017', 'KHO-BR-018']
for rid in DOI_DOT:
    s = dong(s, rid, ghep(cot(5, 'Đợt 1 (ngày TBD)'), dat_duyet('hiệu lực đợt 2 → đợt 1')), B2, E2)
s = dong(s, 'KHO-BR-008', ghep(cot(5, 'Đợt 1 (ngày TBD; ghi vào danh sách); màn xem danh sách KHO-UC-007 từ đợt 2'),
                               cot(4, lambda v: v + '; Chủ quán (CR-026)'),
                               dat_duyet('người không có việc 14 chỉ thấy lượng; ghi vào danh sách từ đợt 1')), B2, E2)
s = dong(s, 'MENU-BR-004', ghep(cot(4, lambda v: v + '; Chủ quán (CR-026)'), dat_duyet('giá vốn chỉ quản trị và người có việc 14 xem')), B2, E2)
s = dong(s, 'MENU-BR-006', ghep(cot(5, 'Đợt 1 (ngày TBD)'), dat_duyet('trừ kho theo lựa chọn từ đợt 1')), B2, E2)
s = dong(s, 'DON-BR-006', ghep(cot(1, lambda v: rep(v, 'ghi giá gốc', 'ghi giá niêm yết')), cot(5, 'Đợt 1 (ngày TBD)'),
                               cot(4, lambda v: v + '; Chủ quán (CR-026)'),
                               dat_duyet('tiền nguyên liệu chỉ người có việc 14; trừ kho từ đợt 1; "giá gốc" → "giá niêm yết"')), B2, E2)
s = dong(s, 'DON-BR-007', ghep(cot(5, 'Đợt 1 (ngày TBD)'), dat_duyet('trừ kho từ đợt 1')), B2, E2)
s = dong(s, 'DON-BR-008', ghep(cot(5, 'Đợt 1 (ngày TBD)'), dat_duyet('trừ kho theo lượng thực từ đợt 1')), B2, E2)
s = dong(s, 'TT-BR-006', ghep(cot(4, lambda v: v + '; Chủ quán (CR-026 câu E)'), dat_duyet('nhân viên không có việc 16 xem số lượng đã bán và doanh thu')), B2, E2)
s = dong(s, 'CA-BR-003', ghep(cot(4, lambda v: v + '; Chủ quán (CR-026: việc 14 "xem tiền vốn")'), dat_duyet('việc 14 đổi thành "xem tiền vốn", phạm vi rộng hơn; việc 9, 11, 16 ghi rõ')), B2, E2)
s = dong(s, 'CA-BR-005', ghep(cot(4, lambda v: v + '; Chủ quán (DOC-05 câu 37; CR-026)'), dat_duyet('thêm loại "chênh số đếm khi chốt ca" và "mở lại nhóm khách"')), B2, E2)
s = dong(s, 'CA-BR-006', ghep(cot(4, 'YC6; cách cấp là đề xuất; tài khoản mới chưa có quyền nào: Chủ quán (CR-026)'), dat_duyet('bỏ chữ "đề xuất": tài khoản mới chưa có quyền nào, kể cả việc 14')), B2, E2)
s = chen_sau(s, 'KHO-BR-018', f'| KHO-BR-019 | {TEN_KHO019} | Tính toán | Must | Chủ quán (CR-026; câu D, D1, D2) | Đợt 1 (ngày TBD) | KHO-BRD-009, KHO-BRD-005 | |', B2, E2)
s = chen_sau(s, 'CA-BR-009', f'| CA-BR-010 | {TEN_CA010} | Phân quyền | Must | Chủ quán (CR-026) | Đợt 1 (ngày TBD) | CA-BRD-003, MENU-BRD-003, KHO-BRD-004 | |', B2, E2)

# Chi tiết 3.1
s = re.sub(r'Từ ngày chạy đợt 2 \(TBD\) đến không thời hạn', 'Từ ngày chạy đợt 1 (TBD; CR-026) đến không thời hạn', s)
assert s.count('Từ ngày chạy đợt 1 (TBD; CR-026) đến không thời hạn') == 11, s.count('Từ ngày chạy đợt 1 (TBD; CR-026) đến không thời hạn')
s = rep(s, 'Từ ngày chạy đợt 1 (TBD; ghi lựa chọn và giá); trừ kho theo lựa chọn từ đợt 2', 'Từ ngày chạy đợt 1 (TBD; ghi lựa chọn, giá và trừ kho theo lựa chọn; CR-026)')
s = rep(s, 'Từ ngày chạy đợt 1 (TBD); trừ kho từ đợt 2', 'Từ ngày chạy đợt 1 (TBD; trừ kho từ đợt 1, CR-026)', 2)
s = rep(s, 'Từ ngày chạy đợt 1 (TBD; ghi trên dòng món); trừ kho theo lượng thực từ đợt 2', 'Từ ngày chạy đợt 1 (TBD; ghi trên dòng món và trừ kho theo lượng thực; CR-026)')
s = rep(s, 'Dòng món tặng vẫn ghi giá gốc', 'Dòng món tặng vẫn ghi giá niêm yết')
s = rep(s, '### DON-BR-006 — Món tặng nằm trên bill của khách: ghi giá gốc,', '### DON-BR-006 — Món tặng nằm trên bill của khách: ghi giá niêm yết,')
s = rep(s, 'Dòng ghi giá gốc (MENU-BR-001, gồm giá cộng thêm của tuỳ chọn) và một khoản giảm bằng đúng giá đó, nên giá bán là 0đ. Lượng nguyên liệu dùng và tiền nguyên liệu (giá vốn, MENU-BR-004) của ly tặng vẫn được tính. Bắt buộc chọn loại tặng.',
        'Dòng ghi giá niêm yết (MENU-BR-001, gồm giá cộng thêm của tuỳ chọn) và một khoản giảm bằng đúng giá đó, nên giá bán là 0đ. Lượng nguyên liệu dùng và tiền nguyên liệu (giá vốn, MENU-BR-004) của ly tặng vẫn được tính; tiền nguyên liệu chỉ quản trị và người có việc 14 xem (CA-BR-010, CR-026). Bắt buộc chọn loại tặng.')
s = rep(s, 'Ghi dòng món: giá gốc, khoản giảm = giá gốc, thành tiền 0đ,', 'Ghi dòng món: giá niêm yết, khoản giảm = giá niêm yết, thành tiền 0đ,')

# CA-BR-003
s = rep(s, '(9) đối soát và chốt đối soát;', '(9) đối soát, chốt đối soát và xác nhận số đếm khi chốt ca để điều chỉnh tồn (KHO-BR-019);')
s = rep(s, '(11) xem danh sách KHO-BR-008;', '(11) xem danh sách KHO-BR-008 (không có việc 14 thì chỉ thấy lượng);')
s = rep(s, '(14) xem giá vốn, lãi gộp;', '(14) xem tiền vốn: giá nhập đã lưu (đơn giá theo đơn vị gốc, giá lô, tiền của phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu (ly tặng, ly làm lại, hao hụt, dùng ngoài công thức, chênh đối soát quy ra tiền), tiền nguyên liệu tự kiểm soát theo kỳ, báo cáo tiền vốn; mặc định không ai có (CA-BR-006, CA-BR-010; CR-026);')
s = rep(s, '(16) xem báo cáo mọi ca, chốt ca mà mình không chịu trách nhiệm; (17) duyệt khoản chi vượt ngưỡng. Các việc ở CA-BR-007 đề xuất chỉ quản trị làm.',
        '(16) xem báo cáo mọi ca, chốt ca mà mình không chịu trách nhiệm (phần số lượng đã bán và doanh thu của báo cáo ngày không cần việc này, TT-BR-006; CR-026 câu E); (17) duyệt khoản chi vượt ngưỡng. Các việc ở CA-BR-007 đề xuất chỉ quản trị làm. Đếm và nhập số còn khi chốt ca (KHO-BR-019) không cần cấp quyền.')
s = rep(s, 'Không có. Cho trả sau không thuộc danh sách này: mọi nhân viên được làm (DON-BR-002, chủ quán câu 9).',
        'Không có. Cho trả sau không thuộc danh sách này: mọi nhân viên được làm (DON-BR-002, chủ quán câu 9). Người có việc 8 ghi, xem lại và sửa tổng tiền đã trả của dòng nhập mà không cần việc 14 (CA-BR-010).')
s = rep(s, 'cách chia 17 quyền là đề xuất (câu 36); việc 4 đổi theo CR-013 |', 'cách chia 17 quyền là đề xuất (câu 36); việc 4 đổi theo CR-013; việc 14 đổi thành "xem tiền vốn", vẫn 17 việc (CR-026) |')
# CA-BR-005
s = rep(s, 'dòng điều chỉnh kho; chênh lệch đối soát vượt mức; lỗi tạm thời; khoản chi; lệch quỹ; tiền đầu ca khác tiền đếm ca trước',
        'dòng điều chỉnh kho; chênh lệch đối soát vượt mức; chênh số đếm khi chốt ca (KHO-BR-019, CR-026); mở lại nhóm khách đã đánh dấu về (DOC-05 câu 37); lỗi tạm thời; khoản chi; lệch quỹ; tiền đầu ca khác tiền đếm ca trước')
s = rep(s, '| Nguồn | YC1; Chủ quán (câu 19: các loại khoá); mặc định bật là đề xuất; Chủ quán (CR-015: làm lại luôn bắt buộc lý do) |',
        '| Nguồn | YC1; Chủ quán (câu 19: các loại khoá); mặc định bật là đề xuất; Chủ quán (CR-015: làm lại luôn bắt buộc lý do); loại "mở lại nhóm khách" (DOC-05 câu 37) và "chênh số đếm khi chốt ca" (CR-026 câu D) thêm ở 0.9 |')
# CA-BR-006
s = rep(s, 'Tài khoản nhân viên mới chưa có quyền nào (đề xuất).', 'Tài khoản nhân viên mới chưa có quyền nào, kể cả việc 14 "xem tiền vốn" (chủ quán, CR-026).')
s = rep(s, '| Nguồn                | YC6; hiệu lực và cách xét quyền là đề xuất ',
        '| Nguồn                | YC6; hiệu lực và cách xét quyền là đề xuất; tài khoản mới chưa có quyền nào: Chủ quán (CR-026) ')
# TT-BR-006
s = rep(s, 'theo cách trả, tổng giá gốc món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm |',
        'theo cách trả, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm; không có giá vốn, lãi (CA-BR-010) |')
s = rep(s, '| Nếu (IF) | Người có quyền xem mọi báo cáo ca (CA-BR-003 việc 16) chọn một ngày |', '| Nếu (IF) | Người đăng nhập chọn một ngày |')
s = rep(s, '| Thì (THEN) | Lấy các ca đã chốt có giờ mở ca trong ngày đó và cộng số liệu; ca mở hôm trước, chốt sau nửa đêm tính vào ngày mở ca |',
        '| Thì (THEN) | Lấy các ca đã chốt có giờ mở ca trong ngày đó và cộng số liệu; ca mở hôm trước, chốt sau nửa đêm tính vào ngày mở ca. Người có việc 16 (CA-BR-003) xem toàn bộ; người không có việc 16 chỉ thấy số lượng đã bán theo món và doanh thu (CR-026 câu E), phần khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm bị ẩn (đề xuất, câu 47) |')
s = rep(s, '| Nguồn | Chủ quán (CR-017; DOC-06 câu 5, câu 16) |', '| Nguồn | Chủ quán (CR-017; DOC-06 câu 5, câu 16); Chủ quán (CR-026 câu E: nhân viên xem số lượng đã bán và doanh thu, không xem lãi) |')

# Khối chi tiết mới
KHOI_KHO019 = f'''### KHO-BR-019 — {TEN_KHO019}

Mới ở 0.9 (CR-026).

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi lần chốt ca, nhân viên đối soát theo số lượng: hệ thống hiện số bán ra theo món của ca và, với từng nguyên liệu, số đã dùng trong ca và số còn lại theo hệ thống (tồn tính); nhân viên đếm mọi nguyên liệu, nhập số còn; hệ thống hiện lượng chênh. Không hiện số tiền nào (CA-BR-010). |
| Nếu (IF) | Nhân viên chốt ca (TT-BR-004) |
| Thì (THEN) | Hệ thống lập bảng số lượng của ca: bán ra = tổng số lượng các dòng món đã xong trong ca (gồm dòng tặng), theo món; đã dùng = tổng các dòng dùng của nguyên liệu trong ca (theo công thức KHO-BR-006, ngoài công thức KHO-BR-007, ly làm lại DON-BR-007); còn lại = tồn tính tại giờ đếm. Nhân viên nhập số đếm (đơn vị gốc hoặc đơn vị mua, 1 chữ số thập phân, không âm); chênh = số đếm − còn lại (âm là thiếu). Chênh khác 0: nhân viên chọn lý do theo loại "chênh số đếm khi chốt ca" (CA-BR-005); chênh vượt mức cho phép (KHO-BR-015) thì lý do luôn bắt buộc (KHO-BR-002). Số đếm, chênh, lý do, người, giờ đếm lưu cùng ca ở trạng thái "chờ xác nhận"; chưa ghi dòng điều chỉnh. Người có việc 9 (CA-BR-003) xác nhận thì ghi dòng điều chỉnh theo KHO-BR-011, chênh tính theo tồn tính tại giờ đếm |
| Trừ khi (UNLESS) | Nguyên liệu chưa đếm: hệ thống nhắc, không chặn chốt ca; tồn không đổi. Nguyên liệu loại "nhân viên tự kiểm soát" (gồm trà ủ, CR-026 câu C): báo theo KHO-BR-017, KHO-BR-018 ngay trong bảng, không tính chênh theo tồn tính. Một nguyên liệu có nhiều lần đếm chờ xác nhận: chỉ lần đếm mới nhất dùng để điều chỉnh, lần cũ hơn chỉ lưu (đề xuất, câu 46). Còn món Chờ pha: hệ thống nhắc pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết; vẫn cho đếm và chốt ca (đề xuất, câu 46) |
| Ví dụ đúng | Ca chiều bán 12 cà phê sữa; sữa đặc đã dùng 360 ml, còn lại theo hệ thống 840 ml; nhân viên đếm 800 ml: chênh −40 ml; mức cho phép 5% tồn tính = 42 ml nên không vượt mức; loại "chênh số đếm khi chốt ca" đang bật bắt buộc nên nhân viên chọn lý do "pha dư". Tối đó quản trị xác nhận: ghi dòng điều chỉnh −40 ml. |
| Ví dụ ngoại lệ | Nhân viên chưa đếm ly nhựa: hệ thống nhắc "Còn 1 nguyên liệu chưa đếm", nhân viên vẫn chốt ca; tồn ly nhựa không đổi. |
| Nguồn | Chủ quán (CR-026: câu 5, 6, 7; câu D: đếm mọi nguyên liệu, chưa đếm thì nhắc, chênh ghi lý do; D1: mỗi ca chốt; D2: chờ người có việc 9 xác nhận mới điều chỉnh tồn). Loại lý do riêng, cách chọn lần đếm mới nhất, xử lý món Chờ pha là đề xuất (câu 46) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Tồn tính không đổi tới khi xác nhận (KHO-BR-011 áp lúc xác nhận). Lý do cho chênh vượt mức theo KHO-BR-002 thắng cài đặt tắt bắt buộc của CA-BR-005 |
| Trace | KHO-BRD-009, KHO-BRD-005 |

'''
s = rep(s, '### MENU-BR-001 — Giá bán theo món và hình thức; đơn giữ giá lúc bán', KHOI_KHO019 + '### MENU-BR-001 — Giá bán theo món và hình thức; đơn giữ giá lúc bán')
KHOI_CA010 = f'''### CA-BR-010 — {TEN_CA010}

Mới ở 0.9 (CR-026).

| Trường | Nội dung |
|---|---|
| Phát biểu | Số tiền vốn chỉ vai trò Quản trị và nhân viên đang được cấp việc 14 "xem tiền vốn" (CA-BR-003) xem. Tiền vốn gồm: giá nhập đã lưu (đơn giá theo đơn vị gốc, giá lô, tiền của phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu (ly tặng, ly làm lại, hao hụt, dùng ngoài công thức, chênh đối soát quy ra tiền), tiền nguyên liệu tự kiểm soát theo kỳ, báo cáo tiền vốn. Mặc định không ai có việc 14 (CA-BR-006). |
| Nếu (IF) | Màn hình, báo cáo hoặc danh sách có số tiền vốn VÀ người đang đăng nhập không có vai trò Quản trị VÀ không có việc 14 đang hiệu lực |
| Thì (THEN) | Không hiện số tiền vốn đó (ô, cột, tổng có chứa tiền vốn); vẫn hiện lượng, số ly, số lượng. Áp cả cho nhân viên có việc 8 (nhập hàng), 9 (đối soát), 11 (danh sách KHO-BR-008) |
| Trừ khi (UNLESS) | Người có việc 8 khi ghi phiếu nhập: nhập số lượng và tổng tiền đã trả của từng dòng; xem lại phiếu nhập cũ và sửa tổng tiền đã trả của dòng nhập bằng dòng điều chỉnh (KHO-BR-001); không thấy đơn giá hệ thống tính ra, giá vốn, lãi (CR-026 câu A, B, H). Không phải tiền vốn nên vẫn hiện cho nhân viên: giá bán, tiền đơn, tiền bàn, doanh thu, tiền mặt dự kiến, khoản chi (kể cả chi mua hàng từ quỹ ca, câu 8 của CR-026), lệch quỹ |
| Ví dụ đúng | An có việc 8 và 9, không có việc 14: nhập 2 túi cà phê, tổng 360.000đ; không thấy 180.000đ/túi hay 360đ/g; khi đối soát chỉ thấy chênh −15 g, không thấy −5.400đ. |
| Ví dụ ngoại lệ | Quản trị cấp việc 14 cho Bình: Bình thấy giá vốn, lãi gộp, chênh quy ra tiền ở mọi màn. Chủ quán đứng ca bằng tài khoản nhân viên không có việc 14: không thấy tiền vốn, phải đăng nhập vai trò Quản trị. |
| Nguồn | Chủ quán (CR-026, chat 2026-12-07: "tiền vốn này kia chỉ có quản trị xem thôi"; câu 1–4, 8, 9; câu A, B, F, H) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng mọi quy tắc có hiện tiền vốn (MENU-BR-004, DON-BR-006, DON-BR-007, KHO-BR-008). Việc 14 là một quyền chung, không chia nhỏ |
| Trace | CA-BRD-003, MENU-BRD-003, KHO-BRD-004 |

'''
s = rep(s, '### TT-BR-005 — Ngưỡng nhân viên được tự chi', KHOI_CA010 + '### TT-BR-005 — Ngưỡng nhân viên được tự chi')

# 3.2 Should / Could
s = rep(s, 'Người được cấp quyền xem được danh sách; quản trị đánh dấu "đã xem"',
        'Người được cấp quyền (việc 11) xem được danh sách; người không có việc 14 chỉ thấy lượng và số ly, không thấy tiền nguyên liệu (CA-BR-010, CR-026); quản trị đánh dấu "đã xem"')
s = rep(s, 'Mỗi nguyên liệu dùng đơn giá gốc của lô đang dùng', 'Mỗi nguyên liệu dùng đơn giá theo đơn vị gốc của lô đang dùng')
s = rep(s, '(lượng trong công thức thực × đơn giá gốc); lãi gộp = giá bán − giá vốn.', '(lượng trong công thức thực × đơn giá theo đơn vị gốc); lãi gộp = giá bán − giá vốn; chỉ quản trị và người có việc 14 xem (CA-BR-010, CR-026).')

# Câu hỏi
s = rep(s, 'Câu 45: mới ở 0.8 (CR-024, CR-025).', 'Câu 45: mới ở 0.8 (CR-024, CR-025). Câu 46–48: mới ở 0.9 (CR-026).')
s = chen_sau(s, '45', [
    '| 46 | Đối soát số lượng khi chốt ca (KHO-BR-019): (a) chênh khác 0 nhưng trong mức cho phép có bắt lý do không? Đề xuất: loại lý do riêng "chênh số đếm khi chốt ca", mặc định bật bắt buộc, quản trị tắt được; vượt mức luôn bắt buộc. (b) Một nguyên liệu có nhiều lần đếm chờ xác nhận (nhiều ca chưa được xác nhận) thì chỉ lần đếm mới nhất dùng để điều chỉnh tồn (đề xuất)? (c) Còn món Chờ pha lúc đếm: nhắc pha xong hoặc huỷ, vẫn cho đếm và chốt ca (đề xuất)? | KHO-BR-019, CA-BR-005 | Chủ quán | trước đợt 1 | | |',
    '| 47 | Báo cáo ngày (câu E của CR-026): nhân viên không có việc 16 xem số lượng đã bán theo món và doanh thu. Phần khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm của cả ngày vẫn cần việc 16 (đề xuất). Đồng ý? | TT-BR-006, CA-BR-003 | Chủ quán | trước đợt 1 | | |',
    '| 48 | Danh sách riêng KHO-BR-008: dòng được ghi vào danh sách từ đợt 1 (cùng trừ kho); màn xem danh sách (KHO-UC-007) giữ đợt 2 như DOC-03 mục 3.1 (đề xuất). Đồng ý, hay cần xem danh sách ngay đợt 1? | KHO-BR-008 | Chủ quán | trước đợt 1 | | |',
], '## 5.', '## 6.')
s = rep(s, '0.7 → 0.8 (CR-024, CR-025) ở `bang-chung/BA-06/04-thay-doi.txt`.', '0.7 → 0.8 (CR-024, CR-025) ở `bang-chung/BA-06/04-thay-doi.txt`; 0.8 → 0.9 (CR-026) ở `bang-chung/BA-06/12-ap-cr026.md`.')
ghi('DOC-04-business-rules.md', s)

# ============================================================ DOC-05
s = doc('DOC-05-use-cases.md')
s = rep(s, '| 0.9 | 2026-12-07 | Draft | BA-06 | mvp |', '| 0.10 | 2026-12-07 | Draft | BA-06 | mvp |')
s = rep(s, 'Dựa trên: DOC-03 phiên bản 1.7, DOC-04 phiên bản 0.8.', 'Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.9.')
s = rep(s, 'Bản 0.9 (2026-12-07): chủ quán chốt lại câu 37',
        'Bản 0.10 (2026-12-07): áp CR-026 (DOC-18, Approved 2026-12-07; chủ quán duyệt trong chat: "Duyệt, áp luôn"). Tiền vốn chỉ quản trị và người có việc 14 "xem tiền vốn" thấy (DOC-04 CA-BR-010); nhân viên đối soát theo số lượng mỗi lần chốt ca (TT-UC-002 bước 5a–5e, DOC-04 KHO-BR-019); KHO-UC-001, 003, 004, 008, 009 và trừ kho ở DON-UC-002 chuyển đợt 2 → đợt 1. Sửa ACT-001, ACT-002, MENU-UC-003, DON-UC-002, TT-UC-001, TT-UC-002, TT-UC-004, CA-UC-006, KHO-UC-001, 003, 004, 008, 009. Biên tập, giữ `ok`: DON-UC-007 bỏ EF-2 (thừa sau câu 34 "tất cả"), DON-UC-001 AF-6 đổi chữ "giá gốc" thành "giá niêm yết". Mục `ok` có nội dung đổi → `hỏi lại` kèm lý do (`bang-chung/BA-06/12-ap-cr026.md`).\n\nBản 0.9 (2026-12-07): chủ quán chốt lại câu 37')
s = rep(s, 'Cột "Đợt" theo DOC-03 mục 3.1: đợt 1 trước khai trương, đợt 2 kho và đối soát, đợt 3 QR, tự xác nhận chuyển khoản, tích điểm.',
        'Cột "Đợt" theo DOC-03 mục 3.1: đợt 1 trước khai trương (từ CR-026 gồm nhập hàng, trừ kho, hao hụt, đối soát, nguyên liệu tự kiểm soát), đợt 2 giá vốn, bán thành phẩm, cảnh báo sắp hết, đồ dùng lại, màn xem danh sách riêng, đợt 3 QR, tự xác nhận chuyển khoản, tích điểm.')

B1, E1 = '## 1.', '## 2.'
s = dong(s, 'ACT-001', ghep(cot(3, lambda v: v + '; xem tiền vốn (giá nhập, giá vốn, lãi gộp, tiền nguyên liệu), xem DOC-04 CA-BR-010'),
                            dat_duyet('tiền vốn chỉ quản trị và người có việc 14')), B1, E1)
s = dong(s, 'ACT-002', ghep(cot(3, 'Người đứng quầy trong ca: ghi đơn, thu tiền, pha, ghi hao hụt, báo nguyên liệu tự kiểm soát, chốt ca và đếm nguyên liệu khi chốt ca (bảng số lượng: bán ra, đã dùng, còn lại, chênh); thấy giá bán, doanh thu, tiền mặt dự kiến, không thấy tiền vốn trừ khi được cấp việc 14 "xem tiền vốn"; làm thêm việc của quản trị khi được cấp quyền (CA-UC-006). Chủ quán khi làm ca cũng đóng vai này (đăng nhập vai trò Quản trị mới thấy tiền vốn)'),
                            dat_duyet('đếm nguyên liệu khi chốt ca; không thấy tiền vốn')), B1, E1)
B2, E2 = '## 2.', '### Bảng phủ'
s = dong(s, 'MENU-UC-003', dat_duyet('chỉ quản trị và người có việc 14 xem'), B2, E2)
s = dong(s, 'DON-UC-002', ghep(cot(6, '1'), dat_duyet('trừ kho ở bước 6 từ đợt 1')), B2, E2)
s = dong(s, 'TT-UC-001', dat_duyet('AF-2 gợi ý ghi phiếu nhập từ đợt 1'), B2, E2)
s = dong(s, 'TT-UC-002', ghep(cot(5, lambda v: v + ', KHO-BRD-009'), dat_duyet('thêm bảng số lượng khi chốt ca, bước 5a–5e')), B2, E2)
s = dong(s, 'TT-UC-004', dat_duyet('câu E: nhân viên xem số lượng đã bán và doanh thu, không cần việc 16'), B2, E2)
s = dong(s, 'CA-UC-006', dat_duyet('việc 14 đổi tên "xem tiền vốn", mặc định không ai có'), B2, E2)
s = dong(s, 'KHO-UC-001', ghep(cot(6, '1'), dat_duyet('đợt 2 → đợt 1; người có việc 8 ghi số lượng, tổng tiền, không thấy đơn giá')), B2, E2)
s = dong(s, 'KHO-UC-003', ghep(cot(6, '1'), dat_duyet('đợt 2 → đợt 1; giá trị chỉ người có việc 14 thấy')), B2, E2)
s = dong(s, 'KHO-UC-004', ghep(cot(5, lambda v: v + ', KHO-BRD-009'), cot(6, '1'), dat_duyet('đợt 2 → đợt 1; xác nhận số đếm khi chốt ca; chênh quy ra tiền cho việc 14')), B2, E2)
s = dong(s, 'KHO-UC-008', ghep(cot(6, '1'), dat_duyet('đợt 2 → đợt 1')), B2, E2)
s = dong(s, 'KHO-UC-009', ghep(cot(6, '1'), dat_duyet('đợt 2 → đợt 1; báo ngay trong bảng số lượng khi chốt ca; trà ủ')), B2, E2)
s = chen_sau(s, 'KHO-BRD-008', '| KHO-BRD-009 | Must | TT-UC-002, KHO-UC-004 | |', '### Bảng phủ', '## 3.')

# MENU-UC-003
s = rep(s, '(xem DOC-04 MENU-BR-004, KHO-BR-016). Nhân viên chỉ xem được khi được cấp quyền |',
        '(xem DOC-04 MENU-BR-004, KHO-BR-016). Chỉ quản trị và nhân viên được cấp việc 14 "xem tiền vốn" xem được; người khác không mở được màn này và không thấy giá vốn, lãi gộp ở màn khác (xem DOC-04 CA-BR-010; CR-026) |')
# DON-UC-001 AF-6 (biên tập)
s = rep(s, 'hệ thống ghi giá gốc, giảm đúng bằng giá gốc, thành tiền 0đ;', 'hệ thống ghi giá niêm yết, giảm đúng bằng giá niêm yết, thành tiền 0đ;')
# DON-UC-002
s = rep(s, 'đơn chuyển Hoàn tất khi mọi món đã xong; từ đợt 2: có dòng dùng nguyên liệu', 'đơn chuyển Hoàn tất khi mọi món đã xong; có dòng dùng nguyên liệu')
s = re.sub(r'\| Đợt( +)\| 1 \(bước 6 từ đợt 2\)( +)\|', lambda m: '| Đợt | 1 |', s, count=1)
s = rep(s, 'Hệ thống ghi giờ xong, người pha; từ đợt 2 ghi thêm dòng dùng nguyên liệu', 'Hệ thống ghi giờ xong, người pha; ghi thêm dòng dùng nguyên liệu')
s = rep(s, 'trừ kho khi đánh dấu xong (từ đợt 2).', 'trừ kho khi đánh dấu xong.')
s = rep(s, 'ghi thêm lượng đã dùng ở KHO-UC-003 (từ đợt 2);', 'ghi thêm lượng đã dùng ở KHO-UC-003;')
assert '1 (bước 6 từ đợt 2)' not in s
# DON-UC-007 EF-2 (biên tập theo câu 34)
s = rep(s, 'Mới ở 0.8 (CR-025).', 'Mới ở 0.8 (CR-025). Ở 0.10 bỏ EF-2 (ẩn tiền mặt dự kiến) vì câu 34 đã chốt mọi người đăng nhập đều xem (biên tập theo CR-026, giữ `ok`).')
s = xoa_dong(s, '| EF-2 | 5 | Người đăng nhập không được xem tiền mặt dự kiến')
# TT-UC-001 AF-2
s = rep(s, '| AF-2 | 5       | Khoản chi là mua nguyên liệu (từ đợt 2)   |', '| AF-2 | 5       | Khoản chi là mua nguyên liệu (từ đợt 1, CR-026) |')
# TT-UC-002
s = rep(s, '| Mục tiêu                       | Biết ca thu bao nhiêu theo từng nguồn, chi bao nhiêu, đếm thực bao nhiêu, lệch bao nhiêu và vì sao ',
        '| Mục tiêu                       | Biết ca thu bao nhiêu theo từng nguồn, chi bao nhiêu, đếm thực bao nhiêu, lệch bao nhiêu và vì sao; biết nguyên liệu bán ra, đã dùng, còn lại và chênh theo số lượng (CR-026) ')
s = rep(s, 'đếm thực, lệch, lý do lệch, người chốt, giờ; có báo cáo ca |',
        'đếm thực, lệch, lý do lệch, người chốt, giờ; có báo cáo ca; có bảng số lượng (số đếm, chênh, lý do) chờ người có quyền đối soát xác nhận |')
s = rep(s, '| Trace | TT-BRD-004, TT-BRD-002, KHO-BRD-008 |', '| Trace | TT-BRD-004, TT-BRD-002, KHO-BRD-008, KHO-BRD-009 |')
dong5 = '| 5    | Hệ thống | Hệ thống tính lệch = đếm thực − tiền mặt phải có'
nl = '\n'
lines = s.split(nl)
i5 = [i for i, l in enumerate(lines) if l.startswith(dong5)]
assert len(i5) == 1
lines[i5[0] + 1:i5[0] + 1] = [
    '| 5a | Hệ thống | Hệ thống hiện bảng số lượng của ca: số bán ra theo món; với từng nguyên liệu: đã dùng trong ca, còn lại theo hệ thống; không hiện số tiền nào (xem DOC-04 CA-BR-010) | KHO-BR-019, CA-BR-010 |',
    '| 5b | ACT-002 | Nhân viên đếm mọi nguyên liệu và nhập số còn (đơn vị gốc hoặc đơn vị mua, 1 chữ số thập phân); nguyên liệu tự kiểm soát (gồm trà ủ) báo còn, đã hết, đã dùng như KHO-UC-009 | KHO-BR-019 |',
    '| 5c | Hệ thống | Hệ thống tính chênh = số đếm − còn lại theo hệ thống, hiện lượng chênh và đánh dấu chênh vượt mức cho phép (xem DOC-04 KHO-BR-015) | KHO-BR-019, KHO-BR-002 |',
    '| 5d | ACT-002 | Nhân viên chọn lý do theo danh sách cho nguyên liệu có chênh khác 0; chênh vượt mức thì lý do luôn bắt buộc | KHO-BR-002 |',
    '| 5e | Hệ thống | Hệ thống lưu số đếm, chênh, lý do, người, giờ đếm cùng ca ở trạng thái chờ xác nhận; chưa điều chỉnh tồn (KHO-UC-004/AF-4) | KHO-BR-019 |',
]
s = nl.join(lines)
s = rep(s, 'Hệ thống lập báo cáo ca: số đơn, doanh thu theo món, theo hình thức, theo cách trả, khoản chi, lệch; báo cáo ngày gộp các báo cáo ca ở TT-UC-004',
        'Hệ thống lập báo cáo ca: số đơn, doanh thu theo món, theo hình thức, theo cách trả, khoản chi, lệch; phần số lượng: bán ra theo món, đã dùng, còn lại, số đếm, chênh, lý do của từng nguyên liệu (không có tiền vốn); báo cáo ngày gộp các báo cáo ca ở TT-UC-004')
s = rep(s, 'hoặc có mặt hàng đã tới lịch đếm mà chưa đối soát (đợt 2) |', 'hoặc có mặt hàng đã tới lịch đếm mà chưa đối soát |')
s = chen_sau(s, 'AF-4', [
    '| AF-5 | 6 | Còn nguyên liệu chưa đếm ở bảng số lượng | Hệ thống nhắc số nguyên liệu chưa đếm; nhân viên đếm tiếp (bước 5b) hoặc vẫn xác nhận chốt; nguyên liệu chưa đếm không có số đếm, tồn không đổi (xem DOC-04 KHO-BR-019; CR-026 câu D) | Bước 6 |',
    '| AF-6 | 5a | Còn món Chờ pha | Hệ thống nhắc pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết; vẫn cho đếm và chốt ca (đề xuất, DOC-04 câu 46) | Bước 5b |',
], '### TT-UC-002', '### TT-UC-003')
s = chen_sau(s, 'EF-3', '| EF-4 | 5d | Nguyên liệu có chênh vượt mức mà chưa có lý do | Không lưu số đếm của nguyên liệu đó; nhân viên chọn lý do, hoặc xoá số đếm (coi như chưa đếm, AF-5) | Quay lại bước 5d |', '### TT-UC-002', '### TT-UC-003')
# TT-UC-004
s = rep(s, '| Tác nhân phụ | ACT-002 (khi được cấp quyền xem báo cáo mọi ca) |',
        '| Tác nhân phụ | ACT-002 (xem số lượng đã bán theo món và doanh thu không cần cấp quyền; phần còn lại khi được cấp quyền xem báo cáo mọi ca) |')
s = rep(s, '| Điều kiện trước (Precondition) | Người đăng nhập là quản trị hoặc có quyền xem báo cáo mọi ca (xem DOC-04 CA-BR-003 việc 16) |',
        '| Điều kiện trước (Precondition) | Đã đăng nhập. Phần số lượng đã bán và doanh thu: mọi người (CR-026 câu E); phần còn lại: quản trị hoặc người có quyền xem báo cáo mọi ca (xem DOC-04 CA-BR-003 việc 16, TT-BR-006; đề xuất, DOC-04 câu 47) |')
s = rep(s, '| 1 | ACT-001 | Quản trị chọn ngày | |', '| 1 | ACT-001 | Quản trị (hoặc nhân viên) chọn ngày | |')
s = rep(s, 'theo cách trả, tổng giá gốc món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm | TT-BR-006 |',
        'theo cách trả, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm; không có giá vốn, lãi (xem DOC-04 CA-BR-010) | TT-BR-006 |')
s = chen_sau(s, 'AF-2', '| AF-3 | 3 | Người đăng nhập không có quyền xem báo cáo mọi ca | Hệ thống chỉ hiện số lượng đã bán theo món và doanh thu (theo món, theo hình thức, theo cách trả); ẩn khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm (đề xuất, DOC-04 câu 47; CR-026 câu E) | Kết thúc |', '### TT-UC-004', '### TT-UC-005')
s = rep(s, '| EF-1 | 1 | Người đăng nhập không có quyền xem báo cáo mọi ca | Từ chối, ghi nhật ký (xem DOC-04 CA-BR-003) | Điều kiện sau khi thất bại |',
        '| EF-1 | 1 | Chưa đăng nhập | Không hiện báo cáo, yêu cầu đăng nhập (CA-UC-001) | Điều kiện sau khi thất bại |')
# CA-UC-006
s = rep(s, '| 2    | Hệ thống | Hệ thống hiện từng quyền cấp được và trạng thái đang cấp hay không (xem DOC-04 CA-BR-003, CA-BR-007) |',
        '| 2    | Hệ thống | Hệ thống hiện từng quyền cấp được (17 việc; việc 14 là "xem tiền vốn", mặc định không ai có) và trạng thái đang cấp hay không (xem DOC-04 CA-BR-003, CA-BR-006, CA-BR-007, CA-BR-010) |')
# KHO-UC-001
s = rep(s, '| ACT-002 (khi được giao đi mua, hoặc được cấp quyền nhập hàng thì tự ghi phiếu) ',
        '| ACT-002 (khi được giao đi mua, hoặc được cấp quyền nhập hàng thì tự ghi phiếu; người có quyền nhập hàng mà không có việc 14 chỉ ghi số lượng và tổng tiền đã trả, không thấy đơn giá tính ra, giá vốn, lãi; xem DOC-04 CA-BR-010; CR-026 câu A) ')
s = rep(s, '| 4    | Hệ thống | Hệ thống hiện lượng quy đổi và đơn giá để quản trị xem lại ',
        '| 4    | Hệ thống | Hệ thống hiện lượng quy đổi để người nhập xem lại; đơn giá theo đơn vị gốc chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010) ')
s = chen_sau(s, 'AF-3', '| AF-4 | 1 | Người có quyền nhập hàng xem lại phiếu nhập cũ | Hệ thống hiện phiếu: mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng; không hiện đơn giá, giá vốn, lãi với người không có việc 14. Sửa tổng tiền đã trả của dòng nhập thì ghi dòng điều chỉnh tiền kèm lý do, không sửa dòng cũ (xem DOC-04 KHO-BR-001, CA-BR-010; CR-026 câu B, H) | Kết thúc |', '### KHO-UC-001', '### KHO-UC-002')
s = rep(s, '| Không sửa dòng cũ; quản trị ghi dòng điều chỉnh kèm lý do | Kết thúc (KHO-BR-001) |',
        '| Không sửa dòng cũ; người có quyền nhập hàng ghi dòng điều chỉnh (lượng hoặc tổng tiền) kèm lý do | Kết thúc (KHO-BR-001) |')
# KHO-UC-003
s = rep(s, 'tính lượng nguyên liệu bị trừ (theo công thức nếu là món) và giá trị ',
        'tính lượng nguyên liệu bị trừ (theo công thức nếu là món) và giá trị; giá trị chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010) ')
# KHO-UC-004
s = rep(s, '| ACT-002 (đếm khi được giao; làm và chốt đối soát khi được cấp quyền) ',
        '| ACT-002 (đếm mọi nguyên liệu khi chốt ca ở TT-UC-002, không cần quyền; làm, chốt đối soát và xác nhận số đếm của ca khi được cấp quyền đối soát) ')
s = rep(s, 'không theo mốc ngày cố định (TT-UC-002/AF-4; xem DOC-04 KHO-BR-012; CR-014) ',
        'không theo mốc ngày cố định (TT-UC-002/AF-4; xem DOC-04 KHO-BR-012; CR-014); có số đếm khi chốt ca chờ xác nhận (TT-UC-002 bước 5e; KHO-BR-019) ')
s = rep(s, 'Nguyên liệu loại "nhân viên tự kiểm soát" không nằm trong đối soát này,',
        'Nguyên liệu loại "nhân viên tự kiểm soát" (gồm trà ủ, CR-026 câu C) không nằm trong đối soát này,')
s = rep(s, '| 4    | Hệ thống | Hệ thống quy đổi và tính chênh lệch từng mặt hàng so với tồn tính ',
        '| 4    | Hệ thống | Hệ thống quy đổi và tính chênh lệch từng mặt hàng so với tồn tính; chênh quy ra tiền theo lô đang dùng chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010; CR-026 câu F) ')
s = chen_sau(s, 'AF-3', '| AF-4 | 2 | Có số đếm khi chốt ca đang chờ xác nhận | Hệ thống đưa số đếm mới nhất của từng nguyên liệu (ca, giờ đếm, người đếm, chênh, lý do nhân viên đã chọn) vào danh sách; người có quyền đối soát xem, giữ hoặc đổi lý do, hoặc đếm lại; khi xác nhận, chênh tính theo tồn tính tại giờ đếm của ca; số đếm cũ hơn của cùng nguyên liệu chỉ lưu (đề xuất, DOC-04 câu 46) (xem DOC-04 KHO-BR-019, KHO-BR-011) | Bước 5 |', '### KHO-UC-004', '### KHO-UC-005')
# KHO-UC-009
s = rep(s, '| Kích hoạt (Trigger) | Thường khi kết thúc ngày bán; mỗi lần chốt ca hệ thống nhắc nếu còn nguyên liệu chưa báo kể từ lần báo trước, không chặn (TT-UC-002/AF-4; CR-014) |',
        '| Kích hoạt (Trigger) | Thường khi kết thúc ngày bán; mỗi lần chốt ca hệ thống nhắc nếu còn nguyên liệu chưa báo kể từ lần báo trước, không chặn (TT-UC-002/AF-4; CR-014); báo được ngay trong bảng số lượng khi chốt ca (TT-UC-002 bước 5b). Trà ủ tính là nguyên liệu tự kiểm soát (CR-026 câu C) |')
# Đợt trong phần đặc tả (dòng "| Đợt | 2 |") của KHO-UC-001, 003, 004, 008, 009
for uc in ['KHO-UC-001', 'KHO-UC-003', 'KHO-UC-004', 'KHO-UC-008', 'KHO-UC-009']:
    lines = s.split('\n')
    a = next(i for i, l in enumerate(lines) if l.startswith(f'### {uc} '))
    b = next(i for i in range(a + 1, len(lines)) if lines[i].startswith('### '))
    hit = [i for i in range(a, b) if re.match(r'\| Đợt\s+\| 2\s+\|', lines[i])]
    assert len(hit) == 1, uc
    lines[hit[0]] = '| Đợt | 1 (CR-026) |'
    s = '\n'.join(lines)
ghi('DOC-05-use-cases.md', s)

# ============================================================ DOC-06
s = doc('DOC-06-srs.md')
s = rep(s, '| 0.6 | 2026-12-07 | Draft | BA-06 | mvp |', '| 0.7 | 2026-12-07 | Draft | BA-06 | mvp |')
s = rep(s, '> Bản 0.6 (2026-12-07): chủ quán chốt lại',
        '> Bản 0.7 (2026-12-07): áp CR-026 (DOC-18, Approved 2026-12-07; chủ quán duyệt trong chat: "Duyệt, áp luôn"). 34 FR Must kho (KHO-FR-001 … 008, 010 … 024, 027 … 036, 039), KHO-FR-026 và TT-FR-007 đổi Đợt 2 → 1; tiền vốn chỉ quản trị và người có việc 14 (MENU-FR-019, 020, 021, KHO-FR-006, 007, 010, 015, 050, CA-FR-031, 033; mới CA-FR-036); bảng số lượng khi chốt ca (TT-FR-016, 018 sửa; mới TT-FR-026 … 030); báo cáo ngày cho nhân viên (TT-FR-025); xác nhận số đếm của ca và chênh quy ra tiền (mới KHO-FR-054 … 056); xem lại, sửa tổng tiền phiếu nhập cũ (mới KHO-FR-057). Biên tập, giữ `ok`: DON-FR-063 (bỏ phần ẩn tiền mặt dự kiến, câu 34 DOC-05), DON-FR-019 (chữ "giá gốc" → "giá niêm yết"). Mục `ok` có nội dung đổi → `hỏi lại` kèm lý do (`bang-chung/BA-06/12-ap-cr026.md`). Thêm câu 19, 20 mục 7.\n> Bản 0.6 (2026-12-07): chủ quán chốt lại')
s = rep(s, '| 4 | Khoản chi, chốt ca, báo cáo ca, báo cáo ngày, tài khoản nhận chuyển khoản, tự xác nhận chuyển khoản | TT-FR-001 … TT-FR-025 | |',
        '| 4 | Khoản chi, chốt ca (gồm bảng số lượng), báo cáo ca, báo cáo ngày, tài khoản nhận chuyển khoản, tự xác nhận chuyển khoản | TT-FR-001 … TT-FR-030 | |')
s = rep(s, '| 5 | Đăng nhập, mở ca, tài khoản, lịch sử thao tác, danh sách lý do, cấp quyền | CA-FR-001 … CA-FR-035 | |',
        '| 5 | Đăng nhập, mở ca, tài khoản, lịch sử thao tác, danh sách lý do, cấp quyền, ẩn tiền vốn | CA-FR-001 … CA-FR-036 | |')
s = rep(s, '| 6 | Nhập hàng, trừ kho, hao hụt, đối soát, mức cho phép, báo cuối ngày, bán thành phẩm, cảnh báo sắp hết | KHO-FR-001 … KHO-FR-053 | |',
        '| 6 | Nhập hàng, trừ kho, hao hụt, đối soát (gồm xác nhận số đếm khi chốt ca), mức cho phép, báo cuối ngày, bán thành phẩm, cảnh báo sắp hết | KHO-FR-001 … KHO-FR-057 | |')
s = rep(s, '| 11 | FR phụ thuộc CR chưa duyệt: không còn; CR-013 … CR-025 đã duyệt và áp | Mục 3.4 | |', '| 11 | FR phụ thuộc CR chưa duyệt: không còn; CR-013 … CR-026 đã duyệt và áp | Mục 3.4 | |')
s = rep(s, '- Dựa trên: DOC-03 phiên bản 1.7, DOC-04 phiên bản 0.8, DOC-05 phiên bản 0.9, DOC-19 phiên bản 0.10',
        '- Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.9, DOC-05 phiên bản 0.10, DOC-19 phiên bản 0.10 (chưa vẽ lại theo CR-026)')
s = rep(s, 'CR-001 … CR-025 ở DOC-18 (Approved, đã áp ở DOC-03/04/05;', 'CR-001 … CR-026 ở DOC-18 (Approved, đã áp ở DOC-03/04/05; CR-026 chưa vẽ ở DOC-19;')
s = rep(s, '- ACT-001 Quản trị (chủ quán): toàn quyền; 6 việc chỉ quản trị làm (DOC-04 CA-BR-007).',
        '- ACT-001 Quản trị (chủ quán): toàn quyền, gồm xem tiền vốn; 6 việc chỉ quản trị làm (DOC-04 CA-BR-007).')
s = rep(s, '- ACT-002 Nhân viên (cả chủ quán khi đứng ca): bán, thu, pha, ghi hao hụt, chốt ca; làm việc của quản trị khi được cấp quyền.',
        '- ACT-002 Nhân viên (cả chủ quán khi đứng ca): bán, thu, pha, ghi hao hụt, chốt ca và đếm nguyên liệu khi chốt ca; không thấy tiền vốn trừ khi được cấp việc 14 "xem tiền vốn" (DOC-04 CA-BR-010); làm việc của quản trị khi được cấp quyền.')
s = rep(s, '- C-001 ngân sách: vốn quán đang vượt trần 100 triệu, ưu tiên thiết bị sẵn có.',
        '- C-001 ngân sách: vốn quán đang vượt trần 100 triệu, ưu tiên thiết bị sẵn có; cân điện tử để đếm theo g có thể bổ sung sau (CR-026, chưa báo giá).')

B, E = '### 3.1', '### 3.2'
TIEN = 'chỉ quản trị và người có việc 14 "xem tiền vốn" thấy (CA-BR-010, CR-026)'
s = dong(s, 'MENU-FR-019', ghep(cot(1, lambda v: rep(v, 'đơn giá gốc', 'đơn giá theo đơn vị gốc') + '; kết quả ' + TIEN),
                                cot(4, lambda v: v + ', CA-BR-010'), dat_duyet('giá vốn chỉ người có việc 14 xem')), B, E)
s = dong(s, 'MENU-FR-020', ghep(cot(1, lambda v: v + '; ' + TIEN), cot(4, lambda v: v + ', CA-BR-010'), dat_duyet('chỉ người có việc 14 xem')), B, E)
s = dong(s, 'MENU-FR-021', ghep(cot(1, lambda v: v + '; ' + TIEN), cot(4, lambda v: v + ', CA-BR-010'), dat_duyet('chỉ người có việc 14 xem')), B, E)
s = dong(s, 'DON-FR-019', cot(1, lambda v: rep(v, 'với giá gốc (gồm giá cộng thêm), khoản giảm bằng giá gốc', 'với giá niêm yết (gồm giá cộng thêm), khoản giảm bằng giá niêm yết')), B, E)
s = dong(s, 'DON-FR-063', ghep(cot(1, lambda v: rep(v, '; ai được xem tiền mặt dự kiến: câu 34 DOC-05', '; mọi người đang đăng nhập đều xem được tiền mặt dự kiến (DOC-05 câu 34)')),
                               cot(3, lambda v: rep(v, ', DON-UC-007#EF-2', ''))), B, E)
s = dong(s, 'TT-FR-007', ghep(cot(7, '1'), dat_duyet('gợi ý ghi phiếu nhập từ đợt 1')), B, E)
s = dong(s, 'TT-FR-016', ghep(cot(1, lambda v: v + '; kèm bảng số lượng của ca (số đếm, chênh, lý do của từng nguyên liệu đã đếm, KHO-BR-019)'),
                              cot(4, lambda v: v + ', KHO-BR-019'), dat_duyet('ca đã chốt lưu kèm bảng số lượng')), B, E)
s = dong(s, 'TT-FR-018', ghep(cot(1, lambda v: rep(v, 'tổng giá gốc món tặng', 'tổng giá niêm yết món tặng') + '; phần số lượng: bán ra theo món, đã dùng, còn lại, số đếm, chênh, lý do của từng nguyên liệu; không có giá vốn, lãi (CA-BR-010)'),
                              cot(4, lambda v: v + ', KHO-BR-019, CA-BR-010'), cot(8, lambda v: v + ', KHO-BRD-009'),
                              dat_duyet('báo cáo ca thêm phần số lượng; "giá gốc" → "giá niêm yết"')), B, E)
s = dong(s, 'TT-FR-025', ghep(cot(1, lambda v: rep(v, 'tổng giá gốc món tặng', 'tổng giá niêm yết món tặng').replace('(DOC-06 câu 5, CR-017)', '(DOC-06 câu 5, CR-017); người không có việc 16 chỉ thấy số lượng đã bán theo món và doanh thu (CR-026 câu E; đề xuất, DOC-04 câu 47); không có giá vốn, lãi (CA-BR-010)')),
                              cot(3, lambda v: v + ', TT-UC-004#AF-3'), cot(4, lambda v: v + ', CA-BR-010'),
                              dat_duyet('nhân viên xem số lượng đã bán và doanh thu, câu E')), B, E)
s = chen_sau(s, 'TT-FR-025', [
    '| TT-FR-026 | Hệ thống phải hiện khi chốt ca bảng số lượng của ca: số bán ra theo món (gồm dòng tặng) và, với từng nguyên liệu, số đã dùng trong ca (theo công thức, ngoài công thức, làm lại) và số còn lại theo hệ thống tại lúc đếm; không hiện số tiền nào | Must | TT-UC-002#5a | KHO-BR-019, CA-BR-010 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |',
    '| TT-FR-027 | Hệ thống phải nhận số đếm của từng nguyên liệu (đơn vị gốc hoặc đơn vị mua, 1 chữ số thập phân, không âm), quy đổi về đơn vị gốc, tính chênh bằng số đếm trừ số còn lại theo hệ thống, hiện lượng chênh và đánh dấu chênh vượt mức cho phép theo KHO-BR-015 | Must | TT-UC-002#5b, TT-UC-002#5c | KHO-BR-019, KHO-BR-015 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |',
    '| TT-FR-028 | Hệ thống phải bắt chọn lý do cho nguyên liệu có chênh vượt mức (không lưu số đếm của nguyên liệu đó khi chưa có lý do); chênh khác 0 trong mức thì bắt lý do theo cài đặt của loại "chênh số đếm khi chốt ca" (mặc định bật; đề xuất, DOC-04 câu 46) | Must | TT-UC-002#5d, TT-UC-002#EF-4 | KHO-BR-019, KHO-BR-002, CA-BR-005 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |',
    '| TT-FR-029 | Hệ thống phải lưu số đếm, chênh, lý do, người, giờ đếm cùng ca ở trạng thái "chờ xác nhận" mà không ghi dòng điều chỉnh kho; còn nguyên liệu chưa đếm thì nhắc số nguyên liệu chưa đếm và vẫn cho chốt ca | Must | TT-UC-002#5e, TT-UC-002#AF-5 | KHO-BR-019 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |',
    '| TT-FR-030 | Hệ thống phải nhắc pha xong hoặc huỷ món Chờ pha trước khi đếm ở bảng số lượng, vẫn cho đếm và chốt ca (đề xuất, DOC-04 câu 46) | Should | TT-UC-002#AF-6 | KHO-BR-019 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |',
], B, E)
s = dong(s, 'CA-FR-031', ghep(cot(1, lambda v: rep(v, '(17 việc ở DOC-04 CA-BR-003; khi áp CR-013 việc 4 đổi thành "mở bán lại", báo hết thì ai cũng làm được)',
                                                    '(17 việc ở DOC-04 CA-BR-003; việc 4 "mở bán lại", báo hết thì ai cũng làm được; việc 14 "xem tiền vốn", tài khoản mới chưa có, CR-026)')),
                              dat_duyet('việc 14 đổi tên "xem tiền vốn"')), B, E)
s = dong(s, 'CA-FR-033', ghep(cot(1, lambda v: rep(v, 'thuộc 17 việc của quản trị,', 'thuộc 17 việc của quản trị (việc 14 là "xem tiền vốn", CR-026),')),
                              cot(3, lambda v: rep(v, ', TT-UC-004#EF-1', '')),
                              dat_duyet('việc 14 "xem tiền vốn"; TT-UC-004 không còn từ chối, chỉ ẩn phần cần việc 16')), B, E)
s = chen_sau(s, 'CA-FR-035', '| CA-FR-036 | Hệ thống phải ẩn mọi số tiền vốn (giá nhập đã lưu: đơn giá theo đơn vị gốc, giá lô, tiền phiếu nhập cũ; giá vốn món; lãi gộp; tiền nguyên liệu của ly tặng, ly làm lại, hao hụt, dùng ngoài công thức; chênh đối soát quy ra tiền; tiền nguyên liệu tự kiểm soát; báo cáo tiền vốn) trên mọi màn hình, báo cáo, danh sách với người không có vai trò Quản trị và không có việc 14 "xem tiền vốn"; vẫn hiện lượng và số ly; tổng tiền đã trả của dòng nhập vẫn hiện cho người có việc 8 (KHO-FR-057) | Must | CA-UC-006#2, MENU-UC-003, KHO-UC-001#4, KHO-UC-003#4, KHO-UC-004#4 | CA-BR-010, CA-BR-003 | KHO-SCR-001, KHO-SCR-002, KHO-SCR-003, TT-SCR-002 | Kiểm thử | 1 | CA-UC-006, CA-BRD-003, CR-026 | |', B, E)

KHO_DOI = ['KHO-FR-%03d' % i for i in list(range(1, 9)) + list(range(10, 25)) + list(range(27, 37)) + [39]]
assert len(KHO_DOI) == 34
NOI_DUNG_KHO = {
    'KHO-FR-006': (lambda v: 'Hệ thống phải hiện lượng quy đổi của từng dòng trước khi xác nhận phiếu nhập; đơn giá theo đơn vị gốc chỉ hiện cho quản trị và người có việc 14 (người có việc 8 chỉ nhập số lượng và tổng tiền đã trả; DOC-05 KHO-UC-001; CR-026 câu A)', 'đợt 2 → đợt 1; người có việc 8 không thấy đơn giá'),
    'KHO-FR-007': (lambda v: rep(v, 'lượng gốc, giá nhập, người, giờ)', 'lượng gốc, giá nhập là tổng tiền đã trả của dòng, người, giờ)'), 'đợt 2 → đợt 1; giá nhập là tổng tiền đã trả'),
    'KHO-FR-010': (lambda v: rep(v, '(dòng gốc, lượng chênh tăng hoặc giảm theo đơn vị gốc, lý do, người, giờ)', '(dòng gốc, lượng chênh tăng hoặc giảm theo đơn vị gốc, hoặc tiền chênh của dòng nhập, lý do, người, giờ)'), 'đợt 2 → đợt 1; thêm điều chỉnh tiền của dòng nhập (câu B, H)'),
    'KHO-FR-015': (lambda v: rep(v, 'và giá trị theo đơn giá gốc của lô đang dùng', 'và giá trị (lượng × đơn giá theo đơn vị gốc của lô đang dùng); giá trị chỉ hiện cho quản trị và người có việc 14 (CA-BR-010)'), 'đợt 2 → đợt 1; giá trị chỉ người có việc 14 thấy'),
}
for rid in KHO_DOI + ['KHO-FR-026']:
    fn, ly = NOI_DUNG_KHO.get(rid, (None, 'đợt 2 → đợt 1'))
    fs = [cot(7, '1'), dat_duyet(ly)]
    if fn:
        fs.insert(0, cot(1, fn))
    if rid in ('KHO-FR-006', 'KHO-FR-015'):
        fs.insert(0, cot(4, lambda v: (v + ', CA-BR-010') if v not in ('—', '') else 'CA-BR-010'))
    s = dong(s, rid, ghep(*fs), B, E)
s = dong(s, 'KHO-FR-050', ghep(cot(1, lambda v: v + '; người không có việc 14 chỉ thấy lượng và số ly, không thấy tiền nguyên liệu (CA-BR-010, CR-026)'),
                               cot(4, lambda v: (v + ', CA-BR-010') if v not in ('—', '') else 'CA-BR-010'),
                               dat_duyet('chỉ lượng với người không có việc 14')), B, E)
s = chen_sau(s, 'KHO-FR-053', [
    '| KHO-FR-054 | Hệ thống phải liệt kê cho người có quyền đối soát (việc 9) số đếm khi chốt ca đang chờ xác nhận: số đếm mới nhất của từng nguyên liệu kèm ca, giờ đếm, người đếm, chênh, lý do | Must | KHO-UC-004#AF-4 | KHO-BR-019 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-009, CR-026 | |',
    '| KHO-FR-055 | Hệ thống phải ghi dòng điều chỉnh bằng chênh tính theo tồn tính tại giờ đếm khi người có quyền đối soát xác nhận số đếm của ca, và đánh dấu số đếm cũ hơn của cùng nguyên liệu là "không dùng" (đề xuất, DOC-04 câu 46); chưa xác nhận thì không đổi tồn | Must | KHO-UC-004#AF-4, KHO-UC-004#8 | KHO-BR-019, KHO-BR-011 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-009, CR-026 | |',
    '| KHO-FR-056 | Hệ thống phải hiện chênh đối soát quy ra tiền (lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng) chỉ cho quản trị và người có việc 14 (CR-026 câu F) | Must | KHO-UC-004#4 | CA-BR-010, KHO-BR-011 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005, CR-026 | |',
    '| KHO-FR-057 | Hệ thống phải cho người có việc 8 xem lại phiếu nhập cũ (mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng) và sửa tổng tiền đã trả của dòng nhập bằng dòng điều chỉnh tiền kèm lý do; không hiện đơn giá theo đơn vị gốc, giá vốn, lãi với người không có việc 14 (CR-026 câu B, H) | Must | KHO-UC-001#AF-4 | KHO-BR-001, CA-BR-010 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001, CR-026 | |',
], B, E)
ghi('DOC-06-srs.md', s)
print('xong phần 1')

# ============================================================ DOC-06 phần 2 (đọc lại bản vừa ghi)
with open(os.path.join(TL, 'DOC-06-srs.md'), encoding='utf-8', newline='') as f:
    s = f.read()
s = rep(s, '| TT | 21 | 1 | 3 | 25 |', '| TT | 25 | 2 | 3 | 30 |')
s = rep(s, '| CA | 31 | 4 | 0 | 35 |', '| CA | 32 | 4 | 0 | 36 |')
s = rep(s, '| KHO | 34 | 16 | 3 | 53 |', '| KHO | 38 | 16 | 3 | 57 |')
s = rep(s, '| Cộng | 164 | 28 | 23 | 215 |', '| Cộng | 173 | 29 | 23 | 225 |')
s = rep(s, 'FR nhắc bàn ngồi lâu đã huỷ (câu 9), không tính; dòng và ID giữ ở bảng DON, không dùng lại.',
        'FR nhắc bàn ngồi lâu đã huỷ (câu 9), không tính; dòng và ID giữ ở bảng DON, không dùng lại.\n\nBản 0.7 (CR-026): thêm 9 FR Must (TT-FR-026 … 029, CA-FR-036, KHO-FR-054 … 057) và 1 FR Should (TT-FR-030); 34 FR Must kho, KHO-FR-026 và TT-FR-007 (Should) chuyển đợt 2 → đợt 1.')
B32, E32 = '### 3.2', '### 3.3'
s = rep(s, '| DON-UC-002 | 6 | Ghi giờ xong, người pha; trừ kho từ đợt 2 |', '| DON-UC-002 | 6 | Ghi giờ xong, người pha; trừ kho |')
s = xoa_dong(s, '| DON-UC-007 | EF-2 | Ẩn tiền mặt dự kiến', B32, E32)
s = rep(s, '| TT-UC-001 | AF-2 | Gợi ý ghi phiếu nhập (đợt 2) |', '| TT-UC-001 | AF-2 | Gợi ý ghi phiếu nhập |')
s = rep(s, '| TT-UC-002 | 5 | Tính lệch | TT-FR-013 |',
        '| TT-UC-002 | 5 | Tính lệch | TT-FR-013 |\n'
        '| TT-UC-002 | 5a | Hiện bảng số lượng: bán ra, đã dùng, còn lại; không có tiền | TT-FR-026 |\n'
        '| TT-UC-002 | 5b | Nhận số đếm, quy đổi | TT-FR-027 |\n'
        '| TT-UC-002 | 5c | Tính chênh, đánh dấu vượt mức | TT-FR-027 |\n'
        '| TT-UC-002 | 5d | Bắt lý do khi chênh | TT-FR-028 |\n'
        '| TT-UC-002 | 5e | Lưu số đếm chờ xác nhận, chưa điều chỉnh tồn | TT-FR-029 |')
s = rep(s, '| TT-UC-002 | AF-4 | Nhắc báo cuối ngày, đối soát chưa làm; không chặn chốt ca | KHO-FR-039, KHO-FR-026 |',
        '| TT-UC-002 | AF-4 | Nhắc báo cuối ngày, đối soát chưa làm; không chặn chốt ca | KHO-FR-039, KHO-FR-026 |\n'
        '| TT-UC-002 | AF-5 | Nhắc nguyên liệu chưa đếm; vẫn cho chốt | TT-FR-029 |\n'
        '| TT-UC-002 | AF-6 | Nhắc món Chờ pha trước khi đếm | TT-FR-030 |')
s = rep(s, '| TT-UC-002 | EF-3 | Không cho chốt khi còn lỗi tạm thời; đóng lỗi | TT-FR-010, DON-FR-037 |',
        '| TT-UC-002 | EF-3 | Không cho chốt khi còn lỗi tạm thời; đóng lỗi | TT-FR-010, DON-FR-037 |\n'
        '| TT-UC-002 | EF-4 | Không lưu số đếm vượt mức chưa có lý do | TT-FR-028 |')
s = rep(s, '| TT-UC-004 | AF-2 | Ghi ca còn Đang mở là chưa chốt, không cộng | TT-FR-025 |\n| TT-UC-004 | EF-1 | Từ chối người không có quyền xem báo cáo mọi ca | CA-FR-033 |',
        '| TT-UC-004 | AF-2 | Ghi ca còn Đang mở là chưa chốt, không cộng | TT-FR-025 |\n| TT-UC-004 | AF-3 | Người không có việc 16 chỉ thấy số lượng đã bán và doanh thu | TT-FR-025 |\n| TT-UC-004 | EF-1 | Yêu cầu đăng nhập | CA-FR-001 |')
s = rep(s, '| CA-UC-006 | 2 | Hiện quyền cấp được và trạng thái | CA-FR-031 |', '| CA-UC-006 | 2 | Hiện quyền cấp được và trạng thái; việc 14 "xem tiền vốn" ẩn tiền vốn ở mọi màn | CA-FR-031, CA-FR-036 |')
s = rep(s, '| KHO-UC-001 | 4 | Hiện lượng quy đổi, đơn giá | KHO-FR-006 |', '| KHO-UC-001 | 4 | Hiện lượng quy đổi; đơn giá chỉ cho người có việc 14 | KHO-FR-006, CA-FR-036 |')
s = rep(s, '| KHO-UC-001 | AF-3 | Cộng đồ sạch khi nhập đồ dùng lại | KHO-FR-009 |', '| KHO-UC-001 | AF-3 | Cộng đồ sạch khi nhập đồ dùng lại | KHO-FR-009 |\n| KHO-UC-001 | AF-4 | Xem lại phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh | KHO-FR-057, KHO-FR-010 |')
s = rep(s, '| KHO-UC-003 | 4 | Kiểm lý do theo cài đặt, tính lượng và giá trị | CA-FR-030, KHO-FR-015 |', '| KHO-UC-003 | 4 | Kiểm lý do theo cài đặt, tính lượng và giá trị (giá trị chỉ cho người có việc 14) | CA-FR-030, KHO-FR-015, CA-FR-036 |')
s = rep(s, '| KHO-UC-004 | 4 | Quy đổi, tính chênh lệch | KHO-FR-020 |', '| KHO-UC-004 | 4 | Quy đổi, tính chênh lệch; chênh quy ra tiền chỉ cho người có việc 14 | KHO-FR-020, KHO-FR-056 |')
s = rep(s, '| KHO-UC-004 | AF-3 | Ghi huỷ bán thành phẩm hết hạn | KHO-FR-025 |', '| KHO-UC-004 | AF-3 | Ghi huỷ bán thành phẩm hết hạn | KHO-FR-025 |\n| KHO-UC-004 | AF-4 | Liệt kê và xác nhận số đếm khi chốt ca | KHO-FR-054, KHO-FR-055 |')

# 3.3
s = rep(s, 'Chi tiết của mọi FR mức Must (164 FR)', 'Chi tiết của mọi FR mức Must (173 FR)')
s = rep(s, 'đơn Hoàn tất khi mọi món xong; từ đợt 2 có dòng dùng nguyên liệu.', 'đơn Hoàn tất khi mọi món xong; có dòng dùng nguyên liệu.')
s = rep(s, '| DON-FR-019 | Món tặng, loại tặng | Ghi giá gốc,', '| DON-FR-019 | Món tặng, loại tặng | Ghi giá niêm yết,')
s = rep(s, '| Chưa mở ca → "Chưa mở ca"; người không được xem (câu 34 DOC-05) → ẩn ô |', '| Chưa mở ca → "Chưa mở ca" |')
s = rep(s, '- Điều kiện sau: ca Đã chốt, không nhận bản ghi mới; báo cáo ca lưu được xem lại.',
        '- Điều kiện sau: ca Đã chốt, không nhận bản ghi mới; báo cáo ca lưu được xem lại; bảng số lượng (số đếm, chênh, lý do) lưu ở trạng thái chờ xác nhận.')
s = rep(s, '| TT-FR-016 | Số liệu ca đã qua kiểm | Ghi ca Đã chốt | Ca Đã chốt |', '| TT-FR-016 | Số liệu ca đã qua kiểm, bảng số lượng | Ghi ca Đã chốt kèm bảng số lượng | Ca Đã chốt |')
s = rep(s, '| TT-FR-018 | Dữ liệu ca đã chốt | Lập báo cáo theo TT-BR-004, tổng giá gốc món tặng (DOC-05 câu 20) | Báo cáo ca xem được trên TT-SCR-002 | — |',
        '| TT-FR-018 | Dữ liệu ca đã chốt | Lập báo cáo theo TT-BR-004, tổng giá niêm yết món tặng (DOC-05 câu 20), phần số lượng (KHO-BR-019); không có tiền vốn (CA-BR-010) | Báo cáo ca xem được trên TT-SCR-002 | — |')
s = rep(s, '| TT-FR-020 | Việc chốt bị ngắt | Không ghi số đếm; ca giữ Đang mở | Ca Đang mở | — |',
        '| TT-FR-020 | Việc chốt bị ngắt | Không ghi số đếm; ca giữ Đang mở | Ca Đang mở | — |\n'
        '| TT-FR-026 | Ca đang chốt, dòng món đã xong, dòng dùng nguyên liệu, tồn tính | Cộng bán ra theo món; cộng đã dùng, lấy còn lại theo hệ thống từng nguyên liệu (KHO-BR-019) | Bảng số lượng trên TT-SCR-002, không có tiền | — |\n'
        '| TT-FR-027 | Số đếm, đơn vị | Quy đổi về đơn vị gốc; chênh = số đếm − còn lại; so mức theo KHO-BR-015 | Lượng chênh, dấu vượt mức | Sai → "Số không hợp lệ." |\n'
        '| TT-FR-028 | Nguyên liệu có chênh, lý do | Kiểm lý do: vượt mức luôn bắt buộc; trong mức theo cài đặt loại "chênh số đếm khi chốt ca" | Cho hoặc không cho lưu số đếm của nguyên liệu đó | "Chọn lý do." |\n'
        '| TT-FR-029 | Số đếm đã qua kiểm | Lưu cùng ca, trạng thái "chờ xác nhận"; không ghi dòng điều chỉnh; đếm số nguyên liệu chưa đếm | Số đếm chờ xác nhận; lời nhắc nguyên liệu chưa đếm | — (không chặn chốt ca; câu chữ lời nhắc: đề xuất) |')
s = rep(s, '| CA-FR-031 | Nhân viên | Đọc 17 quyền và trạng thái |', '| CA-FR-031 | Nhân viên | Đọc 17 quyền (việc 14 "xem tiền vốn") và trạng thái |')
s = rep(s, '| CA-FR-034 | Thao tác thuộc 6 việc riêng quản trị | Kiểm vai trò Quản trị | Cho hoặc từ chối, ghi nhật ký | "Chỉ Quản trị được cấp quyền." |',
        '| CA-FR-034 | Thao tác thuộc 6 việc riêng quản trị | Kiểm vai trò Quản trị | Cho hoặc từ chối, ghi nhật ký | "Chỉ Quản trị được cấp quyền." |\n'
        '| CA-FR-036 | Màn hình, báo cáo, danh sách có tiền vốn; người đăng nhập | Kiểm vai trò Quản trị hoặc việc 14 đang hiệu lực (CA-BR-010) | Hiện hoặc ẩn ô, cột, tổng có tiền vốn; lượng vẫn hiện | — (ẩn, không báo lỗi) |')
s = rep(s, '#### Nhóm KHO-UC-001 — Nhập hàng (đợt 2)', '#### Nhóm KHO-UC-001 — Nhập hàng')
s = rep(s, '| KHO-FR-006 | Các dòng đã quy đổi | Tính đơn giá gốc = tiền / lượng gốc | Bảng xem trước | — |',
        '| KHO-FR-006 | Các dòng đã quy đổi | Tính đơn giá theo đơn vị gốc = tổng tiền / lượng gốc | Bảng xem trước: lượng quy đổi; đơn giá chỉ cho người có việc 14 (CA-FR-036) | — |')
s = rep(s, '| KHO-FR-010 | Dòng gốc, lượng chênh, lý do |', '| KHO-FR-010 | Dòng gốc, lượng chênh hoặc tiền chênh, lý do |')
s = rep(s, '| KHO-FR-010 | Dòng gốc, lượng chênh hoặc tiền chênh, lý do | Ghi dòng điều chỉnh (loại luôn bắt buộc lý do) | Dòng điều chỉnh | "Chọn lý do." |',
        '| KHO-FR-010 | Dòng gốc, lượng chênh hoặc tiền chênh, lý do | Ghi dòng điều chỉnh (loại luôn bắt buộc lý do) | Dòng điều chỉnh | "Chọn lý do." |\n'
        '| KHO-FR-057 | Phiếu nhập cũ; tổng tiền mới của dòng, lý do | Hiện mặt hàng, số lượng, đơn vị mua, tổng tiền; sửa tổng tiền qua KHO-FR-010 | Phiếu xem lại; dòng điều chỉnh tiền | Không có quyền việc 8 → "Bạn không có quyền làm việc này." |')
s = rep(s, '#### Nhóm trừ kho khi pha xong (DON-UC-002 bước 6, đợt 2)', '#### Nhóm trừ kho khi pha xong (DON-UC-002 bước 6)')
s = rep(s, '| KHO-FR-015 | Dòng chờ lưu | Tính lượng, giá trị theo lô đang dùng | Lượng và giá trị | — |', '| KHO-FR-015 | Dòng chờ lưu | Tính lượng, giá trị theo lô đang dùng | Lượng; giá trị chỉ cho người có việc 14 (CA-FR-036) | — |')
s = rep(s, '| KHO-FR-024 | Đối soát đã xác nhận | Lưu biên bản | Biên bản xem lại được | — |',
        '| KHO-FR-024 | Đối soát đã xác nhận | Lưu biên bản | Biên bản xem lại được | — |\n'
        '| KHO-FR-054 | Số đếm khi chốt ca chờ xác nhận | Lấy số đếm mới nhất của từng nguyên liệu | Danh sách trên KHO-SCR-003 (ca, giờ đếm, người, chênh, lý do) | — |\n'
        '| KHO-FR-055 | Lệnh xác nhận, số đếm của ca | Tính chênh theo tồn tính tại giờ đếm; ghi dòng điều chỉnh (KHO-BR-011); số đếm cũ hơn → "không dùng" | Tồn tính điều chỉnh | Mất điện giữa chừng → không lưu nửa (NFR-A04) |\n'
        '| KHO-FR-056 | Chênh lệch, lô đang dùng, người đăng nhập | Lượng chênh × đơn giá theo đơn vị gốc; kiểm việc 14 (CA-FR-036) | Chênh quy ra tiền hoặc ẩn | — |')
s = rep(s, '- Điều kiện trước: người đăng nhập có quyền xem mọi báo cáo ca (CA-BR-003 việc 16).\n- Điều kiện sau: không đổi dữ liệu.',
        '- Điều kiện trước: đã đăng nhập; phần ngoài số lượng đã bán và doanh thu cần quyền xem mọi báo cáo ca (CA-BR-003 việc 16; CR-026 câu E).\n- Điều kiện sau: không đổi dữ liệu.')
s = rep(s, '| Báo cáo ngày | Ngày không có ca → ghi "không có ca";', '| Báo cáo ngày (người không có việc 16: chỉ số lượng đã bán và doanh thu) | Ngày không có ca → ghi "không có ca";')
# 3.4
s = rep(s, 'Hiện không còn FR nào phụ thuộc CR chưa duyệt.',
        'CR-026 được chủ quán duyệt ngày 2026-12-07 ("Duyệt, áp luôn") và đã áp vào DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 chưa vẽ lại.\nHiện không còn FR nào phụ thuộc CR chưa duyệt.')
# 4.2
s = rep(s, 'Không bắt buộc máy quét hay ngăn kéo tiền.', 'Không bắt buộc máy quét hay ngăn kéo tiền. Cân điện tử để đếm theo g khi đối soát có thể bổ sung sau, chưa báo giá (C-001; CR-026 câu F); không nối với phần mềm, nhân viên nhập số cân bằng tay.')
# 7
s = chen_sau(s, '18', [
    '| 19 | Sửa tổng tiền đã trả của dòng nhập cũ (KHO-FR-057): giá lô tính lại từ giờ ghi dòng điều chỉnh, giá vốn của các ly đã bán trước đó giữ nguyên? Đề xuất: đúng | KHO-FR-057, KHO-FR-010, MENU-FR-019 | SH chủ quán | trước đợt 1 | | |',
    '| 20 | Chênh đối soát quy ra tiền (KHO-FR-056) tính theo đơn giá của lô đang dùng tại giờ đếm? Đề xuất: đúng | KHO-FR-056, KHO-BR-011 | SH chủ quán | trước đợt 1 | | |',
], '## 7.', '## 8.')
ghi('DOC-06-srs.md', s)
print('xong DOC-06 phần 2')

# ============================================================ DOC-18 (CRLF, giữ phiên bản)
s = doc('DOC-18-change-request.md')
assert '\r\n' in s
s = rep(s, 'CR-026 vẫn Proposed, chưa áp; D1, D2, H đã chốt; chờ chủ quán duyệt CR-026.\r\n',
        'CR-026 vẫn Proposed, chưa áp; D1, D2, H đã chốt; chờ chủ quán duyệt CR-026.\r\n'
        'Ngày 2026-12-07 (sau cùng): chủ quán duyệt CR-026 trong chat ("Duyệt, áp luôn") → Approved; đã áp vào DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 chưa vẽ lại; chưa Implemented. Chi tiết: `bang-chung/BA-06/12-ap-cr026.md`.\r\n')
THEM_TRACE = ', KHO-BRD-009, CA-BR-010, KHO-BR-019, CA-BR-005, TT-BR-006, MENU-BR-006, DON-BR-007, DON-BR-008, TT-FR-007, TT-FR-026, TT-FR-027, TT-FR-028, TT-FR-029, TT-FR-030, CA-FR-036, KHO-FR-054, KHO-FR-055, KHO-FR-056, KHO-FR-057'
def cr026(o):
    o[5], o[6], o[7] = 'Approved', 'Chủ quán', '2026-12-07'
    o[8] = o[8] + THEM_TRACE
    assert o[-1] == 'ok'
    return o
s = dong(s, 'CR-026', cr026, '## 2.', '## 3.')
s = rep(s, '| Trạng thái | Proposed (2026-12-07); đã có trả lời 9 câu và câu A–G (chat 2026-12-07); chưa áp; D1, D2, H đã chốt (chat 2026-12-07); chờ chủ quán duyệt CR-026 |',
        '| ID đã cấp khi áp | DOC-03: KHO-BRD-009. DOC-04: CA-BR-010, KHO-BR-019 (đăng ký ở DOC-03 mục 7); câu 46–48. DOC-05: TT-UC-002 bước 5a–5e, AF-5, AF-6, EF-4; TT-UC-004 AF-3; KHO-UC-001 AF-4; KHO-UC-004 AF-4. DOC-06: TT-FR-026 … TT-FR-029 (Must), TT-FR-030 (Should), CA-FR-036, KHO-FR-054 … KHO-FR-057 (Must); câu 19, 20 mục 7. Thêm `hỏi lại` ngoài danh sách trên vì cùng nội dung: MENU-BR-006, DON-BR-007, DON-BR-008 (trừ kho đợt 1), CA-BR-005 (loại lý do mới), TT-BR-006 (câu E), TT-FR-007 (đợt 1), KHO-FR-010 (sửa tổng tiền), KHO-FR-050. Biên tập giữ `ok`: DON-FR-063, DON-UC-007 EF-2 (bỏ), DON-FR-019, DON-UC-001 AF-6, MENU-BR-001 ("giá gốc" → "giá niêm yết") |\r\n'
        '| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt, áp luôn"); đã áp DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 chưa vẽ lại; chưa Implemented |')
ghi('DOC-18-change-request.md', s)
print('xong DOC-18')
