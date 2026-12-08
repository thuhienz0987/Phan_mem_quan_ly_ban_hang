# BA-06 bước 13: ghi trả lời của chủ quán (chat 2026-12-07) cho DOC-04 câu 46–48, DOC-06 câu 19, 20
# và sửa hệ quả ở DOC-04, DOC-05, DOC-06, DOC-18, DOC-19 (md + prototype/index.html).
# Đọc bản sao lưu bang-chung/BA-06/13-truoc/, ghi ra tai-lieu/ (chạy lại được). Không chạy sinh-doc19.py.
import re, os

GOC = os.path.dirname(os.path.abspath(__file__))
TRUOC = os.path.join(GOC, '13-truoc')
TL = os.path.join(GOC, '..', '..', 'tai-lieu')
NGUON = 'chủ quán trả lời trong chat 2026-12-07'


def doc(ten):
    with open(os.path.join(TRUOC, ten), encoding='utf-8', newline='') as f:
        return f.read()


def ghi(duong, s):
    with open(os.path.join(TL, duong), 'w', encoding='utf-8', newline='') as f:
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
    lines = s.split('\n')
    a, b = vung(lines, bat_dau, ket_thuc)
    hit = [i for i in range(a, b) if re.match(r'\|\s*' + re.escape(rid) + r'\s*\|', lines[i])]
    assert len(hit) == 1, f'{rid}: {len(hit)} dòng'
    i = hit[0]
    o = [c.strip() for c in lines[i].split('|')[1:-1]]
    o = fn(o)
    lines[i] = '| ' + ' | '.join(o) + ' |'
    return '\n'.join(lines)


def them_ly(txt):
    """Mục đang `hỏi lại (...)`: thêm lý do. Không đụng mục `ok` hay trống."""
    def f(o):
        assert o[-1].startswith('hỏi lại (') and o[-1].endswith(')'), o[-1]
        o[-1] = o[-1][:-1] + '; ' + txt + ')'
        return o
    return f


def tra_loi(txt):
    def f(o):
        assert o[-2] == '' and o[-1] == '', (o[-2], o[-1])
        o[-2] = txt
        o[-1] = 'ok'
        return o
    return f


def o_sua(k, cu, moi):
    def f(o):
        assert o[k].count(cu) == 1, (k, cu, o[k][:80])
        o[k] = o[k].replace(cu, moi)
        return o
    return f


# ======================= DOC-04 =======================
s = doc('DOC-04-business-rules.md')
s = rep(s, '| 0.9 | 2026-12-07 | Draft | BA-06 | mvp |', '| 0.10 | 2026-12-08 | Draft | BA-06 | mvp |')
s = rep(s, '- Mới ở 0.9 (2026-12-07): áp CR-026',
        '- Mới ở 0.10 (2026-12-08): ghi trả lời câu 46–48 (' + NGUON + ') và áp hệ quả cùng DOC-06 câu 19, 20. '
        'KHO-BR-019: chênh khác 0 trong mức vẫn bắt lý do (46a); chỉ lấy số đếm mới nhất (46b); còn món Chờ pha thì không cho đếm và chốt ca, thay lời nhắc bằng chặn (46c, chủ quán không chấp nhận đề xuất). '
        'KHO-BR-001, CA-BR-010, CA-BR-003: sửa tổng tiền đã trả của dòng nhập chỉ khi lô của dòng chưa được dùng; sửa thì giá lô tính lại (DOC-06 câu 19). '
        'TT-BR-006: phần khoản chi, lệch quỹ, chuyển khoản cần kiểm vẫn cần việc 16 (câu 47, bỏ chữ "đề xuất"). KHO-UC-007 giữ đợt 2 (câu 48). '
        'Bằng chứng `bang-chung/BA-06/13-tra-loi-cau-mo.md`.\n'
        '- Mới ở 0.9 (2026-12-07): áp CR-026')

# KHO-BR-001
s = rep(s, 'Không có. Quản trị cũng sửa bằng dòng điều chỉnh.',
        'Không có. Quản trị cũng sửa bằng dòng điều chỉnh. Sửa tổng tiền đã trả của dòng nhập (dòng điều chỉnh tiền): chỉ cho khi hàng của dòng nhập (lô) chưa được dùng, tức chưa có dòng dùng, hao hụt, huỷ hay điều chỉnh nào trừ vào lô; lô đã dùng thì không cho sửa tổng tiền. Sửa thì giá lô (đơn giá theo đơn vị gốc) tính lại = tổng tiền mới ÷ lượng gốc của lô; lô chưa dùng nên giá vốn của ly đã bán không đổi (chủ quán, DOC-06 câu 19)')
s = rep(s, '(ND: đối soát sai ghi chú).',
        '(ND: đối soát sai ghi chú). Phiếu 02/12 ghi sữa đặc 156.000đ, lô đã pha nhiều ly: không sửa được tổng tiền. Phiếu 06/12 chưa dùng: sửa 312.000đ thành 300.000đ, giá lô tính lại.')
