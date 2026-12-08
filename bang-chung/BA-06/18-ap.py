# BA-06 lượt 18 (2026-12-08): chủ quán quyết sửa DOC-06 và DOC-19 cho khớp DOC-07 (chat: "quyết sửa doc 6 và 19").
# DOC-06 0.8 -> 0.9, DOC-19 0.12 -> 0.13, prototype index.html sửa tay. Không chạy sinh-doc19.py.
# Bản trước: bang-chung/BA-06/18-truoc/. Chạy từ thư mục gốc dự án: python bang-chung/BA-06/18-ap.py
import sys
sys.stdout.reconfigure(encoding='utf-8')

NGUON = 'chủ quán quyết sửa trong chat 2026-12-08'


class Doc:
    def __init__(self, p):
        self.p = p
        self.t = open(p, encoding='utf-8', newline='').read()
        self.crlf = '\r\n' in self.t
        self.t = self.t.replace('\r\n', '\n')

    def rep(self, a, b, n=1):
        c = self.t.count(a)
        assert c == n, (self.p, c, a[:90])
        self.t = self.t.replace(a, b)

    def in_sec(self, start, a, b, end='\n### '):
        """Thay a -> b (lần đầu) trong đoạn từ start tới tiêu đề kế tiếp."""
        i = self.t.rindex(start)  # DOC-19: lấy mục chi tiết (mục 5), không lấy mục 3
        j = self.t.find(end, i + len(start))
        j = len(self.t) if j < 0 else j
        seg = self.t[i:j]
        assert seg.count(a) == 1, (self.p, start, seg.count(a), a[:90])
        self.t = self.t[:i] + seg.replace(a, b) + self.t[j:]

    def save(self):
        t = self.t.replace('\n', '\r\n') if self.crlf else self.t
        open(self.p, 'w', encoding='utf-8', newline='').write(t)


# =====================================================================
# DOC-06
# =====================================================================
d6 = Doc('tai-lieu/DOC-06-srs.md')
d6.rep('| 0.8 | 2026-12-08 | Draft | BA-06 | mvp |', '| 0.9 | 2026-12-08 | Draft | BA-06 | mvp |')
d6.rep('> Bản 0.8 (2026-12-08): ghi trả lời',
       '> Bản 0.9 (2026-12-08, ' + NGUON + ': "quyết sửa doc 6 và 19"): sửa mục 3.3 (và TT-FR-025 mục 3.1) cho khớp DOC-07 0.1 đã duyệt (mục 7 câu 1, 2, 5, 6, 52, 61, 68, 71, 77, 91). '
       'Chữ thông báo: MENU-FR-009 "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.", "Thiếu bước làm.", "Nguyên liệu chưa có trong danh mục."; '
       'MENU-FR-012 chưa chọn đơn vị gốc thì ô tô đỏ, đơn vị gốc khoá khi đã có dòng kho; MENU-FR-018 "Bạn không có quyền mở bán lại. Nhờ quản trị."; '
       'TT-FR-004 "Khoản chi chưa được duyệt, không lưu.", "Không tự duyệt khoản chi của mình."; CA-FR-001, CA-FR-006 trống mật khẩu hoặc không có người chịu trách nhiệm thì nút mờ, không hiện chữ; '
       'CA-FR-009 "Mật khẩu 6–50 ký tự và hai lần phải khớp." (được trùng mật khẩu cũ); CA-FR-034 tách chữ: "Chỉ Quản trị được cấp quyền." cho cấp, thu hồi quyền, '
       '"Chỉ Quản trị làm được việc này." cho các việc riêng quản trị còn lại (cả DON-FR-054); KHO-FR-010 thiếu lý do thì nút ghi mờ, không hiện chữ; '
       'TT-FR-025 ghi rõ người không có việc 16 không thấy số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm. '
       'Không mở CR (chủ quán đã quyết trong chat). Mục `ok` giữ `ok` (TT-FR-025, ý chính #8): chữ chỉ khớp tài liệu đã duyệt; nguồn: ' + NGUON + '. '
       'Không sửa: MENU-FR-001 "Món không còn" (DOC-07 câu 18 chưa chốt cách), DOC-05 TT-UC-004 AF-3. Bằng chứng `bang-chung/BA-06/18-sua-doc06-doc19.md`.\n'
       '> Bản 0.8 (2026-12-08): ghi trả lời')
