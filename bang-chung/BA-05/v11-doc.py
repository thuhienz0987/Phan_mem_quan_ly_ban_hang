# Bản 0.11: sửa trực tiếp DOC-19 theo CR-026 (không chạy sinh-doc19.py). Đi cùng v11.py (index.html).
# Cũng sửa dòng "Dựa trên DOC-19" ở DOC-06 (không đổi bản 0.7, chỉ cập nhật tham chiếu), DOC-18 (Trạng thái CR-026 và nhật ký).
import re

def load(p):
    return open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')

def save(p, s):
    open(p, 'w', encoding='utf-8', newline='').write(s)

P = 'tai-lieu/DOC-19-prototype.md'
t = load(P)

def rep(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:70])
    t = t.replace(a, b)

def row2(id_, col, fn):
    """Sửa ô thứ col (0 = ID) của dòng bảng mục 2 bắt đầu bằng '| id_ |'."""
    global t
    i = t.index(f'| {id_} | ')
    j = t.index('\n', i)
    cells = t[i:j].split(' | ')
    cells[col] = fn(cells[col])
    t = t[:i] + ' | '.join(cells) + t[j:]

def section5(id_, new):
    """Thay nguyên mục 5 của một màn: từ '### ID — ...\\n\\n**Trường dữ liệu**' tới '### ' kế tiếp."""
    global t
    k = t.index('## 5. Chi tiết màn hình')
    m = re.compile(r'### ' + re.escape(id_) + r' — [^\n]*\n\n\*\*Trường dữ liệu\*\*').search(t, k)
    assert m, id_
    s = m.start()
    e = t.find('\n### ', m.end())
    e = len(t) if e < 0 else e + 1
    head = t[s:t.index('\n', s) + 1]
    t = t[:s] + head + '\n' + new.strip('\n') + '\n\n' + t[e:]

# ---------- đầu tài liệu ----------
rep('| 0.10 | 2026-12-07 | Draft | BA-05 | mvp |', '| 0.11 | 2026-12-07 | Draft | BA-05 | mvp |')
rep('| 4 | Trường, nút, câu thông báo của từng màn hình | Mục 5 | ok |',
    '| 4 | Trường, nút, câu thông báo của từng màn hình | Mục 5 | hỏi lại (CR-026: vẽ lại CA-SCR-003, KHO-SCR-001, KHO-SCR-002, KHO-SCR-003, TT-SCR-002, TT-SCR-003; sửa chữ DON-SCR-006; thêm loại lý do "chênh số đếm khi chốt ca"; các màn khác giữ nguyên) |')

# ---------- mục 1 ----------
rep('- Dựa trên: DOC-05 phiên bản 0.9, DOC-04 phiên bản 0.8.',
    '- Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.9, DOC-05 phiên bản 0.10, DOC-06 phiên bản 0.7.')
rep('- Use case được vẽ: mọi UC mức Must (đợt 1 và đợt 2).',
    '- Use case được vẽ: mọi UC mức Must (sau CR-026 phần kho Must ở đợt 1).')