s = rep(s, 'Khảo sát mục 4.4 (đề xuất)', 'Khảo sát mục 4.4 (đề xuất); sửa tổng tiền chỉ khi lô chưa dùng, giá lô tính lại: Chủ quán (DOC-06 câu 19, chat 2026-12-07)')
s = dong(s, 'KHO-BR-001', them_ly('DOC-06 câu 19: sửa tổng tiền dòng nhập chỉ khi lô chưa dùng, giá lô tính lại'))

# KHO-BR-019 (Duyệt trống, giữ trống)
s = rep(s, 'Chênh khác 0: nhân viên chọn lý do theo loại "chênh số đếm khi chốt ca" (CA-BR-005);',
        'Chênh khác 0, kể cả trong mức cho phép: nhân viên chọn lý do theo loại "chênh số đếm khi chốt ca" (CA-BR-005; mặc định bật bắt buộc; chủ quán, câu 46a);')
s = rep(s, 'chỉ lần đếm mới nhất dùng để điều chỉnh, lần cũ hơn chỉ lưu (đề xuất, câu 46). Còn món Chờ pha: hệ thống nhắc pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết; vẫn cho đếm và chốt ca (đề xuất, câu 46)',
        'chỉ lần đếm mới nhất dùng để điều chỉnh, lần cũ hơn chỉ lưu (chủ quán, câu 46b). Còn món Chờ pha trong ca: hệ thống không cho đếm và không cho chốt ca, báo số món đang chờ pha (tồn tính chưa trừ hết); nhân viên pha xong hoặc huỷ món kèm lý do rồi mới đếm và chốt ca (chủ quán, câu 46c: không chấp nhận đề xuất "vẫn cho đếm và chốt ca")')
s = rep(s, 'nhân viên vẫn chốt ca; tồn ly nhựa không đổi. |',
        'nhân viên vẫn chốt ca; tồn ly nhựa không đổi. Còn 2 ly cà phê sữa Chờ pha lúc bấm chốt ca: hệ thống báo "Còn 2 món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca.", ô số đếm khoá, không chốt được tới khi pha xong hoặc huỷ. |')
s = rep(s, '. Loại lý do riêng, cách chọn lần đếm mới nhất, xử lý món Chờ pha là đề xuất (câu 46) |',
        '. Câu 46 (' + NGUON + '): (a) chênh trong mức vẫn bắt lý do; (b) chỉ lấy số đếm mới nhất; (c) còn món Chờ pha thì chặn đếm và chốt ca |')

# CA-BR-010 (trống), CA-BR-003 (hỏi lại)
s = rep(s, 'xem lại phiếu nhập cũ và sửa tổng tiền đã trả của dòng nhập bằng dòng điều chỉnh (KHO-BR-001);',
        'xem lại phiếu nhập cũ và sửa tổng tiền đã trả của dòng nhập bằng dòng điều chỉnh, chỉ khi lô của dòng chưa được dùng (KHO-BR-001; DOC-06 câu 19);')
s = rep(s, 'Người có việc 8 ghi, xem lại và sửa tổng tiền đã trả của dòng nhập mà không cần việc 14 (CA-BR-010).',
        'Người có việc 8 ghi, xem lại và sửa tổng tiền đã trả của dòng nhập mà không cần việc 14 (CA-BR-010); chỉ sửa được khi lô của dòng chưa được dùng (KHO-BR-001, DOC-06 câu 19).')
s = dong(s, 'CA-BR-003', them_ly('DOC-06 câu 19: việc 8 sửa tổng tiền chỉ khi lô chưa dùng'))

# TT-BR-006 (hỏi lại, chỉ bỏ chữ đề xuất)
s = rep(s, 'bị ẩn (đề xuất, câu 47) |', 'bị ẩn (chủ quán, câu 47) |')

# Câu hỏi mở 46–48
s = rep(s, 'Câu 46–48: mới ở 0.9 (CR-026).', 'Câu 46–48: mới ở 0.9 (CR-026); ' + NGUON + ', áp ở 0.10.')
s = dong(s, '46', tra_loi('(a) "có": chênh khác 0 trong mức vẫn bắt lý do; (b) "đúng": chỉ lấy số đếm mới nhất; (c) "không": không chấp nhận đề xuất, còn món Chờ pha thì không cho đếm và chốt ca, phải pha xong hoặc huỷ món trước (' + NGUON + ')'), '## 5.', '## 6.')
s = dong(s, '47', tra_loi('"có": phần khoản chi, lệch quỹ, chuyển khoản cần kiểm vẫn cần việc 16 (' + NGUON + ')'), '## 5.', '## 6.')
s = dong(s, '48', tra_loi('"có": màn xem danh sách riêng KHO-UC-007 ở lại đợt 2; dòng vẫn ghi vào danh sách từ đợt 1 (' + NGUON + ')'), '## 5.', '## 6.')
s = rep(s, '0.8 → 0.9 (CR-026) ở `bang-chung/BA-06/12-ap-cr026.md`.',
        '0.8 → 0.9 (CR-026) ở `bang-chung/BA-06/12-ap-cr026.md`; 0.9 → 0.10 (trả lời câu 46–48, DOC-06 câu 19, 20) ở `bang-chung/BA-06/13-tra-loi-cau-mo.md`.')
ghi('DOC-04-business-rules.md', s)