d6.rep('DOC-05 phiên bản 0.11, DOC-19 phiên bản 0.12 (Draft, 24 màn hình;',
       'DOC-05 phiên bản 0.11, DOC-19 phiên bản 0.13 (Draft, 24 màn hình;')

# 3.1 TT-FR-025
d6.rep('người không có việc 16 chỉ thấy số lượng đã bán theo món và doanh thu (CR-026 câu E; chủ quán, DOC-04 câu 47);',
       'người không có việc 16 chỉ thấy số lượng đã bán theo món và doanh thu, không thấy số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm (CR-026 câu E; chủ quán, DOC-04 câu 47; DOC-07 TT-AC-081);')

# 3.3
d6.rep('| MENU-FR-009 | Các dòng công thức | Kiểm theo MENU-BR-002, KHO-BR-005 | Cho lưu hoặc đánh dấu dòng sai | Sai → không lưu, dòng sai tô đỏ, báo "Số không hợp lệ." |',
       '| MENU-FR-009 | Các dòng công thức | Kiểm theo MENU-BR-002, KHO-BR-005 | Cho lưu hoặc đánh dấu dòng sai | Không lưu, phần sai tô đỏ. Lượng ≤ 0 hoặc thiếu dòng cho hình thức có giá → "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán."; thiếu bước làm → "Thiếu bước làm."; nguyên liệu không có trong danh mục → "Nguyên liệu chưa có trong danh mục." |')
d6.rep('| Nguyên liệu mới trong danh mục | Tên trùng hoặc trống → không lưu, báo "Tên đã có hoặc giá không hợp lệ." |',
       '| Nguyên liệu mới trong danh mục | Tên trùng hoặc trống → không lưu, ô Tên tô đỏ, báo "Tên đã có hoặc giá không hợp lệ."; chưa chọn đơn vị gốc → không lưu, ô Đơn vị gốc tô đỏ; nguyên liệu đã có dòng kho → ô Đơn vị gốc khoá |')
d6.rep('| MENU-FR-018 | Lệnh mở bán lại | Kiểm quyền; bỏ trạng thái hết, ghi người, giờ | Món / nguyên liệu bán lại được | Không có quyền → "Bạn không có quyền làm việc này." |',
       '| MENU-FR-018 | Lệnh mở bán lại | Kiểm quyền; bỏ trạng thái hết, ghi người, giờ | Món / nguyên liệu bán lại được | Không có quyền → "Bạn không có quyền mở bán lại. Nhờ quản trị.", ghi nhật ký lần thử |')
d6.rep('Sai mật khẩu → "Sai tên tài khoản hoặc mật khẩu."; không có quyền → "Bạn không có quyền làm việc này." |',
       'Sai mật khẩu → "Sai tên tài khoản hoặc mật khẩu."; không có quyền → "Bạn không có quyền làm việc này."; chọn không đồng ý → "Khoản chi chưa được duyệt, không lưu."; nhân viên tự duyệt khoản của mình → "Không tự duyệt khoản chi của mình." |')
d6.rep('| Đăng nhập thành công | xem CA-FR-002 … CA-FR-004 |',
       '| Đăng nhập thành công | xem CA-FR-002 … CA-FR-004; mật khẩu trống → nút xác nhận mờ, không hiện chữ, không tính là một lần sai |')
d6.rep('| Dữ liệu mở ca | Sai → "Giá trị phải là số không âm." |',
       '| Dữ liệu mở ca | Tiền sai → "Giá trị phải là số không âm."; không có người chịu trách nhiệm → nút Mở ca mờ, không hiện chữ |')
d6.rep('| Mật khẩu mới | Sai cũ → "Mật khẩu cũ không đúng." |',
       '| Mật khẩu mới | Sai cũ → "Mật khẩu cũ không đúng."; mật khẩu mới sai độ dài hoặc nhập lại không khớp → "Mật khẩu 6–50 ký tự và hai lần phải khớp." (mật khẩu mới được trùng mật khẩu cũ) |')
d6.rep('| Cho hoặc từ chối, ghi nhật ký | "Chỉ Quản trị được cấp quyền." |',
       '| Cho hoặc từ chối, ghi nhật ký | Cấp, thu hồi quyền → "Chỉ Quản trị được cấp quyền."; các việc riêng quản trị còn lại (tạo, khoá tài khoản, đặt lại mật khẩu, đổi vai trò; xoá dữ liệu khách; đánh dấu "đã xem"; khai tài khoản nhận chuyển khoản; sửa mẫu phiếu in) → "Chỉ Quản trị làm được việc này." |')