rep('- Lý do (chat 2026-12-04, theo CA-BR-005)',
    '- Bản 0.11 (chat 2026-12-07, CR-026: "Duyệt, áp luôn"): tiền vốn chỉ quản trị và người có việc 14 "xem tiền vốn" xem (CA-BR-010); nhân viên đối soát theo số lượng mỗi lần chốt ca (KHO-BR-019). '
    'Vẽ lại: CA-SCR-003 (việc 14 đổi tên "xem tiền vốn", mặc định không tích); KHO-SCR-001 (dòng nhập chỉ số lượng và tổng tiền, đơn giá chỉ cho việc 14, xem phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh kèm lý do); '
    'KHO-SCR-002 (cột giá trị chỉ cho việc 14); KHO-SCR-003 (danh sách số đếm khi chốt ca chờ xác nhận, nút xác nhận, chênh quy ra tiền chỉ cho việc 14); '
    'TT-SCR-002 (bảng số lượng: bán ra, đã dùng, còn lại, số đếm, chênh, lý do; nhắc món Chờ pha; nhắc nguyên liệu chưa đếm, không chặn; phần số lượng trong báo cáo ca); '
    'TT-SCR-003 (nhân viên chỉ xem số lượng đã bán và doanh thu); DON-SCR-006 (bỏ trường hợp ẩn tiền mặt dự kiến: mọi người xem); CA-SCR-005 có thêm loại lý do "chênh số đếm khi chốt ca". Chữ "Giá gốc món tặng" ở báo cáo ngày đổi thành "Tổng giá niêm yết món tặng". Số màn vẫn 24.\n'
    '- Công tắc vai (bản 0.11): menu bên trái (hoặc nút Menu ở màn hẹp) có ô chọn "Vai đang xem": Nhân viên (không có việc 14, không có việc 16) · Nhân viên có việc 14 (thấy tiền vốn, chưa có việc 16) · Quản trị (thấy tất cả). '
    'Mở thẳng một vai bằng địa chỉ `index.html?vai=nv`, `?vai=v14`, `?vai=qt` (thêm `#ID` để vào màn). Công tắc chỉ để xem thử hai chế độ; bản thật theo quyền thật ở CA-SCR-003.\n'
    '- Lý do (chat 2026-12-04, theo CA-BR-005)')

# ---------- mục 2 ----------
row2('CA-SCR-003', 3, lambda s: 'Cấp, thu hồi từng quyền, gồm việc 14 "xem tiền vốn" (mặc định không tích; hộp nổi trên CA-SCR-002)')
row2('KHO-SCR-001', 3, lambda s: 'Ghi phiếu nhập: chỉ số lượng và tổng tiền, đơn giá chỉ hiện cho quản trị và việc 14; xem lại phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh kèm lý do')
row2('KHO-SCR-002', 3, lambda s: 'Ghi lượng mất hoặc dùng ngoài công thức; cột giá trị chỉ hiện cho quản trị và việc 14 (hộp nổi trên DON-SCR-001)')
row2('KHO-SCR-003', 3, lambda s: 'Đếm thực và điều chỉnh tồn; xác nhận số đếm khi chốt ca (việc 9); chênh quy ra tiền chỉ hiện cho quản trị và việc 14')
row2('TT-SCR-002', 3, lambda s: 'Đếm tiền, đối soát quỹ; đếm nguyên liệu ở bảng số lượng (không có số tiền nào); đóng ca (hộp nổi trên DON-SCR-001)')
row2('TT-SCR-003', 3, lambda s: 'Xem số liệu cả ngày, gộp các ca đã chốt; mọi người xem số lượng đã bán và doanh thu, phần còn lại cần việc 16')
row2('TT-SCR-003', 4, lambda s: 'Mọi người đăng nhập (số lượng đã bán, doanh thu); ACT-001 hoặc nhân viên được cấp việc 16 (phần còn lại)')
row2('DON-SCR-006', 3, lambda s: s.replace('ca đang mở và tiền mặt dự kiến, món đang hết', 'ca đang mở và tiền mặt dự kiến (mọi người xem), món đang hết'))

# ---------- bảng phủ ----------
rep('| KHO-UC-001 | 5 | KHO-SCR-001 |\n', '| KHO-UC-001 | 5 | KHO-SCR-001 |\n| KHO-UC-001 | AF-4 | KHO-SCR-001 |\n')
rep('| KHO-UC-004 | 7 | KHO-SCR-003 |\n', '| KHO-UC-004 | 7 | KHO-SCR-003 |\n| KHO-UC-004 | AF-4 | KHO-SCR-003 |\n')
rep('| TT-UC-002 | 4 | TT-SCR-002 |\n',
    '| TT-UC-002 | 4 | TT-SCR-002 |\n| TT-UC-002 | 5a | TT-SCR-002 |\n| TT-UC-002 | 5b | TT-SCR-002 |\n| TT-UC-002 | 5c | TT-SCR-002 |\n| TT-UC-002 | 5d | TT-SCR-002 |\n| TT-UC-002 | 5e | TT-SCR-002 |\n')