# ======================= DOC-05 =======================
s = doc('DOC-05-use-cases.md')
s = rep(s, '| 0.10 | 2026-12-07 | Draft | BA-06 | mvp |', '| 0.11 | 2026-12-08 | Draft | BA-06 | mvp |')
s = rep(s, 'Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.9.', 'Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.10.')
s = rep(s, 'Bản 0.10 (2026-12-07): áp CR-026',
        'Bản 0.11 (2026-12-08): ghi hệ quả trả lời của chủ quán (chat 2026-12-07) cho DOC-04 câu 46–48, DOC-06 câu 19, 20. '
        'TT-UC-002: bước 2 kiểm thêm món Chờ pha; AF-6 đổi từ nhắc sang chặn (còn món Chờ pha thì không cho đếm và chốt ca, câu 46c); bước 5d chênh trong mức vẫn bắt lý do (46a). '
        'KHO-UC-001: AF-4 chỉ sửa tổng tiền khi lô chưa được dùng, sửa thì giá lô tính lại; EF-2 sửa chữ; thêm EF-3 (lô đã dùng thì khoá sửa tổng tiền) (DOC-06 câu 19). '
        'KHO-UC-004: bước 4 chênh quy ra tiền theo lô đang dùng tại giờ đếm (DOC-06 câu 20); AF-4 bỏ chữ "đề xuất" (46b). TT-UC-004 bỏ chữ "đề xuất" (câu 47). KHO-UC-007 giữ đợt 2 (câu 48). '
        'Bằng chứng `bang-chung/BA-06/13-tra-loi-cau-mo.md`.\n\n'
        'Bản 0.10 (2026-12-07): áp CR-026')
# TT-UC-002
s = rep(s, 'Hệ thống kiểm ca không còn đơn Chờ thanh toán hoặc Chưa thu ',
        'Hệ thống kiểm ca không còn đơn Chờ thanh toán hoặc Chưa thu, không còn món Chờ pha (xem DOC-04 KHO-BR-019) ')
s = rep(s, '| 5d | ACT-002 | Nhân viên chọn lý do theo danh sách cho nguyên liệu có chênh khác 0; chênh vượt mức thì lý do luôn bắt buộc |',
        '| 5d | ACT-002 | Nhân viên chọn lý do theo danh sách cho nguyên liệu có chênh khác 0, kể cả trong mức cho phép (loại "chênh số đếm khi chốt ca", mặc định bật; DOC-04 câu 46a); chênh vượt mức thì lý do luôn bắt buộc |')
s = rep(s, '| AF-6 | 5a | Còn món Chờ pha | Hệ thống nhắc pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết; vẫn cho đếm và chốt ca (đề xuất, DOC-04 câu 46) | Bước 5b |',
        '| AF-6 | 2 | Còn món Chờ pha | Hệ thống không cho đếm nguyên liệu và không cho chốt ca, báo số món đang chờ pha (tồn tính chưa trừ hết); nhân viên mở hàng chờ pha, pha xong (DON-UC-002) hoặc huỷ món kèm lý do (DON-UC-002/AF-3) (xem DOC-04 KHO-BR-019; chủ quán, DOC-04 câu 46c) | Bước 2 |')
s = dong(s, 'TT-UC-002', them_ly('DOC-04 câu 46c: còn món Chờ pha thì chặn đếm và chốt ca, AF-6 và bước 2'))
# KHO-UC-001
s = rep(s, '| AF-4 | 1 | Người có quyền nhập hàng xem lại phiếu nhập cũ | Hệ thống hiện phiếu: mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng; không hiện đơn giá, giá vốn, lãi với người không có việc 14. Sửa tổng tiền đã trả của dòng nhập thì ghi dòng điều chỉnh tiền kèm lý do, không sửa dòng cũ (xem DOC-04 KHO-BR-001, CA-BR-010; CR-026 câu B, H) | Kết thúc |',
        '| AF-4 | 1 | Người có quyền nhập hàng xem lại phiếu nhập cũ | Hệ thống hiện phiếu: mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng, hàng của dòng đã được dùng hay chưa; không hiện đơn giá, giá vốn, lãi với người không có việc 14. Sửa tổng tiền đã trả của dòng nhập chỉ khi lô của dòng chưa được dùng: ghi dòng điều chỉnh tiền kèm lý do, không sửa dòng cũ; hệ thống tính lại giá lô theo tổng tiền mới (xem DOC-04 KHO-BR-001, CA-BR-010; CR-026 câu B, H; DOC-06 câu 19). Lô đã dùng: EF-3 | Kết thúc |')
s = rep(s, 'người có quyền nhập hàng ghi dòng điều chỉnh (lượng hoặc tổng tiền) kèm lý do | Kết thúc (KHO-BR-001) |',
        'người có quyền nhập hàng ghi dòng điều chỉnh (lượng; tổng tiền chỉ khi lô của dòng chưa được dùng) kèm lý do | Kết thúc (KHO-BR-001) |\n'
        '| EF-3 | AF-4 | Sửa tổng tiền của dòng nhập mà lô đã được dùng | Khoá nút sửa tổng tiền, báo "Hàng của dòng này đã được dùng, không sửa được tổng tiền."; không ghi dòng điều chỉnh tiền (xem DOC-04 KHO-BR-001; DOC-06 câu 19) | Kết thúc |')