d6.rep('Không phải Quản trị → "Bạn không có quyền làm việc này."; mất điện giữa chừng',
       'Không phải Quản trị → "Chỉ Quản trị làm được việc này." (CA-FR-034); mất điện giữa chừng')
d6.rep('| KHO-FR-010 | Dòng gốc, lượng chênh hoặc tiền chênh, lý do | Ghi dòng điều chỉnh (loại luôn bắt buộc lý do) | Dòng điều chỉnh | "Chọn lý do." |',
       '| KHO-FR-010 | Dòng gốc, lượng chênh hoặc tiền chênh, lý do | Ghi dòng điều chỉnh (loại luôn bắt buộc lý do) | Dòng điều chỉnh | Chưa chọn lý do → nút ghi dòng điều chỉnh mờ, không hiện chữ |')
d6.rep('| Báo cáo ngày (người không có việc 16: chỉ số lượng đã bán và doanh thu) |',
       '| Báo cáo ngày (người không có việc 16: chỉ số lượng đã bán và doanh thu; ẩn số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm; hiện "Bạn chỉ xem số lượng đã bán và doanh thu. Khoản chi, lệch quỹ, chuyển khoản cần kiểm cần quyền xem báo cáo mọi ca (việc 16).") |')
d6.save()

# =====================================================================
# DOC-19
# =====================================================================
d19 = Doc('tai-lieu/DOC-19-prototype.md')
d19.rep('| 0.12 | 2026-12-08 | Draft | BA-06 | mvp |', '| 0.13 | 2026-12-08 | Draft | BA-06 | mvp |')
d19.rep('DOC-05 phiên bản 0.11, DOC-06 phiên bản 0.8.', 'DOC-05 phiên bản 0.11, DOC-06 phiên bản 0.9; chữ thông báo khớp DOC-07 phiên bản 0.1 (đã duyệt).')
d19.rep('- Công tắc vai (bản 0.11):',
        '- Bản 0.13 (' + NGUON + ': "quyết sửa doc 6 và 19", khớp DOC-07 đã duyệt, mục 7 câu 1, 2, 4, 5, 6, 52, 61, 68, 71, 77, 88, 91): '
        'DON-SCR-001 nút Báo hết mọi người đăng nhập đều thấy (CR-013, MENU-AC-058), nút Mở bán lại trong hộp chỉ người có quyền; '
        'thêm chữ thông báo MENU-SCR-002 (thiếu bước làm, nguyên liệu ngoài danh mục, tên nguyên liệu trùng, tuỳ chọn sai số), TT-SCR-001 (không đồng ý, tự duyệt), '
        'CA-SCR-006 (mật khẩu mới sai), KHO-SCR-001, 002, 003 ("Số không hợp lệ."); CA-SCR-001 trống mật khẩu hoặc người chịu trách nhiệm thì nút Mở ca mờ; '
        'việc riêng quản trị ngoài cấp quyền báo "Chỉ Quản trị làm được việc này." (CA-SCR-002, DON-SCR-005, TT-SCR-004). Số màn vẫn 24.\n'
        '- Công tắc vai (bản 0.11):')
d19.rep('Công tắc chỉ để xem thử hai chế độ; bản thật theo quyền thật ở CA-SCR-003.',
        'Công tắc chỉ để xem thử hai chế độ; bản thật theo quyền thật ở CA-SCR-003. Bản 0.13: hai vai nhân viên chưa có việc 4 nên hộp Báo hết không hiện nút Mở bán lại; màn chỉ quản trị dùng hiện dòng từ chối khi xem ở vai nhân viên.')

# CA-SCR-001
d19.in_sec('### CA-SCR-001 — Mở ca\n', '| 6–50 ký tự (gồm mốc) | CA-BR-008 |',
           '| 6–50 ký tự (gồm mốc); trống thì nút Mở ca mờ, không hiện chữ, không tính là một lần sai | CA-BR-008, CA-FR-001 |')
d19.in_sec('### CA-SCR-001 — Mở ca\n', '| Người chịu trách nhiệm ca | Chọn nhiều | Có | Ít nhất 1 người | CA-BR-002 |',
           '| Người chịu trách nhiệm ca | Chọn nhiều | Có | Ít nhất 1 người; bỏ hết thì nút Mở ca mờ, không hiện chữ | CA-BR-002, CA-FR-006 |')