rep('| TT-UC-002 | 6 | TT-SCR-002 |\n',
    '| TT-UC-002 | 6 | TT-SCR-002 |\n| TT-UC-002 | AF-5 | TT-SCR-002 |\n| TT-UC-002 | AF-6 | TT-SCR-002 |\n| TT-UC-002 | EF-4 | TT-SCR-002 |\n')
rep('| TT-UC-004 | 1 | TT-SCR-003 |\n', '| TT-UC-004 | 1 | TT-SCR-003 |\n| TT-UC-004 | AF-3 | TT-SCR-003 |\n')

# ---------- mục 4: luồng ----------
rep('  TTSCR002["TT-SCR-002 Chốt ca"] -- "Chốt ca" --> CASCR001["CA-SCR-001 Mở ca"]\n',
    '  TTSCR002["TT-SCR-002 Chốt ca"] -- "Chốt ca" --> CASCR001["CA-SCR-001 Mở ca"]\n'
    '  TTSCR002["TT-SCR-002 Chốt ca"] -- "Mở Chờ pha" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]\n'
    '  TTSCR002["TT-SCR-002 Chốt ca"] -- "Báo ngay" --> KHOSCR005["KHO-SCR-005 Báo cuối ngày"]\n')

# ---------- mục 5 ----------
section5('CA-SCR-003', '''
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Từng quyền | Bật / tắt | Không | Không có các việc cấm cấp; tài khoản mới chưa có quyền nào | CA-BR-006, CA-BR-007 |
| Xem tiền vốn (việc 14) | Bật / tắt, đặt riêng trong một khung có chú thích | Không | Mặc định tắt. Chú thích: giá nhập đã lưu (đơn giá, giá lô, tiền phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu, chênh đối soát quy ra tiền, báo cáo tiền vốn; người được cấp thấy toàn bộ tiền vốn ở mọi màn | CA-BR-003, CA-BR-010, CA-FR-031, CA-FR-036 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu quyền | ACT-001 | Ghi người, giờ | CA-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Không phải quản trị | Chỉ Quản trị được cấp quyền. | lỗi | CA-BR-007 |
| Bật việc 14 | Nhân viên (tên) sẽ thấy giá nhập, giá vốn, lãi gộp và mọi số tiền vốn ở mọi màn. | cảnh báo | CA-BR-010, CA-UC-006 bước 2 (câu chữ: đề xuất) |
| Lưu xong | Đã lưu quyền. | thành công | CA-BR-006 |
''')