s = dong(s, 'KHO-UC-001', them_ly('DOC-06 câu 19: sửa tổng tiền chỉ khi lô chưa dùng, giá lô tính lại; thêm EF-3'))
# KHO-UC-004
s = rep(s, 'chênh quy ra tiền theo lô đang dùng chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010; CR-026 câu F)',
        'chênh quy ra tiền theo đơn giá của lô đang dùng tại giờ đếm (DOC-06 câu 20) chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010; CR-026 câu F)')
s = rep(s, 'số đếm cũ hơn của cùng nguyên liệu chỉ lưu (đề xuất, DOC-04 câu 46)', 'số đếm cũ hơn của cùng nguyên liệu chỉ lưu (chủ quán, DOC-04 câu 46b)')
s = dong(s, 'KHO-UC-004', them_ly('DOC-06 câu 20: chênh quy ra tiền theo lô đang dùng tại giờ đếm'))
# TT-UC-004
s = rep(s, 'TT-BR-006; đề xuất, DOC-04 câu 47)', 'TT-BR-006; chủ quán, DOC-04 câu 47)')
s = rep(s, '(đề xuất, DOC-04 câu 47; CR-026 câu E)', '(chủ quán, DOC-04 câu 47; CR-026 câu E)')
ghi('DOC-05-use-cases.md', s)

# ======================= DOC-06 =======================
s = doc('DOC-06-srs.md')
s = rep(s, '| 0.7 | 2026-12-07 | Draft | BA-06 | mvp |', '| 0.8 | 2026-12-08 | Draft | BA-06 | mvp |')
s = rep(s, '> Bản 0.7 (2026-12-07): áp CR-026',
        '> Bản 0.8 (2026-12-08): ghi trả lời câu 19, 20 mục 7 và DOC-04 câu 46–48 (' + NGUON + '). '
        'TT-FR-030 Should → Must, đổi từ nhắc sang chặn: còn món Chờ pha thì không cho đếm và chốt ca (DOC-04 câu 46c). TT-FR-028 chênh trong mức vẫn bắt lý do (46a). '
        'KHO-FR-057, KHO-FR-010: sửa tổng tiền dòng nhập chỉ khi lô chưa được dùng, sửa thì giá lô tính lại (câu 19). KHO-FR-056: lô đang dùng tại giờ đếm (câu 20). '
        'KHO-FR-055, TT-FR-025 bỏ chữ "đề xuất" (46b, câu 47). KHO-FR-050 (KHO-UC-007) giữ đợt 2 (câu 48). CA-FR-036 không đổi (đã kiểm). '
        'Bằng chứng `bang-chung/BA-06/13-tra-loi-cau-mo.md`.\n'
        '> Bản 0.7 (2026-12-07): áp CR-026')
s = rep(s, 'DOC-04 phiên bản 0.9, DOC-05 phiên bản 0.10, DOC-19 phiên bản 0.11', 'DOC-04 phiên bản 0.10, DOC-05 phiên bản 0.11, DOC-19 phiên bản 0.12')
s = rep(s, '(CR-026 câu E; đề xuất, DOC-04 câu 47)', '(CR-026 câu E; chủ quán, DOC-04 câu 47)')
s = rep(s, '(mặc định bật; đề xuất, DOC-04 câu 46)', '(mặc định bật; chủ quán, DOC-04 câu 46a: chênh trong mức vẫn bắt lý do)')


def tt030(o):
    assert o[2] == 'Should' and o[-1] == ''
    o[1] = 'Hệ thống phải không cho đếm nguyên liệu ở bảng số lượng và không cho chốt ca khi ca còn món Chờ pha; báo số món đang chờ pha và cho mở hàng chờ pha để pha xong hoặc huỷ món (chủ quán, DOC-04 câu 46c)'
    o[2] = 'Must'
    return o


s = dong(s, 'TT-FR-030', tt030, '### 3.1', '### 3.2')
s = dong(s, 'KHO-FR-010', o_sua(1, 'hoặc tiền chênh của dòng nhập,', 'hoặc tiền chênh của dòng nhập khi lô của dòng chưa được dùng (KHO-FR-057),'), '### 3.1', '### 3.2')
s = dong(s, 'KHO-FR-010', them_ly('câu 19: tiền chênh dòng nhập chỉ khi lô chưa dùng'), '### 3.1', '### 3.2')
s = rep(s, '"không dùng" (đề xuất, DOC-04 câu 46);', '"không dùng" (chủ quán, DOC-04 câu 46b);')
s = rep(s, '(lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng)', '(lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng tại giờ đếm; chủ quán, câu 20)')