# DON-SCR-001
d19.rep('| Báo hết | Người có quyền | Mở hộp | MENU-SCR-003 |',
        '| Báo hết | ACT-001, ACT-002 (mọi người đăng nhập, không cần quyền; CR-013) | Mở hộp Báo hết; trong hộp, nút Mở bán lại chỉ hiện cho quản trị hoặc người có quyền | MENU-SCR-003 |')
# DON-SCR-005
d19.in_sec('### DON-SCR-005 — Mẫu phiếu in\n', '| Lưu xong | Đã lưu mẫu. Áp cho phiếu in từ bây giờ. | thành công | DON-BR-009 |',
           '| Lưu xong | Đã lưu mẫu. Áp cho phiếu in từ bây giờ. | thành công | DON-BR-009 |\n| Không phải quản trị | Chỉ Quản trị làm được việc này. | lỗi | CA-BR-007, CA-FR-034 |')
# CA-SCR-002
d19.in_sec('### CA-SCR-002 — Tài khoản\n', '| Khoá quản trị cuối | Phải còn ít nhất một Quản trị. | lỗi | CA-UC-003 EF-3 |',
           '| Khoá quản trị cuối | Phải còn ít nhất một Quản trị. | lỗi | CA-UC-003 EF-3 |\n| Không phải quản trị | Chỉ Quản trị làm được việc này. | lỗi | CA-BR-007, CA-FR-034 |')
# CA-SCR-003
d19.rep('| Không phải quản trị | Chỉ Quản trị được cấp quyền. | lỗi | CA-BR-007 |',
        '| Không phải quản trị (cấp, thu hồi quyền) | Chỉ Quản trị được cấp quyền. | lỗi | CA-BR-007, CA-FR-034 |')
# CA-SCR-006
d19.rep('| Mật khẩu mới, nhập lại | Ẩn ký tự, có nút con mắt | Có | 6–50 ký tự (gồm mốc), hai lần khớp | CA-BR-008, CA-BR-009 |',
        '| Mật khẩu mới, nhập lại | Ẩn ký tự, có nút con mắt | Có | 6–50 ký tự (gồm mốc), hai lần khớp; được trùng mật khẩu cũ | CA-BR-008, CA-BR-009 |')
d19.rep('| Mật khẩu cũ sai | Mật khẩu cũ không đúng. | lỗi | CA-BR-009 |',
        '| Mật khẩu cũ sai | Mật khẩu cũ không đúng. | lỗi | CA-BR-009 |\n| Mật khẩu mới sai độ dài hoặc nhập lại không khớp | Mật khẩu 6–50 ký tự và hai lần phải khớp. | lỗi | CA-BR-008, CA-FR-009 |')
# KHO-SCR-001
d19.rep('| Quy đổi | Chỉ xem | — | Lượng quy đổi về đơn vị gốc, hiện cho mọi người nhập | KHO-BR-004, KHO-FR-006 |',
        '| Quy đổi | Chỉ xem | — | Lượng quy đổi về đơn vị gốc, hiện cho mọi người nhập | KHO-BR-004, KHO-FR-006 |\n'
        '| Hệ số quy đổi (khi đơn vị mua chưa có quy đổi) | Số: 1 đơn vị mua = (số) đơn vị gốc | Khi khai | Lớn hơn 0; quản trị hoặc người có việc 6 | KHO-BR-004, KHO-FR-005 |')
d19.rep('| Ô chọn lý do (sửa tổng tiền) | Ô chọn theo danh sách cấu hình loại "Điều chỉnh kho", thêm ô Khác; chọn Khác thì hiện ô nhập | Có | Khác: phải nhập; chưa đủ thì nút ghi mờ | CA-BR-005 |',
        '| Ô chọn lý do (sửa tổng tiền) | Ô chọn theo danh sách cấu hình loại "Điều chỉnh kho", thêm ô Khác; chọn Khác thì hiện ô nhập | Có | Chưa chọn lý do hoặc Khác chưa nhập thì nút ghi mờ, không hiện chữ | CA-BR-005, KHO-FR-010 |')
d19.rep('| Chưa có quy đổi | Chưa khai quy đổi cho đơn vị này. | cảnh báo | KHO-BR-004 |',
        '| Chưa có quy đổi | Chưa khai quy đổi cho đơn vị này. | cảnh báo | KHO-BR-004 |\n| Hệ số sai (0, âm) | Số không hợp lệ. | lỗi | KHO-FR-005 |')
