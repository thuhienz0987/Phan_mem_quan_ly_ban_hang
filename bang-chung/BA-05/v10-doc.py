# Bản 0.9: sửa trực tiếp DOC-19 theo CR-024, CR-025 (không chạy sinh-doc19.py). Đi cùng v10.py (index.html).
P = 'tai-lieu/DOC-19-prototype.md'
t = open(P, encoding='utf-8', newline='').read().replace('\r\n', '\n')
def rep(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:60])
    t = t.replace(a, b)

rep('| 0.8 | 2026-12-07 | Draft | BA-05 | mvp |', '| 0.9 | 2026-12-07 | Draft | BA-05 | mvp |')
rep('| 1 | 24 màn hình cho mọi use case mức Must | Mục 2 | ok |',
    '| 1 | 24 màn hình cho mọi use case mức Must | Mục 2 | hỏi lại (CR-025: DON-SCR-006 nâng Must, thêm DON-UC-007; CR-024: DON-SCR-001 thêm DON-UC-003) |')
rep('| 4 | Trường, nút, câu thông báo của từng màn hình | Mục 5 | ok |',
    '| 4 | Trường, nút, câu thông báo của từng màn hình | Mục 5 | hỏi lại (CR-024, CR-025: sửa DON-SCR-001 và viết lại DON-SCR-006; các màn khác giữ nguyên) |')
rep('- Dựa trên: DOC-05 phiên bản 0.7, DOC-04 phiên bản 0.7.', '- Dựa trên: DOC-05 phiên bản 0.8, DOC-04 phiên bản 0.8.')
rep('- Lý do (chat 2026-12-04, theo CA-BR-005)',
    '- Bản 0.9 (chat 2026-12-07, CR-024, CR-025): màn Bán hàng (DON-SCR-001) chọn một hoặc nhiều bàn (ghép bàn), bàn đang có khách tô màu và ghi số phút ngồi, khi bàn đang có khách thì chọn gọi thêm cho nhóm đang ngồi hoặc nhóm mới ngồi chung, đánh dấu từng nhóm về, nút Tổng quan. Màn Tổng quan quán (DON-SCR-006) nâng Must, chỉ xem: 12 bàn (trống hay có khách, giờ vào, thời gian ngồi, tiền các đơn của bàn), đơn chờ pha, đơn chưa thu, ca đang mở và tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết (để trống khi chưa có KHO-UC-005). Số màn vẫn 24. Dữ liệu bàn và nhóm là dữ liệu giả; điểm còn đề xuất giữ nguyên như DOC-05 câu 34–37, DOC-04 câu 45.\n- Lý do (chat 2026-12-04, theo CA-BR-005)')

# mục 2
rep('| DON-SCR-001 | Bán hàng | Ghi đơn tại quán hoặc mang đi | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-001) | DON-UC-001 |  |',
    '| DON-SCR-001 | Bán hàng | Ghi đơn tại quán (một hoặc nhiều bàn; bàn có khách thì chọn nhóm) hoặc mang đi; đánh dấu từng nhóm về | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-001) | DON-UC-001, DON-UC-003 |  |')
rep('| DON-SCR-006 | Tổng quan quán | Xem cùng lúc: 12 bàn có khách hay trống, đơn chờ pha, đơn chưa thu, ca, quỹ, món và nguyên liệu cần chú ý | ACT-001, ACT-002 | Should (đề xuất nâng Must, CR-025) | [bản vẽ](prototype/index.html#DON-SCR-006) | DON-UC-003 |  |',
    '| DON-SCR-006 | Tổng quan quán | Màn chỉ xem: 12 bàn (trống hay có khách, giờ vào, thời gian ngồi, tiền), đơn chờ pha, đơn chưa thu, ca đang mở và tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-006) | DON-UC-007, DON-UC-003 |  |', 1)