def kho057(o):
    assert o[-1] == ''
    o[1] = ('Hệ thống phải cho người có việc 8 xem lại phiếu nhập cũ (mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng, hàng của dòng đã được dùng hay chưa) '
            'và sửa tổng tiền đã trả của dòng nhập bằng dòng điều chỉnh tiền kèm lý do chỉ khi lô của dòng chưa được dùng (chưa có dòng dùng, hao hụt, huỷ hay điều chỉnh nào trừ vào lô), rồi tính lại giá lô = tổng tiền mới ÷ lượng gốc của lô; '
            'lô đã dùng thì khoá sửa tổng tiền và báo lý do (chủ quán, câu 19); không hiện đơn giá theo đơn vị gốc, giá vốn, lãi với người không có việc 14 (CR-026 câu B, H)')
    o[3] = o[3].replace('KHO-UC-001#AF-4', 'KHO-UC-001#AF-4, KHO-UC-001#EF-3')
    return o


s = dong(s, 'KHO-FR-057', kho057, '### 3.1', '### 3.2')
s = rep(s, '| TT | 25 | 2 | 3 | 30 |', '| TT | 26 | 1 | 3 | 30 |')
s = rep(s, '| Cộng | 173 | 29 | 23 | 225 |', '| Cộng | 174 | 28 | 23 | 225 |')
s = rep(s, 'KHO-FR-026 và TT-FR-007 (Should) chuyển đợt 2 → đợt 1.',
        'KHO-FR-026 và TT-FR-007 (Should) chuyển đợt 2 → đợt 1.\n\nBản 0.8: TT-FR-030 Should → Must (chặn đếm và chốt ca khi còn món Chờ pha, DOC-04 câu 46c).')
s = rep(s, '| TT-UC-002 | AF-6 | Nhắc món Chờ pha trước khi đếm | TT-FR-030 |', '| TT-UC-002 | AF-6 | Chặn đếm và chốt ca khi còn món Chờ pha | TT-FR-030 |')
s = rep(s, '| KHO-UC-001 | AF-4 | Xem lại phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh | KHO-FR-057, KHO-FR-010 |',
        '| KHO-UC-001 | AF-4 | Xem lại phiếu cũ, sửa tổng tiền (chỉ lô chưa dùng) bằng dòng điều chỉnh, tính lại giá lô | KHO-FR-057, KHO-FR-010 |')
s = rep(s, '| KHO-UC-001 | EF-2 | Sửa sai bằng dòng điều chỉnh | KHO-FR-010 |',
        '| KHO-UC-001 | EF-2 | Sửa sai bằng dòng điều chỉnh | KHO-FR-010 |\n| KHO-UC-001 | EF-3 | Khoá sửa tổng tiền khi lô đã được dùng | KHO-FR-057 |')
s = rep(s, '| — (không chặn chốt ca; câu chữ lời nhắc: đề xuất) |',
        '| — (không chặn chốt ca; câu chữ lời nhắc: đề xuất) |\n'
        '| TT-FR-030 | Hàng chờ pha của ca | Đếm món Chờ pha của ca khi mở bảng số lượng và khi bấm Chốt ca (DOC-04 câu 46c) | Còn món: khoá ô số đếm, không chốt ca; nút Mở Chờ pha | Còn món → "Còn (số) món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca." |')
s = rep(s, '| KHO-FR-057 | Phiếu nhập cũ; tổng tiền mới của dòng, lý do | Hiện mặt hàng, số lượng, đơn vị mua, tổng tiền; sửa tổng tiền qua KHO-FR-010 | Phiếu xem lại; dòng điều chỉnh tiền | Không có quyền việc 8 → "Bạn không có quyền làm việc này." |',
        '| KHO-FR-057 | Phiếu nhập cũ; tổng tiền mới của dòng, lý do | Hiện mặt hàng, số lượng, đơn vị mua, tổng tiền, hàng đã dùng hay chưa; kiểm lô chưa được dùng; sửa tổng tiền qua KHO-FR-010; tính lại giá lô | Phiếu xem lại; dòng điều chỉnh tiền; giá lô mới | Không có quyền việc 8 → "Bạn không có quyền làm việc này."; lô đã dùng → khoá nút, "Hàng của dòng này đã được dùng, không sửa được tổng tiền." |')
s = rep(s, 'Lượng chênh × đơn giá theo đơn vị gốc; kiểm việc 14', 'Lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng tại giờ đếm; kiểm việc 14')
s = dong(s, '19', tra_loi('"nếu ảnh hưởng thì phải tính lại, nhưng chỉ cho phép sửa khi phiếu đó sản phẩm chưa được sử dụng thôi": chỉ sửa tổng tiền khi hàng của dòng nhập (lô) chưa được dùng; sửa thì giá lô tính lại (KHO-FR-057, KHO-FR-010); lô chưa dùng nên giá vốn ly đã bán không đổi (' + NGUON + ')'), '## 7.', '## 8.')
s = dong(s, '20', tra_loi('"đúng": theo đơn giá của lô đang dùng tại giờ đếm (' + NGUON + ')'), '## 7.', '## 8.')
ghi('DOC-06-srs.md', s)