# KHO-SCR-002
d19.rep('| Thiếu lý do | Chọn lý do. | lỗi | CA-BR-005 |\n| Ghi xong | Đã ghi. | thành công | KHO-BR-008 |',
        '| Thiếu lý do | Chọn lý do. | lỗi | CA-BR-005 |\n| Số lượng sai (0, âm) | Số không hợp lệ. | lỗi | KHO-FR-014 |\n| Ghi xong | Đã ghi. | thành công | KHO-BR-008 |')
# KHO-SCR-003
d19.rep('| Thiếu lý do (chênh trong mức) | Chọn lý do. | lỗi | KHO-BR-019, CA-BR-005 |',
        '| Thiếu lý do (chênh trong mức) | Chọn lý do. | lỗi | KHO-BR-019, CA-BR-005 |\n| Số đếm sai (âm, quá 1 chữ số thập phân) | Số không hợp lệ. | lỗi | KHO-FR-020 |')
# MENU-SCR-002
d19.rep('| Dấu topping | Ô tích khi khai nguyên liệu | Không | Chỉ nguyên liệu có dấu mới được thay khi thiếu | DON-BR-008, KHO-BR-003 |',
        '| Tên nguyên liệu, đơn vị gốc (khai nguyên liệu) | Chữ; ô chọn một g / ml / cái | Có | Tên không trùng; chưa chọn đơn vị gốc thì ô Đơn vị gốc tô đỏ, không lưu; đã có dòng kho thì ô Đơn vị gốc khoá | KHO-BR-003, MENU-FR-012 |\n'
        '| Dấu topping | Ô tích khi khai nguyên liệu | Không | Chỉ nguyên liệu có dấu mới được thay khi thiếu | DON-BR-008, KHO-BR-003 |')
d19.rep('| Dòng sai | Lượng phải lớn hơn 0 và đủ cho từng hình thức bán. | lỗi | MENU-UC-002 EF-1 |',
        '| Dòng sai | Lượng phải lớn hơn 0 và đủ cho từng hình thức bán. | lỗi | MENU-UC-002 EF-1 |\n'
        '| Thiếu bước làm | Thiếu bước làm. | lỗi | MENU-FR-009 |\n'
        '| Nguyên liệu không có trong danh mục | Nguyên liệu chưa có trong danh mục. | lỗi | MENU-FR-009 |\n'
        '| Tên nguyên liệu trùng hoặc trống | Tên đã có hoặc giá không hợp lệ. | lỗi | MENU-FR-012 |\n'
        '| Tuỳ chọn sai số (lượng hai chữ số thập phân, giá cộng thêm âm hoặc lẻ) | Số không hợp lệ. | lỗi | MENU-FR-014 |')
# MENU-SCR-003
d19.rep('| Không có quyền mở bán lại | Bạn không có quyền mở bán lại. Nhờ quản trị. | lỗi | MENU-UC-005 EF-1 |',
        '| Người không có quyền thử mở bán lại (vd. quyền vừa bị thu hồi khi hộp đang mở) | Bạn không có quyền mở bán lại. Nhờ quản trị. | lỗi | MENU-UC-005 EF-1, MENU-FR-018 |')
# TT-SCR-001
d19.rep('| Mục đích | Chọn danh sách | Có | Theo cài đặt | CA-BR-005 |',
        '| Mục đích | Chọn danh sách | Có | Theo cài đặt | CA-BR-005 |\n'
        '| Người duyệt (khi vượt ngưỡng): tài khoản, mật khẩu, đồng ý / không đồng ý | Chữ, ẩn ký tự, ô chọn một | Khi vượt ngưỡng | Nhân viên không tự duyệt khoản của mình; quản trị tự duyệt được | TT-BR-005, CA-BR-003, TT-FR-004 |')
d19.rep('| Vượt ngưỡng | Cần người có quyền nhập tài khoản và mật khẩu để duyệt. | cảnh báo | TT-BR-005 |',
        '| Vượt ngưỡng | Cần người có quyền nhập tài khoản và mật khẩu để duyệt. | cảnh báo | TT-BR-005 |\n'
        '| Người duyệt chọn không đồng ý | Khoản chi chưa được duyệt, không lưu. | lỗi | TT-FR-004 |\n'
        '| Nhân viên tự duyệt khoản của mình | Không tự duyệt khoản chi của mình. | lỗi | TT-FR-004, CA-BR-003 |')