section5('KHO-SCR-001', '''
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Ngày, nơi mua | Ngày, chữ | Có |  | CA-BR-001 |
| Mặt mặt hàng | Ô chọn một | Có | Mặt hàng đã khai | KHO-BR-004 |
| Số lượng theo đơn vị mua | Số | Có | Số dương; có quy đổi | KHO-BR-004 |
| Số trái, tổng kg (trái cây) | Số | Khi là trái cây |  | KHO-BR-005 |
| Tổng tiền đã trả | Số tiền (đ) | Có | Số dương; người có việc 8 chỉ nhập số lượng và tổng tiền | MENU-BR-004, CA-BR-010 |
| Quy đổi | Chỉ xem | — | Lượng quy đổi về đơn vị gốc, hiện cho mọi người nhập | KHO-BR-004, KHO-FR-006 |
| Đơn giá theo đơn vị gốc | Chỉ xem, cột và dòng xem trước | — | Chỉ quản trị và người có việc 14; người khác không thấy | CA-BR-010, KHO-FR-006, CA-FR-036 |
| Phiếu cũ | Chỉ xem, mở bằng nút Xem phiếu cũ | — | Mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng; đơn giá chỉ cho việc 14 | KHO-BR-001, KHO-FR-057 |
| Tổng tiền mới | Số tiền (đ) | Có, khi sửa | Số dương; ghi bằng dòng điều chỉnh, không sửa dòng cũ | KHO-BR-001, KHO-FR-010, KHO-FR-057 |
| Ô chọn lý do (sửa tổng tiền) | Ô chọn theo danh sách cấu hình loại "Điều chỉnh kho", thêm ô Khác; chọn Khác thì hiện ô nhập | Có | Khác: phải nhập; chưa đủ thì nút ghi mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Thêm dòng | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Thêm một dòng vào phiếu đang ghi | KHO-SCR-001 |
| Xác nhận phiếu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi lô, chỉ ghi thêm | KHO-SCR-001 |
| Xem phiếu cũ | Người có việc 8 | Hiện phiếu nhập cũ (không đơn giá nếu không có việc 14) | KHO-SCR-001 |
| Sửa tổng tiền | Người có việc 8 | Mở khung nhập tổng tiền mới và lý do | KHO-SCR-001 |
| Ghi dòng điều chỉnh | Người có việc 8 | Ghi dòng điều chỉnh tiền kèm lý do; dòng cũ giữ nguyên | KHO-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Số sai | Số lượng và tiền phải lớn hơn 0. | lỗi | KHO-UC-001 EF-1 |
| Chưa có quy đổi | Chưa khai quy đổi cho đơn vị này. | cảnh báo | KHO-BR-004 |
| Thêm dòng xong | Đã thêm dòng. Bấm Xác nhận phiếu để ghi. | thành công | KHO-UC-001 bước 2 (câu chữ: đề xuất) |
| Lưu xong | Đã ghi phiếu nhập. | thành công | KHO-BR-001 |
| Sửa tổng tiền xong | Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. | thành công | KHO-UC-001 AF-4, KHO-FR-057 |
| Không có quyền việc 8 | Bạn không có quyền làm việc này. | lỗi | KHO-FR-057, CA-BR-003 |
'''.replace('Mặt mặt hàng', 'Mặt hàng'))

section5('KHO-SCR-002', '''
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Nguyên liệu hoặc món | Chọn | Có | Trừ loại nhân viên tự kiểm soát | KHO-BR-016 |
| Số lượng | Số | Có | Lớn hơn 0 | KHO-BR-007 |
| Đơn liên quan | Chọn | Không |  | KHO-BR-007 |
| Lý do | Chọn danh sách | Theo cài đặt |  | KHO-BR-007, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Giá trị (dòng đang ghi và cột "Giá trị" của bảng "Đã ghi trong ca") | Chỉ xem | — | Lượng × giá lô đang dùng; chỉ quản trị và người có việc 14, người khác không thấy cột này, vẫn thấy lượng | CA-BR-010, KHO-FR-015, CA-FR-036 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Ghi | ACT-001, ACT-002 | Trừ kho, vào danh sách cho quản trị | KHO-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Thiếu lý do | Chọn lý do. | lỗi | CA-BR-005 |
| Ghi xong | Đã ghi. | thành công | KHO-BR-008 |
''')