# ======================= DOC-18 =======================
s = doc('DOC-18-change-request.md')
s = rep(s, 'chưa Implemented. Chi tiết: `bang-chung/BA-06/12-ap-cr026.md`.',
        'chưa Implemented. Chi tiết: `bang-chung/BA-06/12-ap-cr026.md`.\n'
        'Ngày 2026-12-08: ghi trả lời của chủ quán (chat 2026-12-07) cho 5 câu còn mở sau khi áp CR-026 (DOC-04 câu 46–48, DOC-06 câu 19, 20) và áp hệ quả vào DOC-04 0.10, DOC-05 0.11, DOC-06 0.8, DOC-19 0.12, trong phạm vi CR-026 (không lập CR mới: các mục đổi là mục mới của CR-026 chưa duyệt hoặc đã `hỏi lại`, chưa baseline). Câu 46c: chủ quán không chấp nhận đề xuất, còn món Chờ pha thì chặn đếm và chốt ca. Chi tiết: `bang-chung/BA-06/13-tra-loi-cau-mo.md`.')
s = dong(s, 'Câu hỏi còn mơ hồ', lambda o: o[:1] + [o[1] + ' CÂU CÒN MỞ SAU KHI ÁP (' + NGUON + '): DOC-04 câu 46 (a) chênh trong mức vẫn bắt lý do: có; (b) chỉ lấy số đếm mới nhất: đúng; (c) còn món Chờ pha vẫn cho đếm: không, chặn đếm và chốt ca; câu 47 phần khoản chi, lệch quỹ, chuyển khoản cần kiểm vẫn cần việc 16: có; câu 48 KHO-UC-007 ở lại đợt 2: có; DOC-06 câu 19: chỉ sửa tổng tiền khi lô chưa được dùng, sửa thì tính lại giá lô; câu 20 lô đang dùng tại giờ đếm: đúng. Đã áp ở DOC-04 0.10, DOC-05 0.11, DOC-06 0.8, DOC-19 0.12.'], '### CR-026', '## 4.')
s = dong(s, 'ID đã cấp khi áp', o_sua(1, 'TT-FR-030 (Should)', 'TT-FR-030 (Should; Must từ DOC-06 0.8, câu 46c)'), '### CR-026', '## 4.')
s = dong(s, 'Trạng thái', lambda o: o[:1] + [o[1] + '; câu còn mở sau áp đã trả lời (chat 2026-12-07), áp DOC-04 0.10, DOC-05 0.11, DOC-06 0.8, DOC-19 0.12 (2026-12-08)'], '### CR-026', '## 4.')
ghi('DOC-18-change-request.md', s)

# ======================= DOC-19 (md) =======================
s = doc('DOC-19-prototype.md')
s = rep(s, '| 0.11 | 2026-12-07 | Draft | BA-05 | mvp |', '| 0.12 | 2026-12-08 | Draft | BA-06 | mvp |')
s = dong(s, '4', them_ly('0.12: KHO-SCR-001 khoá sửa tổng tiền khi lô đã dùng (DOC-06 câu 19); TT-SCR-002 chặn đếm và chốt ca khi còn món Chờ pha (DOC-04 câu 46c)'), '## Duyệt ý chính', '## 1.')
s = rep(s, 'DOC-04 phiên bản 0.9, DOC-05 phiên bản 0.10, DOC-06 phiên bản 0.7.', 'DOC-04 phiên bản 0.10, DOC-05 phiên bản 0.11, DOC-06 phiên bản 0.8.')
s = rep(s, 'Chữ "Giá gốc món tặng" ở báo cáo ngày đổi thành "Tổng giá niêm yết món tặng". Số màn vẫn 24.',
        'Chữ "Giá gốc món tặng" ở báo cáo ngày đổi thành "Tổng giá niêm yết món tặng". Số màn vẫn 24.\n'
        '- Bản 0.12 (' + NGUON + ': DOC-04 câu 46–48, DOC-06 câu 19, 20): KHO-SCR-001 phiếu cũ có cột "Hàng của dòng" (đã dùng hay chưa); dòng đã dùng thì nút Sửa tổng tiền khoá và hiện "Hàng của dòng này đã được dùng, không sửa được tổng tiền."; sửa xong báo giá lô đã tính lại (dữ liệu giả: phiếu 02/12 đã dùng, phiếu 06/12 chưa dùng). '
        'TT-SCR-002: còn món Chờ pha thì khung báo chặn thay cho lời nhắc, ô số đếm khoá, bấm Chốt ca báo lỗi; bản phác có nút "Giả lập: đã pha xong hết" để thử tiếp. Số màn vẫn 24.')
s = rep(s, 'xem lại phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh kèm lý do | Must',
        'xem lại phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh kèm lý do khi lô chưa được dùng (đã dùng thì khoá nút) | Must')
s = rep(s, 'đếm nguyên liệu ở bảng số lượng (không có số tiền nào); đóng ca',
        'đếm nguyên liệu ở bảng số lượng (không có số tiền nào; còn món Chờ pha thì không cho đếm và chốt ca); đóng ca')
s = rep(s, '| KHO-UC-001 | AF-4 | KHO-SCR-001 |', '| KHO-UC-001 | AF-4 | KHO-SCR-001 |\n| KHO-UC-001 | EF-3 | KHO-SCR-001 |')
# Mục 5 KHO-SCR-001
s = rep(s, '| Phiếu cũ | Chỉ xem, mở bằng nút Xem phiếu cũ | — | Mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng; đơn giá chỉ cho việc 14 | KHO-BR-001, KHO-FR-057 |',
        '| Phiếu cũ | Chỉ xem, mở bằng nút Xem phiếu cũ | — | Mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng, hàng của dòng đã dùng hay chưa; đơn giá chỉ cho việc 14 | KHO-BR-001, KHO-FR-057 |')