# TT-SCR-003
d19.rep('nhân viên không có việc 16 không thấy (đề xuất, DOC-04 câu 47); không có giá vốn, lãi | TT-BR-006, CA-BR-003, CA-BR-010 |',
        'nhân viên không có việc 16 không thấy (DOC-04 câu 47; DOC-07 TT-AC-081); không có giá vốn, lãi | TT-BR-006, CA-BR-003, CA-BR-010, TT-FR-025 |')
# TT-SCR-004
d19.in_sec('### TT-SCR-004 — Tài khoản nhận chuyển khoản\n', '| Lưu xong | Đã lưu tài khoản nhận. | thành công | TT-BR-002 |',
           '| Lưu xong | Đã lưu tài khoản nhận. | thành công | TT-BR-002 |\n| Không phải quản trị | Chỉ Quản trị làm được việc này. | lỗi | CA-BR-007, CA-FR-034 |', end='\n## ')
# Mục 8
d19.rep('- Bản 0.12 (2026-12-08, BA-06): theo trả lời',
        '- Bản 0.13 (2026-12-08, BA-06): ' + NGUON + ' ("quyết sửa doc 6 và 19") để khớp DOC-07 0.1 đã duyệt toàn bộ (mục 7 câu 1, 2, 4, 5, 6, 52, 61, 68, 71, 77, 88, 91; danh sách lệch ở `bang-chung/BA-07/08-ok-doc07.md`). '
        'Sửa DON-SCR-001 (Báo hết mọi người thấy), CA-SCR-001, CA-SCR-002, CA-SCR-003, CA-SCR-006, DON-SCR-005, KHO-SCR-001, 002, 003, MENU-SCR-002, 003, TT-SCR-001, 003, 004 ở mục 5 và prototype. '
        'Ý chính #1–#4 giữ `ok`: chữ đổi chỉ để khớp tài liệu đã duyệt (nguồn: ' + NGUON + '); không mở CR. Sửa tay mục 5 và prototype, không chạy sinh-doc19.py '
        '(bằng chứng: `bang-chung/BA-06/18-ap.py`, bản trước `bang-chung/BA-06/18-truoc/`).\n'
        '- Bản 0.12 (2026-12-08, BA-06): theo trả lời')
d19.save()

# =====================================================================
# Prototype
# =====================================================================
P = Doc('tai-lieu/prototype/index.html')
p = P

# CSS: nút theo vai
p.rep('body[data-vai=nv] .tien{display:none!important}',
      'body[data-vai=nv] .tien{display:none!important}\nbody:not([data-vai=qt]) .cq{display:none!important}body[data-vai=qt] .nqt{display:none!important}.nqt.bad{font-weight:600}.saio{outline:2px solid #b00020}')

# Gợi ý vai
p.rep("VAIH={nv:'Không thấy tiền vốn (đơn giá nhập, giá trị, chênh quy ra tiền). Báo cáo ngày chỉ có số lượng đã bán và doanh thu.',v14:'Thấy tiền vốn. Báo cáo ngày vẫn chỉ có số lượng đã bán và doanh thu (chưa có việc 16).',qt:'Thấy tất cả, kể cả báo cáo ngày đầy đủ.'}",
      "VAIH={nv:'Không thấy tiền vốn (đơn giá nhập, giá trị, chênh quy ra tiền). Báo cáo ngày chỉ có số lượng đã bán và doanh thu. Báo hết được; không có nút Mở bán lại (chưa có việc 4).',v14:'Thấy tiền vốn. Báo cáo ngày vẫn chỉ có số lượng đã bán và doanh thu (chưa có việc 16). Báo hết được; không có nút Mở bán lại (chưa có việc 4).',qt:'Thấy tất cả, kể cả báo cáo ngày đầy đủ và nút Mở bán lại.'}")

# MENU-SCR-003: Mở bán lại chỉ người có quyền
p.rep('<button class="" onclick="say(this,&#x27;Đã mở bán lại.&#x27;,&#x27;ok&#x27;)">Mở bán lại</button><button class="" onclick="say(this,&#x27;Bạn không có quyền mở bán lại. Nhờ quản trị.&#x27;,&#x27;err&#x27;)">Mở bán lại (chưa có quyền)</button>',
      '<button class="cq" onclick="say(this,&#x27;Đã mở bán lại.&#x27;,&#x27;ok&#x27;)">Mở bán lại</button><small class="nqt">Mở bán lại cần quyền (nhờ quản trị)</small>')