section5('KHO-SCR-003', '''
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Danh sách số đếm khi chốt ca chờ xác nhận | Chỉ xem, mỗi nguyên liệu một dòng (số đếm mới nhất) | — | Nguyên liệu, ca, giờ đếm, người đếm, còn theo hệ thống, số đếm, chênh (đánh dấu vượt mức); số đếm cũ hơn của cùng nguyên liệu chỉ lưu | KHO-BR-019, KHO-FR-054 |
| Chênh quy ra tiền | Chỉ xem, cột | — | Lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng; chỉ quản trị và người có việc 14 | CA-BR-010, KHO-FR-056 |
| Lý do của nhân viên | Ô chọn một trong danh sách loại "chênh số đếm khi chốt ca" | Có, khi xác nhận | Người có việc 9 giữ hoặc đổi lý do | KHO-BR-019, CA-BR-005 |
| Số đếm thực (đối soát theo lịch) | Số, 1 chữ số thập phân | Có | Đơn vị gốc hoặc đơn vị mua | KHO-BR-011, KHO-BR-012 |
| Lý do chênh (đối soát theo lịch) | Chọn danh sách | Khi vượt mức | Không tắt được | KHO-BR-002, KHO-BR-015 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xác nhận (một nguyên liệu) | Người có việc 9 (CA-BR-006) | Ghi dòng điều chỉnh bằng chênh tính theo tồn tính tại giờ đếm; số đếm cũ hơn của cùng nguyên liệu đánh dấu "không dùng" | KHO-SCR-003 |
| Xác nhận tất cả | Người có việc 9 (CA-BR-006) | Như trên cho mọi dòng chờ | KHO-SCR-003 |
| Đếm lại | Người có việc 9 | Nhập số đếm mới ở bảng đối soát theo lịch | KHO-SCR-003 |
| Xác nhận đối soát | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi dòng điều chỉnh, lưu biên bản | KHO-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Còn món chờ pha | Còn món chờ pha, tồn tính chưa đủ. | lỗi | KHO-UC-004 EF-2 |
| Thiếu lý do | Còn mặt hàng vượt mức chưa có lý do. | lỗi | KHO-BR-002 |
| Thiếu lý do (chênh trong mức) | Chọn lý do. | lỗi | KHO-BR-019, CA-BR-005 |
| Xác nhận số đếm xong | Đã xác nhận số đếm của (nguyên liệu). Đã ghi điều chỉnh tồn. | thành công | KHO-UC-004 AF-4, KHO-FR-055 (câu chữ: đề xuất) |
| Hết số đếm chờ | Không còn số đếm chờ xác nhận. | cảnh báo | KHO-FR-054 (câu chữ: đề xuất) |
| Lưu xong | Đã lưu đối soát. | thành công | KHO-BR-011 |
''')