s = rep(s, '| Tổng tiền mới | Số tiền (đ) | Có, khi sửa | Số dương; ghi bằng dòng điều chỉnh, không sửa dòng cũ |',
        '| Tổng tiền mới | Số tiền (đ) | Có, khi sửa | Số dương; chỉ khi lô của dòng chưa được dùng; ghi bằng dòng điều chỉnh, không sửa dòng cũ; giá lô tính lại |')
s = rep(s, '| Sửa tổng tiền | Người có việc 8 | Mở khung nhập tổng tiền mới và lý do | KHO-SCR-001 |',
        '| Sửa tổng tiền | Người có việc 8; nút khoá khi lô của dòng đã được dùng | Mở khung nhập tổng tiền mới và lý do | KHO-SCR-001 |')
s = rep(s, '| Ghi dòng điều chỉnh | Người có việc 8 | Ghi dòng điều chỉnh tiền kèm lý do; dòng cũ giữ nguyên | KHO-SCR-001 |',
        '| Ghi dòng điều chỉnh | Người có việc 8 | Ghi dòng điều chỉnh tiền kèm lý do; dòng cũ giữ nguyên; giá lô tính lại | KHO-SCR-001 |')
s = rep(s, '| Sửa tổng tiền xong | Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. | thành công | KHO-UC-001 AF-4, KHO-FR-057 |',
        '| Sửa tổng tiền xong | Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. Giá lô đã tính lại. | thành công | KHO-UC-001 AF-4, KHO-FR-057 |\n'
        '| Lô đã dùng | Hàng của dòng này đã được dùng, không sửa được tổng tiền. | lỗi | KHO-UC-001 EF-3, KHO-FR-057 (DOC-06 câu 19) |')
# Mục 5 TT-SCR-002
s = rep(s, '| Số đếm | Số, 1 chữ số thập phân | Không (chưa đếm thì chỉ nhắc) | Không âm;',
        '| Số đếm | Số, 1 chữ số thập phân | Không (chưa đếm thì chỉ nhắc) | Khoá khi còn món Chờ pha; không âm;')
s = rep(s, 'Chênh vượt mức: luôn bắt buộc; trong mức theo cài đặt (mặc định bật)',
        'Chênh vượt mức: luôn bắt buộc; trong mức cũng bắt (theo cài đặt, mặc định bật; DOC-04 câu 46a)')
s = rep(s, '| Nhắc món Chờ pha | Dòng nhắc; nút Mở Chờ pha, Bỏ qua | — | Không chặn đếm, không chặn chốt ca | TT-UC-002 AF-6, TT-FR-030 |',
        '| Chặn khi còn món Chờ pha | Khung báo; nút Mở Chờ pha | — | Còn món Chờ pha thì ô số đếm khoá, bấm Chốt ca báo lỗi; pha xong hoặc huỷ món mới đếm và chốt được | TT-UC-002 AF-6, TT-FR-030, KHO-BR-019 |')
s = rep(s, 'Đóng ca, lập báo cáo ca; số đếm lưu ở trạng thái chờ xác nhận, chưa điều chỉnh tồn; còn nguyên liệu chưa đếm thì nhắc trước |',
        'Đóng ca, lập báo cáo ca; số đếm lưu ở trạng thái chờ xác nhận, chưa điều chỉnh tồn; còn món Chờ pha thì không chốt; còn nguyên liệu chưa đếm thì nhắc trước |')
s = rep(s, '| Còn món Chờ pha | Còn (số) món đang chờ pha. Pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết. Vẫn đếm và chốt ca được. | cảnh báo | TT-UC-002 AF-6 (câu chữ: đề xuất, DOC-04 câu 46) |',
        '| Còn món Chờ pha | Còn (số) món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca. | lỗi | TT-UC-002 AF-6, TT-FR-030 (DOC-04 câu 46c) |')
s = rep(s, '- Bản 0.11 (2026-12-07, BA-05): vẽ lại',
        '- Bản 0.12 (2026-12-08, BA-06): theo trả lời của chủ quán (chat 2026-12-07) cho DOC-04 câu 46c và DOC-06 câu 19: KHO-SCR-001 khoá sửa tổng tiền khi lô đã dùng, TT-SCR-002 chặn đếm và chốt ca khi còn món Chờ pha. Ý chính #4 giữ `hỏi lại` (thêm lý do); #1, #2, #3 giữ `ok` (số màn, bố cục, đường đi chính không đổi). Sửa tay mục 5 và prototype, không chạy sinh-doc19.py (bằng chứng: `bang-chung/BA-06/13-ap.py`, bản trước `bang-chung/BA-06/13-truoc/`).\n'
        '- Bản 0.11 (2026-12-07, BA-05): vẽ lại')
ghi('DOC-19-prototype.md', s)