# bảng phủ UC
rep('| DON-UC-001 | 2 | DON-SCR-001 |\n', '| DON-UC-001 | 2 | DON-SCR-001 |\n| DON-UC-001 | AF-10 | DON-SCR-001 |\n')
rep('| DON-UC-002 | 5 | DON-SCR-003 |\n', '| DON-UC-002 | 5 | DON-SCR-003 |\n| DON-UC-003 | 3 | DON-SCR-006 |\n| DON-UC-003 | AF-1 | DON-SCR-001 |\n')
rep('| DON-UC-006 | 5 | DON-SCR-005 |\n', '| DON-UC-006 | 5 | DON-SCR-005 |\n| DON-UC-007 | 1 | DON-SCR-001 |\n| DON-UC-007 | AF-1 | DON-SCR-006 |\n| DON-UC-007 | AF-2 | DON-SCR-006 |\n')

# mục 4: luồng
rep('  DONSCR006["DON-SCR-006 Tổng quan quán"] -- "Mở Chờ pha" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]\n',
    '  DONSCR006["DON-SCR-006 Tổng quan quán"] -- "Mở Chờ pha" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]\n  DONSCR006["DON-SCR-006 Tổng quan quán"] -- "Về Bán hàng" --> DONSCR001["DON-SCR-001 Bán hàng"]\n')

# mục 5 DON-SCR-001
rep('| Số bàn | Chọn 1–12 | Khi tại quán |  | DON-BR-003 |',
    '| Số bàn | Ô chọn 1–12, chọn một hoặc nhiều bàn (nhóm đông ghép bàn) | Khi tại quán | Ít nhất 1 bàn | DON-BR-003, DON-BR-010 |')
rep('| Ô bàn | Ô chọn; bàn đang có khách được tô màu và ghi số phút | — | Cùng dữ liệu với DON-SCR-006 | DON-BR-003 |',
    '| Ô bàn | Ô chọn; bàn đang có khách được tô màu và ghi số phút ngồi | — | Cùng dữ liệu với DON-SCR-006 (DON-FR-068) | DON-BR-010 |\n'
    '| Chọn nhóm khi bàn có khách | Ô chọn một: gọi thêm cho nhóm đang ngồi (hiện bàn, giờ vào, số phút) hoặc nhóm mới ngồi chung | Khi bàn đã chọn đang có khách | Bàn chỉ có một nhóm thì chọn sẵn "gọi thêm" (đề xuất, DOC-05 câu 36); nhóm mới có giờ vào riêng | DON-BR-010 |\n'
    '| Danh sách nhóm của bàn | Chỉ xem: đơn và tiền từng nhóm, nút "Nhóm (tên) về" | — | Hiện khi bàn đã chọn đang có khách | DON-BR-010 |')
rep('| Tổng quan | ACT-001, ACT-002 | Mở màn Tổng quan quán | DON-SCR-006 |',
    '| Tổng quan | ACT-001, ACT-002 | Mở màn Tổng quan quán | DON-SCR-006 |\n| Nhóm (tên) về | ACT-001, ACT-002 | Ghi giờ ra cho nhóm; bàn chỉ Trống khi không còn nhóm nào chưa về; còn đơn chưa thu thì chặn (đề xuất, DOC-05 câu 35) | DON-SCR-001 |')
rep('| Mất internet | Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ. | cảnh báo | DON-UC-001 AF-2 |\n',
    '| Mất internet | Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ. | cảnh báo | DON-UC-001 AF-2 |\n'
    '| Chưa chọn bàn (tại quán) | Chọn ít nhất một bàn. | cảnh báo | DON-UC-001 bước 1 |\n'
    '| Bàn có khách, chưa chọn nhóm | Bàn đang có khách. Chọn gọi thêm cho một nhóm hoặc nhóm mới ngồi chung. | cảnh báo | DON-UC-001 AF-10 (đề xuất, DOC-06 DON-FR-056) |\n'
    '| Nhóm về còn đơn chưa thu | Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống. | cảnh báo | DON-BR-002, DON-FR-069 |\n'
    '| Nhóm về, bàn trống | Bàn (số) đã trống. Đã ghi giờ ra. | thành công | DON-UC-003 bước 4 |\n'
    '| Nhóm về, bàn còn nhóm khác | Nhóm (tên) đã về. Đã ghi giờ ra. Bàn (số) vẫn còn nhóm khác. | thành công | DON-UC-003 AF-1 (đề xuất) |\n')