section5('TT-SCR-002', '''
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tiền mặt phải có | Chỉ xem | — | Đầu ca + thu − chi | TT-BR-004 |
| Tiền đếm thực | Số tiền (đ) | Có | Số không âm | TT-BR-004 |
| Lý do lệch | Chọn danh sách | Khi lệch khác 0 | Không tắt được | TT-BR-004, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Bán ra theo món | Chỉ xem | — | Số ly từng món của ca, gồm dòng tặng; không có số tiền | TT-FR-026, CA-BR-010 |
| Đã dùng trong ca | Chỉ xem, từng nguyên liệu | — | Theo công thức, ngoài công thức, làm lại; không có số tiền | TT-FR-026, CA-BR-010 |
| Còn lại (hệ thống) | Chỉ xem, từng nguyên liệu | — | Tồn tính tại lúc đếm; không có số tiền | TT-FR-026, KHO-BR-019 |
| Số đếm | Số, 1 chữ số thập phân | Không (chưa đếm thì chỉ nhắc) | Không âm; đơn vị gốc hoặc đơn vị mua; nguyên liệu tự kiểm soát (gồm trà ủ) báo số còn | KHO-BR-019, TT-FR-027 |
| Chênh | Chỉ xem | — | Số đếm − còn lại; đánh dấu vượt mức cho phép | KHO-BR-019, KHO-BR-015, TT-FR-027 |
| Lý do chênh (hộp lý do) | Ô chọn theo danh sách loại "chênh số đếm khi chốt ca", thêm ô Khác; hiện cho nguyên liệu đang chọn có chênh khác 0 | Chênh vượt mức: luôn bắt buộc; trong mức theo cài đặt (mặc định bật) | Chưa có lý do thì không lưu số đếm của nguyên liệu đó (coi như chưa đếm) | KHO-BR-002, CA-BR-005, TT-FR-028 |
| Nhắc món Chờ pha | Dòng nhắc; nút Mở Chờ pha, Bỏ qua | — | Không chặn đếm, không chặn chốt ca | TT-UC-002 AF-6, TT-FR-030 |
| Nhắc nguyên liệu chưa đếm | Dòng nhắc; nút Đếm tiếp, Vẫn chốt ca; hiện khi bấm Chốt ca mà còn nguyên liệu chưa đếm hoặc chưa lưu | — | Chỉ nhắc, không chặn; chưa đếm thì tồn không đổi | TT-UC-002 AF-5, TT-FR-029 |
| Nhắc báo cuối ngày, đối soát | Dòng nhắc; nút Báo ngay, Bỏ qua | — | Không chặn chốt ca, không theo mốc ngày | KHO-BR-017 |
| Xem trước báo cáo ca | Chỉ xem, mở rộng được | — | Số đơn, doanh thu, hình thức, cách trả, khoản chi, lệch quỹ; phần số lượng: bán ra theo món, đã dùng, còn lại, số đếm, chênh, lý do; không có tiền vốn | TT-UC-002 bước 8, CA-BR-010 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Chốt ca | Người chịu trách nhiệm ca hoặc người có quyền | Đóng ca, lập báo cáo ca; số đếm lưu ở trạng thái chờ xác nhận, chưa điều chỉnh tồn; còn nguyên liệu chưa đếm thì nhắc trước | CA-SCR-001 |
| Mở Chờ pha | ACT-001, ACT-002 | Mở màn hàng chờ pha để pha xong hoặc huỷ món | DON-SCR-003 |
| Đếm tiếp | ACT-001, ACT-002 | Đưa con trỏ tới nguyên liệu chưa đếm đầu tiên | TT-SCR-002 |
| Vẫn chốt ca | Người chịu trách nhiệm ca hoặc người có quyền | Chốt dù còn nguyên liệu chưa đếm | CA-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Còn đơn chưa thu | Còn đơn chưa thu, chưa chốt được. | lỗi | TT-UC-002 AF-2 |
| Còn lỗi tạm thời | Còn lỗi tạm thời chưa đóng. | lỗi | DON-BR-005 |
| Lệch quỹ | Lệch (số tiền). Chọn lý do. | cảnh báo | TT-BR-004 |
| Chưa báo cuối ngày | Còn nguyên liệu chưa báo kể từ lần báo trước. Báo ngay hoặc bỏ qua. | cảnh báo | KHO-BR-017 |
| Còn món Chờ pha | Còn (số) món đang chờ pha. Pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết. Vẫn đếm và chốt ca được. | cảnh báo | TT-UC-002 AF-6 (câu chữ: đề xuất, DOC-04 câu 46) |
| Còn nguyên liệu chưa đếm | Còn (số) nguyên liệu chưa đếm: (tên). Chưa đếm thì không có số đếm và tồn không đổi. Đếm tiếp hoặc vẫn chốt ca. | cảnh báo | TT-UC-002 AF-5, TT-FR-029 (câu chữ: đề xuất) |
| Số đếm sai | Số không hợp lệ. | lỗi | TT-FR-027 |
| Chênh chưa có lý do | Chọn lý do. | lỗi | TT-UC-002 EF-4, TT-FR-028 |
''')