# ======================= prototype/index.html =======================
t = doc('index.html')
t = rep(t, '<small>(chỉ ghi thêm: sửa tổng tiền bằng dòng điều chỉnh kèm lý do, không sửa dòng cũ)</small>',
        '<small>(chỉ ghi thêm: sửa tổng tiền bằng dòng điều chỉnh kèm lý do, không sửa dòng cũ; chỉ sửa được khi hàng của dòng chưa được dùng, sửa thì giá lô tính lại)</small>')
t = rep(t, "OLD=[{id:'Phiếu 02/12 · Chợ huyện',d:[{m:'Sữa đặc',sl:6,qd:2280,tien:156000},{m:'Đá viên',sl:10,qd:10,tien:120000}]}]",
        "OLD=[{id:'Phiếu 02/12 · Chợ huyện',d:[{m:'Sữa đặc',sl:6,qd:2280,tien:156000,dung:'1.380 ml'},{m:'Đá viên',sl:10,qd:10,tien:120000,dung:'8 bao'}]},{id:'Phiếu 06/12 · Đại lý sữa',d:[{m:'Sữa đặc',sl:8,qd:3040,tien:312000},{m:'Cà phê bột',sl:2,qd:1000,tien:360000}]}]")
lines = t.split('\n')
k = [i for i, l in enumerate(lines) if l.startswith('function pcDraw(){')]
assert len(k) == 1
lines[k[0]] = ("function pcDraw(){$('#phieucu .body').innerHTML=OLD.map((p,pi)=>`<b>${p.id}</b><div class=\"scroll\"><table><tr><th>Mặt hàng</th><th>Mua</th><th>Tổng tiền đã trả</th><th class=\"tien\">Đơn giá (đơn vị gốc)</th><th>Hàng của dòng</th><th></th></tr>`+p.d.map((l,li)=>{const d=NH[l.m],aj=ADJ.filter(a=>a.p===pi&&a.l===li),cur=aj.length?aj[aj.length-1].moi:l.tien;"
               "return `<tr><td data-l=\"Mặt hàng\">${l.m}</td><td data-l=\"Mua\">${nu(l.sl)} ${d.dv}</td><td data-l=\"Tổng tiền đã trả\">${f(l.tien)}${aj.map(a=>`<br><small>Dòng điều chỉnh → ${f(a.moi)} · ${a.ly}</small>`).join('')}</td>"
               "<td class=\"tien\" data-l=\"Đơn giá (đơn vị gốc)\">${gia(cur,l.qd)}/${d.g}${aj.length?'<br><small>giá lô đã tính lại</small>':''}</td>"
               "<td data-l=\"Hàng của dòng\">${l.dung?'<span><b>Đã dùng</b> <small>('+l.dung+')</small></span>':'Chưa dùng'}</td>"
               "<td>${l.dung?`<button disabled aria-describedby=\"khoa${pi}_${li}\">Sửa tổng tiền</button><br><small class=\"bad\" id=\"khoa${pi}_${li}\">Hàng của dòng này đã được dùng, không sửa được tổng tiền.</small>`:`<button onclick=\"suaTien(${pi},${li})\">Sửa tổng tiền</button>`}</td></tr>`}).join('')+'</table></div>').join('')}")
t = '\n'.join(lines)
t = rep(t, "function xnSua(b){const tn=", "function xnSua(b){if(OLD[suaP].d[suaL].dung){say(b,'Hàng của dòng này đã được dùng, không sửa được tổng tiền.','err');return}const tn=")
t = rep(t, "say(b,'Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên.','ok')", "say(b,'Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. Giá lô đã tính lại.','ok')")
# TT-SCR-002: chặn khi còn món Chờ pha
t = rep(t, '''<div class="cfg warnb" id="nhacpha"><b>Nhắc (không chặn chốt ca)</b><p>Còn 2 món đang chờ pha. Pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết. Vẫn đếm và chốt ca được.</p><button onclick="go('DON-SCR-003')">Mở Chờ pha</button><button onclick="document.getElementById('nhacpha').hidden=true">Bỏ qua</button></div>''',
        '''<div class="cfg warnb" id="nhacpha" role="alert"><b>Chưa đếm, chưa chốt ca được</b><p>Còn 2 món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca.</p><button onclick="go('DON-SCR-003')">Mở Chờ pha</button><button onclick="phaXong()">Giả lập: đã pha xong hết (bản phác)</button></div>''')
t = rep(t, "+'</table>';slSum();repCa()}", "+'</table>';slSum();repCa();phaVe()}")
t = rep(t, "function chotCa(){const c=slChua();",
        "let choPha=2;function phaVe(){$('#nhacpha').hidden=!choPha;document.querySelectorAll('#slnl input,#slnl button').forEach(e=>e.disabled=!!choPha)}\n"
        "function phaXong(){choPha=0;phaVe();say($('#slbox'),'Đã pha xong hết món chờ. Đếm nguyên liệu rồi chốt ca.','ok')}\n"
        "function chotCa(){if(choPha){$('#nhacpha').hidden=false;say($('#slbox'),'Còn '+choPha+' món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca.','err');$('#nhacpha').scrollIntoView({block:'nearest'});return}const c=slChua();")
ghi(os.path.join('prototype', 'index.html'), t)
print('xong')