# mục 5 DON-SCR-006: viết lại
i = t.index('### DON-SCR-006 — Tổng quan quán\n\n**Trường dữ liệu**'); j = t.index('### CA-SCR-002 — Tài khoản\n\n**Trường dữ liệu**')
new = '''### DON-SCR-006 — Tổng quan quán

Màn chỉ xem (DON-FR-066): số liệu không sửa được ở đây; chỉ khung chi tiết của một bàn có nút ghi đơn và đánh dấu nhóm về (DON-FR-067).

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Bàn 1–12 | Ô bấm, tô màu: Trống / Có khách | — | Bàn có khách ghi số nhóm, giờ vào, thời gian ngồi (từ giờ vào sớm nhất của nhóm còn ngồi), tiền các đơn của bàn, tách phần chưa thu; chỉ trong phần mềm của quán (đề xuất, DOC-04 câu 45) | DON-BR-010 |
| Chi tiết bàn | Chỉ xem, hiện khi bấm một bàn | — | Các nhóm đang ngồi (giờ vào, đơn, tiền), nhóm đã về (giờ ra) | DON-BR-010 |
| Chờ pha | Chỉ xem | — | Số đơn và số món đang chờ pha | DON-FR-061 |
| Chưa thu | Chỉ xem | — | Số đơn và tổng tiền còn phải thu của ca đang mở (Chờ thanh toán, trả sau) | DON-BR-002 |
| Ca đang mở | Chỉ xem | — | Người chịu trách nhiệm, giờ mở; chưa mở ca thì ghi "Chưa mở ca" | CA-BR-004 |
| Tiền mặt dự kiến | Chỉ xem | — | Đầu ca + thu tiền mặt − chi tiền mặt tới lúc xem; ai được xem: DOC-05 câu 34 | TT-BR-004 |
| Món đang hết | Danh sách | — | Món và nguyên liệu đang báo hết | MENU-BR-007 |
| Nguyên liệu sắp hết | Danh sách | — | Từ cảnh báo của KHO-UC-005; chưa có thì để trống | KHO-BR-013 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Bấm một bàn | ACT-001, ACT-002 | Hiện nhóm và đơn của bàn | DON-SCR-006 |
| Ghi đơn cho bàn | ACT-001, ACT-002 | Mở màn Bán hàng với bàn đã chọn sẵn | DON-SCR-001 |
| Nhóm (tên) về | ACT-001, ACT-002 | Ghi giờ ra cho nhóm; bàn chỉ Trống khi không còn nhóm nào chưa về | DON-SCR-006 |
| Mở lại (nhóm về nhầm) | Người có quyền | Nhóm ngồi lại, giữ giờ ra cũ trong nhật ký; lý do theo danh sách còn là đề xuất (DOC-05 câu 37) | DON-SCR-006 |
| Mở Chờ pha | ACT-001, ACT-002 | Mở màn hàng chờ pha | DON-SCR-003 |
| Về Bán hàng | ACT-001, ACT-002 | Mở màn Bán hàng | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Bàn trống | Bàn (số) trống. | thành công | DON-UC-003 |
| Nhóm về, bàn trống | Bàn (số) đã trống. Đã ghi giờ ra. | thành công | DON-UC-003 bước 4 |
| Nhóm về, bàn còn nhóm khác | Nhóm (tên) đã về. Đã ghi giờ ra. Bàn (số) vẫn còn nhóm khác. | thành công | DON-UC-003 AF-1 (đề xuất) |
| Nhóm về còn đơn chưa thu | Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống. | cảnh báo | DON-BR-002, DON-FR-069 |
| Chưa mở ca | Chưa mở ca. | cảnh báo | DON-FR-063 |
| Mở lại nhóm | Đã mở lại nhóm (tên). | cảnh báo | DON-FR-070 (đề xuất) |

'''
t = t[:i] + new + t[j:]
# mục 8
rep('- [x] Đã chốt → mở viết SRS (DOC-06).', '- [x] Đã chốt → mở viết SRS (DOC-06).\n- Bản 0.9 (Draft) đổi DON-SCR-001, DON-SCR-006 theo CR-024, CR-025; chưa chốt lại (ô chốt trên ghi bản 0.7).')
open(P, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n'))
print('ok')