section5('TT-SCR-003', '''
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Ngày | Ô chọn một | Có | Chỉ các ca đã chốt có giờ mở trong ngày | TT-BR-006 |
| Số lượng đã bán theo món | Chỉ xem | — | Mọi người đăng nhập đều xem | TT-BR-006, TT-FR-025 |
| Doanh thu (tổng, theo món, theo hình thức, theo cách trả) | Chỉ xem | — | Mọi người đăng nhập đều xem | TT-BR-006, TT-FR-025 |
| Số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm | Chỉ xem | — | Chỉ quản trị và người có việc 16; nhân viên không có việc 16 không thấy (đề xuất, DOC-04 câu 47); không có giá vốn, lãi | TT-BR-006, CA-BR-003, CA-BR-010 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Chọn ngày | Mọi người đăng nhập | Hiện báo cáo ngày (đủ hoặc chỉ số lượng và doanh thu, theo quyền) | TT-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Quán nghỉ | Không có ca (quán nghỉ). | cảnh báo | TT-UC-004 AF-1 |
| Còn ca mở | Ca chưa chốt, không cộng vào báo cáo. | cảnh báo | TT-UC-004 AF-2 |
| Không có việc 16 | Bạn chỉ xem số lượng đã bán và doanh thu. Khoản chi, lệch quỹ, chuyển khoản cần kiểm cần quyền xem báo cáo mọi ca (việc 16). | cảnh báo | TT-UC-004 AF-3 (câu chữ: đề xuất, DOC-04 câu 47) |
''')

# DON-SCR-006: bỏ trường hợp ẩn tiền mặt dự kiến
rep('| Tiền mặt dự kiến | Chỉ xem | — | Đầu ca + thu tiền mặt − chi tiền mặt tới lúc xem; ai được xem: DOC-05 câu 34 | TT-BR-004 |',
    '| Tiền mặt dự kiến | Chỉ xem | — | Đầu ca + thu tiền mặt − chi tiền mặt tới lúc xem; mọi người đang đăng nhập đều xem, không có trường hợp ẩn (DOC-05 câu 34; CR-026) | TT-BR-004, DON-FR-063 |')

# ---------- mục 8 ----------
rep('- Bản 0.10 (2026-12-07, BA-06):',
    '- Bản 0.11 (2026-12-07, BA-05): vẽ lại CA-SCR-003, KHO-SCR-001, 002, 003, TT-SCR-002, 003, sửa chữ DON-SCR-006 theo CR-026 (chủ quán duyệt trong chat: "Duyệt, áp luôn"); thêm công tắc vai ở prototype. Ý chính #4 → `hỏi lại` (CR-026); #1, #2, #3 giữ `ok` (số màn vẫn 24, bố cục và đường đi chính không đổi). Sửa tay mục 5 và prototype, không chạy sinh-doc19.py (bằng chứng: `bang-chung/BA-05/v11.py`, `v11-doc.py`, bản trước `bang-chung/BA-05/truoc-0.11/`).\n'
    '- Bản 0.10 (2026-12-07, BA-06):')
save(P, t)

# ---------- DOC-06: tham chiếu DOC-19 ----------
P6 = 'tai-lieu/DOC-06-srs.md'
t = load(P6)
rep('DOC-19 phiên bản 0.10 (chưa vẽ lại theo CR-026) (Draft, 24 màn hình;', 'DOC-19 phiên bản 0.11 (Draft, 24 màn hình;')
rep('CR-026 chưa vẽ ở DOC-19; màn hình theo CR-013 … CR-025 đã vẽ ở DOC-19 0.8, 0.9, chờ chốt lại).',
    'màn hình theo CR-013 … CR-026 đã vẽ ở DOC-19 0.8, 0.9, 0.11, chờ chốt lại).')
rep('DOC-06 0.7; DOC-19 chưa vẽ lại.', 'DOC-06 0.7; DOC-19 đã vẽ lại ở 0.11.')
save(P6, t)

# ---------- DOC-18: trạng thái CR-026 ----------
P18 = 'tai-lieu/DOC-18-change-request.md'
t = load(P18)
rep('| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt, áp luôn"); đã áp DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 chưa vẽ lại; chưa Implemented |',
    '| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt, áp luôn"); đã áp DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 0.11 đã vẽ; chưa Implemented |')
rep('→ Approved; đã áp vào DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 chưa vẽ lại; chưa Implemented.',
    '→ Approved; đã áp vào DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 0.11 đã vẽ (`bang-chung/BA-05/v11.py`); chưa Implemented.')
save(P18, t)
print('ok')