# CA-SCR-001: trống mật khẩu / người chịu trách nhiệm thì nút Mở ca mờ
p.rep('<legend>Người chịu trách nhiệm ca</legend><label class="box"><input type="checkbox" checked><span>Nhân viên A</span></label> <label class="box"><input type="checkbox"><span>Nhân viên B</span></label>',
      '<legend>Người chịu trách nhiệm ca</legend><label class="box"><input type="checkbox" checked onchange="guard()"><span>Nhân viên A</span></label> <label class="box"><input type="checkbox" onchange="guard()"><span>Nhân viên B</span></label>')
p.rep("const b=s.querySelector(':scope>button.p');if(b)b.disabled=w.some(e=>!valid(e))});",
      "const b=s.querySelector(':scope>button.p');if(b)b.disabled=w.some(e=>!valid(e))||(s.id==='CA-SCR-001'&&!caOk())});")
p.rep('function guard(){', "function caOk(){return !!$('#pw').value&&!!document.querySelector('#CA-SCR-001 fieldset input:checked')}\nfunction guard(){")

# CA-SCR-006: mật khẩu mới sai
p.rep("<button class=\"p\" onclick=\"say(this,'Đã đổi mật khẩu.','ok')\">Đổi mật khẩu</button>",
      '<button class="p" onclick="doiMK(this)">Đổi mật khẩu</button>')
p.rep('function caOk(){',
      "function doiMK(b){const n=$('#cp').value;if(n.length<6||n.length>50||n!==$('#cp2').value){say(b,'Mật khẩu 6–50 ký tự và hai lần phải khớp.','err');return}say(b,'Đã đổi mật khẩu.','ok')}\nfunction caOk(){")

# TT-SCR-001: không đồng ý, tự duyệt
p.rep('<label>Mật khẩu<input id="ap" type="password" maxlength="50" oninput="guard()"></label></div>',
      '<label>Mật khẩu<input id="ap" type="password" maxlength="50" oninput="guard()"></label><span class="boxes"><label class="box"><input type="radio" name="dy" value="1" checked><span>Đồng ý</span></label><label class="box"><input type="radio" name="dy" value="0"><span>Không đồng ý</span></label></span><small>Bản phác: người đang ghi khoản chi là NHANVIENA.</small></div>')
p.rep('<button class="p" onclick="say(this,&#x27;Đã ghi khoản chi.&#x27;,&#x27;ok&#x27;)">Lưu khoản chi</button>',
      '<button class="p" onclick="luuChi(this)">Lưu khoản chi</button>')
p.rep('function caOk(){',
      "function luuChi(b){if(!$('#duyet').hidden){if($('[name=dy]:checked').value==='0'){say(b,'Khoản chi chưa được duyệt, không lưu.','err');return}if(document.body.dataset.vai!=='qt'&&$('#au').value==='NHANVIENA'){say(b,'Không tự duyệt khoản chi của mình.','err');return}}say(b,'Đã ghi khoản chi.','ok')}\nfunction caOk(){")

# MENU-SCR-002: khai nguyên liệu + kiểm công thức
p.rep('<legend>Khai nguyên liệu</legend><div class="bar"><input placeholder="Tên nguyên liệu">',
      '<legend>Khai nguyên liệu</legend><div class="bar"><input id="nlten" placeholder="Tên nguyên liệu"><span class="boxes" id="nldv"><label class="box"><input type="radio" name="nldv" value="g"><span>g</span></label><label class="box"><input type="radio" name="nldv" value="ml"><span>ml</span></label><label class="box"><input type="radio" name="nldv" value="cái"><span>cái</span></label></span>')
p.rep('<span>Là topping (được thay khi thiếu)</span></label></div></fieldset>',
      '<span>Là topping (được thay khi thiếu)</span></label><button onclick="khaiNL(this)">Lưu nguyên liệu</button></div></fieldset>')
p.rep('<label>Các bước<textarea rows="4">', '<label>Các bước<textarea id="ctbuoc" rows="4">')
p.in_sec('<section id="MENU-SCR-002"', '<button class="p" onclick="go(&#x27;MENU-SCR-001&#x27;)">Lưu phiên bản mới</button>',
         '<button class="p" onclick="luuCT(this)">Lưu phiên bản mới</button>', end='</section>')
p.rep('function caOk(){',
      "const NLDM=['Cà phê bột','Sữa đặc','Đá','Sữa tươi','Đường','Trà đào'];\n"
      "function khaiNL(b){const t=$('#nlten'),ten=t.value.trim(),dv=$('[name=nldv]:checked');t.classList.remove('saio');$('#nldv').classList.remove('saio');"
      "if(!ten||NLDM.some(x=>x.toLowerCase()===ten.toLowerCase())){t.classList.add('saio');say(b,'Tên đã có hoặc giá không hợp lệ.','err');return}"
      "if(!dv){$('#nldv').classList.add('saio');say(b,'','err');return}NLDM.push(ten);say(b,'Đã thêm nguyên liệu '+ten+' ('+dv.value+').','ok')}\n"
      "function luuCT(b){const s=b.closest('section'),ins=[...s.querySelectorAll('.scroll td input')];let sai=false;ins.forEach(i=>{const v=num(i.value),x=!(v>0);i.classList.toggle('saio',x);sai=sai||x});"
      "if(sai){say(b,'Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.','err');return}const bu=$('#ctbuoc');bu.classList.toggle('saio',!bu.value.trim());"
      "if(!bu.value.trim()){say(b,'Thiếu bước làm.','err');return}go('MENU-SCR-001')}\n"
      "function caOk(){")

# KHO-SCR-001: khai hệ số
p.rep('<p id="nhqd"></p>',
      '<p id="nhqd"></p><div id="hsbox" class="cfg" hidden><b>Khai hệ số quy đổi</b> <small>(quản trị hoặc người có việc 6)</small><div class="bar">1 <span id="hsdv"></span> =<input id="hsv" class="slin" inputmode="decimal"><span id="hsg"></span><button onclick="luuHs(this)">Lưu hệ số</button></div></div>')
p.rep("$('#nhqd').textContent=d.hs?'Quy đổi: '",
      "$('#hsbox').hidden=!!d.hs;$('#hsdv').textContent=d.dv;$('#hsg').textContent=d.g;$('#nhqd').textContent=d.hs?'Quy đổi: '")
p.rep('function caOk(){',
      "function luuHs(b){const v=num($('#hsv').value);if(!(v>0)){say(b,'Số không hợp lệ.','err');return}NH[nhSel].hs=v;$('#hsv').value='';nhPrev();say(b,'Đã lưu.','ok')}\nfunction caOk(){")

# KHO-SCR-002: số lượng hao hụt
p.rep('<label>Số lượng<input type="text" value="100"></label>', '<label>Số lượng<input id="hhsl" type="text" value="100"></label>')
p.in_sec('<section id="KHO-SCR-002"', '<button class="p" onclick="say(this,&#x27;Đã ghi.&#x27;,&#x27;ok&#x27;)">Ghi</button>',
         '<button class="p" onclick="say(this,num($(\'#hhsl\').value)>0?\'Đã ghi.\':\'Số không hợp lệ.\',num($(\'#hhsl\').value)>0?\'ok\':\'err\')">Ghi</button>', end='</section>')

# KHO-SCR-003: số đếm theo lịch
p.rep('<td><input value="750"></td>', '<td><input value="750" oninput="demKt(this)"></td>')
p.rep('<td><input value="700"></td>', '<td><input value="700" oninput="demKt(this)"></td>')
p.rep('function caOk(){',
      "function demKt(el){const x=!(num(el.value)>=0);el.classList.toggle('saio',x);say(el,x?'Số không hợp lệ.':'',x?'err':'')}\nfunction caOk(){")

# Việc riêng quản trị: dòng từ chối khi xem ở vai nhân viên
for sid, msg in [('CA-SCR-002', 'Chỉ Quản trị làm được việc này.'), ('DON-SCR-005', 'Chỉ Quản trị làm được việc này.'),
                 ('TT-SCR-004', 'Chỉ Quản trị làm được việc này.'), ('CA-SCR-003', 'Chỉ Quản trị được cấp quyền.')]:
    p.in_sec(f'<section id="{sid}"', '<p class="who">Ai dùng: ACT-001</p>',
             f'<p class="who">Ai dùng: ACT-001</p><p class="nqt bad">{msg} <small>(vai đang xem không phải Quản trị)</small></p>', end='</section>')
p.save()
# Bổ sung sau khi thử: nút Đổi mật khẩu chỉ mờ khi còn ô trống, để bấm thấy chữ "Mật khẩu 6–50 ký tự và hai lần phải khớp." (DOC-07 câu 71)
# a = """document.querySelector('#CA-SCR-006>button.p').disabled=!(v('op').length>=6&&v('cp').length>=6&&v('cp')===v('cp2'))"""
# b = """document.querySelector('#CA-SCR-006>button.p').disabled=!(v('op').length&&v('cp').length&&v('cp2').length)"""
print('xong')
