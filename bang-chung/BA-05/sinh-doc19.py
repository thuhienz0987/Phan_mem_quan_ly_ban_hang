# Sinh DOC-19 và prototype HTML từ một bảng khai báo. Chạy ở gốc dự án.
import re, glob, html, os, sys
sys.stdout.reconfigure(encoding='utf-8')
read = lambda p: open(glob.glob(p)[0], encoding='utf-8').read()
uc_text = read('tai-lieu/DOC-05*')
os.makedirs('tai-lieu/prototype', exist_ok=True)

# f: (nhãn, kiểu, bắt buộc, giới hạn, BR)  a: (nút, ai, kết quả, đi tới)  m: (khi nào, chữ, loại, nguồn)
S = []
def scr(i, ten, md_, ai, tr, f, a, m, body):
    S.append(dict(i=i, ten=ten, md=md_, ai=ai, tr=tr, f=f, a=a, m=m, body=body))

AD = 'ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006)'
NV = 'ACT-001, ACT-002'

def row(*x): return '<div class="row">' + ''.join(x) + '</div>'
def inp(l, v='', t='text'): return f'<label>{l}<input type="{t}" value="{v}"></label>'
def sel(l, *o): return f'<fieldset><legend>{l}</legend><span class="boxes">' + ''.join(f'<label class="box"><input type="radio" name="{l}" value="{x}"{" checked" if k == 0 else ""}><span>{x}</span></label>' for k, x in enumerate(o)) + '</span></fieldset>'
def chk(l, on=False): return f'<label class="chk"><input type="checkbox"{" checked" if on else ""}>{l}</label>'
def tbl(h, *r): return '<div class="scroll"><table><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in x) + '</tr>' for x in r) + '</table></div>'
def btn(l, go=None, msg=None, kind='ok', p=True):
    on = f"go('{go}')" if go else f"say(this,'{msg}','{kind}')"
    return f'<button class="{"p" if p else ""}" onclick="{html.escape(on)}">{l}</button>'
def sub(l, msg, kind='warn'): return btn(l, msg=msg, kind=kind, p=False)

scr('CA-SCR-001', 'Mở ca', 'Đăng nhập bằng PIN và mở ca', NV, 'CA-UC-001',
 [('Mã PIN', 'Số, ẩn ký tự', 'Có', 'Độ dài TBD (câu 5)', 'CA-BR-001'),
  ('Người chịu trách nhiệm ca', 'Chọn nhiều', 'Có', 'Ít nhất 1 người', 'CA-BR-002'),
  ('Tiền mặt đầu ca', 'Số tiền (đ)', 'Có', 'Số nguyên không âm', 'TT-BR-004'),
  ('Lý do lệch tiền đầu ca', 'Chọn danh sách', 'Khi khác ca trước', 'Theo cài đặt bắt buộc', 'CA-BR-005')],
 [('Mở ca', NV, 'Ghi ca Đang mở', 'DON-SCR-001')],
 [('PIN sai', 'Mã PIN không đúng.', 'lỗi', 'CA-UC-001 EF-1'),
  ('Tài khoản đã khoá', 'Tài khoản đã khoá, không đăng nhập được.', 'lỗi', 'CA-UC-001 EF-2'),
  ('Còn ca chưa chốt', 'Còn ca trước chưa chốt. Hãy chốt ca đó trước.', 'lỗi', 'CA-UC-001 EF-3'),
  ('Tiền đầu ca khác ca trước', 'Tiền đầu ca khác tiền đếm của ca trước. Chọn lý do.', 'cảnh báo', 'CA-BR-005')],
 inp('Mã PIN', '', 'password') + '<fieldset><legend>Người chịu trách nhiệm ca</legend>' + chk('Nhân viên A', True) + chk('Nhân viên B') + '</fieldset>' + inp('Tiền mặt đầu ca (đ)', '500000') + btn('Mở ca', 'DON-SCR-001') + sub('Xem báo lỗi mẫu', 'Mã PIN không đúng.', 'err'))

MENU_ITEMS = [('Cà phê đen', 20000), ('Cà phê sữa', 25000), ('Bạc xỉu', 28000), ('Trà đào', 30000), ('Nước ép ổi', 30000), ('Sữa chua đá', 25000)]
vnd = lambda v: f'{v:,}'.replace(',', '.') + 'đ'
scr('DON-SCR-001', 'Bán hàng', 'Ghi đơn tại quán hoặc mang đi', NV, 'DON-UC-001',
 [('Hình thức', 'Tại quán / Mang đi', 'Có', 'Chỉ bán hình thức có giá', 'MENU-BR-001'),
  ('Số bàn', 'Chọn 1–12', 'Khi tại quán', '', 'DON-BR-003'),
  ('Món, số lượng', 'Bấm chọn', 'Có', 'Món phải có công thức, chưa báo hết', 'MENU-BR-002, MENU-BR-007'),
  ('Tuỳ chọn gia giảm', 'Chọn theo món', 'Không', 'Không chọn thì dùng mặc định', 'MENU-BR-006'),
  ('Tặng', 'Đánh dấu dòng + loại tặng', 'Không', 'Giá 0đ, bắt buộc loại tặng', 'DON-BR-006'),
  ('Thiếu nguyên liệu', 'Ghi trên dòng món', 'Không', 'Khách đồng ý mới bán', 'DON-BR-008')],
 [('Thu tiền', NV, 'Mở thu tiền', 'DON-SCR-002'), ('Huỷ đơn', NV, 'Chọn lý do, ghi Đã huỷ', 'DON-SCR-001')],
 [('Chưa có ca mở', 'Chưa mở ca. Hãy mở ca trước khi bán.', 'lỗi', 'CA-BR-004'),
  ('Món chưa có công thức', 'Món chưa có công thức, chưa bán được.', 'lỗi', 'MENU-BR-002'),
  ('Món đã báo hết', 'Món đang báo hết.', 'lỗi', 'MENU-BR-007'),
  ('Nguyên liệu đã báo hết', 'Thiếu nguyên liệu. Hỏi khách trước khi bán.', 'cảnh báo', 'DON-BR-008'),
  ('Mất internet', 'Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ.', 'cảnh báo', 'DON-UC-001 AF-2')],
 '<div class="split"><div>' + row(sel('Hình thức', 'Uống tại quán', 'Mang đi'), sel('Bàn', *range(1, 13))) + '<div class="grid">'
 + ''.join(f'<button class="item" onclick="add(\'{n}\',{g})">{n}<small>{vnd(g)}</small></button>' for n, g in MENU_ITEMS)
 + '<button class="item off" onclick="say(this,\'Món đang báo hết.\',\'err\')">Trà vải<small>Hết</small></button></div></div>'
 + '<div class="bill"><b>Đơn đang ghi</b><ul id="lines"></ul><div class="total">Phải trả <span class="sum">0đ</span></div>' + row(sel('Đường', 'Mặc định', 'Ít', 'Không'), sel('Đá', 'Mặc định', 'Ít', 'Không'))
 + chk('Tặng dòng đang chọn') + btn('Thu tiền', 'DON-SCR-002') + sub('Huỷ đơn', 'Chọn lý do huỷ (bắt buộc).') + '</div></div>')

scr('DON-SCR-002', 'Thu tiền (hộp nổi)', 'Thu tiền mặt, chuyển khoản, kết hợp hoặc trả sau', NV, 'DON-UC-001',
 [('Cách trả', 'Tiền mặt / Chuyển khoản / Kết hợp / Trả sau', 'Có', '', 'TT-BR-003'),
  ('Tiền khách đưa', 'Số tiền (đ)', 'Khi có tiền mặt', 'Không nhỏ hơn phần tiền mặt phải trả', 'TT-BR-001'),
  ('Tài khoản nhận', 'Chọn', 'Khi chuyển khoản', 'Người thu xác nhận', 'TT-BR-002'),
  ('Lý do trả sau', 'Chọn danh sách', 'Khi trả sau', 'Theo cài đặt', 'DON-BR-002, CA-BR-005')],
 [('Xác nhận đã thu', NV, 'Cấp mã đơn, vào hàng chờ pha', 'DON-SCR-003'), ('Quay lại', NV, 'Về đơn đang ghi', 'DON-SCR-001')],
 [('Đưa thiếu tiền', 'Còn thiếu (số tiền).', 'lỗi', 'TT-BR-001'),
  ('Chuyển khoản chưa về', 'Chưa thấy tiền về thì chưa xác nhận.', 'cảnh báo', 'TT-BR-002'),
  ('Thu xong', 'Đã thu. Mã đơn (mã). Thối (số tiền).', 'thành công', 'DON-BR-003, TT-BR-001')],
 '<div class="total">Phải trả <span class="sum">0đ</span></div>' + sel('Cách trả', 'Tiền mặt', 'Chuyển khoản (hiện mã VietQR)', 'Kết hợp', 'Trả sau')
 + '<label>Tiền khách đưa (đ)<input id="cash" inputmode="numeric" oninput="change()"></label><p id="chg">Tiền thối: —</p>' + btn('Xác nhận đã thu', 'DON-SCR-003') + btn('Quay lại', 'DON-SCR-001', p=False))

scr('DON-SCR-003', 'Hàng chờ pha', 'Xem công thức, đánh dấu món xong, ghi làm lại, lỗi tạm thời', NV, 'DON-UC-002',
 [('Món chờ pha', 'Danh sách theo giờ', '—', 'Chỉ đơn được phép pha', 'DON-BR-001, DON-BR-002'),
  ('Lý do làm lại', 'Chọn danh sách', 'Khi làm lại', 'Gắn đơn gốc, không ra bill', 'DON-BR-007'),
  ('Lỗi tạm thời', 'Chọn trường hợp + ghi chú', 'Khi ghi lỗi', 'Phải đóng trước khi chốt ca', 'DON-BR-005')],
 [('Xong', NV, 'Ghi giờ, người pha', 'DON-SCR-003'), ('Làm lại', NV, 'Ghi bản ghi làm lại', 'DON-SCR-003'), ('Huỷ món', NV, 'Chọn lý do, hoàn tiền', 'DON-SCR-003'), ('Ghi lỗi tạm thời', NV, 'Ghi lỗi', 'DON-SCR-003')],
 [('Đơn chưa thu', 'Đơn chưa thu tiền, chưa pha được.', 'lỗi', 'DON-BR-002'), ('Đánh dấu xong', 'Đã xong.', 'thành công', 'DON-UC-002')],
 tbl(['Chờ', 'Đơn', 'Món', 'Công thức', ''],
     ['3 phút', 'Bàn 4 · 041226-007', '2 × Cà phê sữa', 'Cà phê 20 g, sữa đặc 30 ml, đá 120 g', btn('Xong', msg='Đã xong.') + sub('Làm lại', 'Chọn lý do làm lại.')],
     ['1 phút', 'Mang đi · 041226-008', '1 × Trà đào (ít đường)', 'Trà 150 ml, syrup 20 ml, đào 2 miếng', btn('Xong', msg='Đã xong.') + sub('Huỷ món', 'Chọn lý do huỷ (bắt buộc).')])
 + sub('Ghi lỗi tạm thời', 'Chọn trường hợp lỗi.'))

scr('TT-SCR-001', 'Ghi khoản chi', 'Ghi tiền chi từ quỹ ca', NV, 'TT-UC-001',
 [('Số tiền', 'Số tiền (đ)', 'Có', 'Lớn hơn 0, không quá tiền mặt phải có; ngưỡng tự chi TBD (câu 5)', 'TT-BR-004'),
  ('Người nhận', 'Chữ', 'Có', '', 'CA-BR-001'), ('Mục đích', 'Chọn danh sách', 'Có', 'Theo cài đặt', 'CA-BR-005')],
 [('Lưu khoản chi', NV, 'Ghi vào ca đang mở', 'TT-SCR-001')],
 [('Số tiền sai', 'Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ.', 'lỗi', 'TT-UC-001 EF-1'), ('Vượt ngưỡng', 'Cần người có quyền nhập PIN để duyệt.', 'cảnh báo', 'TT-UC-001 AF-1'), ('Lưu xong', 'Đã ghi khoản chi.', 'thành công', 'CA-BR-004')],
 inp('Số tiền (đ)', '50000') + inp('Người nhận', 'Người bán đá') + sel('Mục đích', 'Mua đá', 'Mua đồ lặt vặt', 'Khác (ghi chú bắt buộc)') + inp('Ghi chú') + btn('Lưu khoản chi', msg='Đã ghi khoản chi.'))

scr('TT-SCR-002', 'Chốt ca', 'Đếm tiền, đối soát quỹ, đóng ca', NV, 'TT-UC-002',
 [('Tiền mặt phải có', 'Chỉ xem', '—', 'Đầu ca + thu − chi', 'TT-BR-004'), ('Tiền đếm thực', 'Số tiền (đ)', 'Có', 'Số không âm', 'TT-BR-004'), ('Lý do lệch', 'Chọn danh sách', 'Khi lệch khác 0', 'Không tắt được', 'TT-BR-004, CA-BR-005')],
 [('Chốt ca', 'Người chịu trách nhiệm ca hoặc người có quyền', 'Đóng ca, lập báo cáo ca', 'CA-SCR-001')],
 [('Còn đơn chưa thu', 'Còn đơn chưa thu, chưa chốt được.', 'lỗi', 'TT-UC-002 AF-2'), ('Còn lỗi tạm thời', 'Còn lỗi tạm thời chưa đóng.', 'lỗi', 'DON-BR-005'), ('Lệch quỹ', 'Lệch (số tiền). Chọn lý do.', 'cảnh báo', 'TT-BR-004')],
 tbl(['Mục', 'Số tiền'], ['Đầu ca', '500.000đ'], ['Thu tiền mặt', '640.000đ'], ['Chi', '50.000đ'], ['<b>Phải có</b>', '<b>1.090.000đ</b>']) + inp('Tiền đếm thực (đ)', '1080000') + sel('Lý do lệch', '(chọn)', 'Thối nhầm', 'Khác') + btn('Chốt ca', 'CA-SCR-001') + sub('Xem báo lỗi mẫu', 'Còn lỗi tạm thời chưa đóng.', 'err'))

scr('MENU-SCR-001', 'Món và giá', 'Thêm, sửa, tạm ngừng món', AD, 'MENU-UC-001',
 [('Tên món', 'Chữ', 'Có', 'Không trùng món đang bán', 'MENU-BR-001'), ('Nhóm món', 'Chọn', 'Có', '', 'MENU-BR-001'), ('Giá tại quán, giá mang đi', 'Số tiền (đ)', 'Ít nhất 1', 'Không âm; để trống thì không bán hình thức đó', 'MENU-BR-001')],
 [('Lưu món', AD, 'Giá mới áp cho đơn sau', 'MENU-SCR-001'), ('Công thức', AD, 'Mở công thức món', 'MENU-SCR-002'), ('Tạm ngừng', AD, 'Ngừng bán', 'MENU-SCR-001')],
 [('Tên trùng hoặc giá sai', 'Tên đã có hoặc giá không hợp lệ.', 'lỗi', 'MENU-UC-001 EF-1'), ('Không có quyền', 'Bạn không có quyền làm việc này.', 'lỗi', 'CA-BR-003')],
 tbl(['Món', 'Tại quán', 'Mang đi', 'Trạng thái'], ['Cà phê sữa', '25.000đ', '22.000đ', 'Đang bán'], ['Trà đào', '30.000đ', '28.000đ', 'Đang bán']) + row(inp('Tên món', 'Cà phê sữa'), sel('Nhóm', 'Cà phê', 'Trà', 'Nước ép')) + row(inp('Giá tại quán', '25000'), inp('Giá mang đi', '22000')) + btn('Lưu món', msg='Đã lưu.') + btn('Công thức', 'MENU-SCR-002', p=False) + sub('Tạm ngừng', 'Món đã tạm ngừng.'))

scr('MENU-SCR-002', 'Công thức món', 'Định lượng, các bước, tuỳ chọn gia giảm', AD, 'MENU-UC-002',
 [('Nguyên liệu, lượng', 'Bảng theo hình thức bán', 'Có', 'Lượng lớn hơn 0 (g, ml, cái, số trái)', 'KHO-BR-003, MENU-BR-002'), ('Các bước làm', 'Chữ nhiều dòng', 'Có', '', 'MENU-BR-002'), ('Tuỳ chọn gia giảm', 'Nhóm chọn một / nhiều', 'Không', 'Đổi lượng + giá cộng thêm', 'MENU-BR-006')],
 [('Lưu phiên bản mới', AD, 'Tạo phiên bản công thức', 'MENU-SCR-001'), ('Quay lại', AD, 'Không lưu', 'MENU-SCR-001')],
 [('Dòng sai', 'Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.', 'lỗi', 'MENU-UC-002 EF-1'), ('Còn món thiếu công thức', 'Món đang bán chưa có công thức: (danh sách).', 'cảnh báo', 'MENU-BR-002')],
 sel('Hình thức', 'Tại quán', 'Mang đi') + tbl(['Nguyên liệu', 'Lượng', 'Đơn vị'], ['Cà phê bột', '20', 'g'], ['Sữa đặc', '30', 'ml'], ['Đá', '120', 'g']) + '<label>Các bước<textarea>1. Ủ phin 5 phút. 2. Thêm sữa. 3. Thêm đá.</textarea></label>' + tbl(['Tuỳ chọn', 'Đổi lượng', 'Giá thêm'], ['Ít sữa', 'Sữa đặc −10 ml', '0đ'], ['Thêm shot', 'Cà phê +10 g', '5.000đ']) + btn('Lưu phiên bản mới', 'MENU-SCR-001') + btn('Quay lại', 'MENU-SCR-001', p=False))

scr('MENU-SCR-003', 'Báo hết', 'Báo hết món, nguyên liệu và mở bán lại', 'Người có quyền (CA-BR-006)', 'MENU-UC-005',
 [('Món hoặc nguyên liệu', 'Chọn', 'Có', '', 'MENU-BR-007')],
 [('Báo hết', 'Người có quyền', 'Ghi người, giờ', 'MENU-SCR-003'), ('Mở bán lại', 'Người có quyền', 'Bỏ trạng thái hết', 'MENU-SCR-003')],
 [('Đã báo', 'Đã báo hết.', 'thành công', 'MENU-BR-007')],
 tbl(['Tên', 'Loại', 'Trạng thái', ''], ['Trà vải', 'Món', 'Hết', btn('Mở bán lại', msg='Đã mở bán lại.', p=False)], ['Sữa tươi', 'Nguyên liệu', 'Còn', btn('Báo hết', msg='Đã báo hết.')]))

scr('KHO-SCR-001', 'Nhập hàng', 'Ghi phiếu nhập', AD, 'KHO-UC-001',
 [('Ngày, nơi mua', 'Ngày, chữ', 'Có', '', 'CA-BR-001'), ('Số lượng theo đơn vị mua', 'Số', 'Có', 'Số dương; có quy đổi', 'KHO-BR-004'), ('Số trái, tổng kg (trái cây)', 'Số', 'Khi là trái cây', '', 'KHO-BR-005'), ('Tổng tiền', 'Số tiền (đ)', 'Có', 'Số dương', 'MENU-BR-004')],
 [('Xác nhận phiếu', AD, 'Ghi lô, chỉ ghi thêm', 'KHO-SCR-001')],
 [('Số sai', 'Số lượng và tiền phải lớn hơn 0.', 'lỗi', 'KHO-UC-001 EF-1'), ('Chưa có quy đổi', 'Chưa khai quy đổi cho đơn vị này.', 'cảnh báo', 'KHO-BR-004'), ('Lưu xong', 'Đã ghi phiếu nhập.', 'thành công', 'KHO-BR-001')],
 row(inp('Ngày', '2026-12-04', 'date'), inp('Nơi mua', 'Chợ huyện')) + tbl(['Mặt hàng', 'Mua', 'Quy đổi', 'Tiền'], ['Cà phê bột', '2 túi', '1.000 g', '180.000đ'], ['Ổi', '20 trái · 4,5 kg', '20 trái', '90.000đ']) + btn('Xác nhận phiếu', msg='Đã ghi phiếu nhập.'))

scr('KHO-SCR-002', 'Hao hụt, dùng thêm', 'Ghi lượng mất hoặc dùng ngoài công thức', NV, 'KHO-UC-003',
 [('Nguyên liệu hoặc món', 'Chọn', 'Có', 'Trừ loại nhân viên tự kiểm soát', 'KHO-BR-016'), ('Số lượng', 'Số', 'Có', 'Lớn hơn 0', 'KHO-BR-007'), ('Đơn liên quan', 'Chọn', 'Không', '', 'KHO-BR-007'), ('Lý do', 'Chọn danh sách', 'Theo cài đặt', '', 'KHO-BR-007, CA-BR-005')],
 [('Ghi', NV, 'Trừ kho, vào danh sách cho quản trị', 'KHO-SCR-002')],
 [('Thiếu lý do', 'Chọn lý do.', 'lỗi', 'CA-BR-005'), ('Ghi xong', 'Đã ghi.', 'thành công', 'KHO-BR-008')],
 sel('Nguyên liệu / món', 'Sữa tươi', 'Cà phê bột') + inp('Số lượng', '100') + sel('Đơn liên quan', '(không)', '041226-007') + sel('Lý do', '(chọn)', 'Đổ vỡ', 'Hết hạn', 'Khác') + btn('Ghi', msg='Đã ghi.'))

scr('KHO-SCR-003', 'Đối soát', 'Đếm thực và điều chỉnh tồn', AD, 'KHO-UC-004',
 [('Số đếm thực', 'Số, 1 chữ số thập phân', 'Có', 'Đơn vị gốc hoặc đơn vị mua', 'KHO-BR-011, KHO-BR-012'), ('Lý do chênh', 'Chọn danh sách', 'Khi vượt mức', 'Không tắt được', 'KHO-BR-002, KHO-BR-015')],
 [('Xác nhận đối soát', AD, 'Ghi dòng điều chỉnh, lưu biên bản', 'KHO-SCR-003')],
 [('Còn món chờ pha', 'Còn món chờ pha, tồn tính chưa đủ.', 'lỗi', 'KHO-UC-004 EF-2'), ('Thiếu lý do', 'Còn mặt hàng vượt mức chưa có lý do.', 'lỗi', 'KHO-BR-002'), ('Lưu xong', 'Đã lưu đối soát.', 'thành công', 'KHO-BR-011')],
 tbl(['Mặt hàng', 'Tồn tính', 'Đếm thực', 'Lệch', 'Lý do'], ['Cà phê bột', '760 g', '<input value="750">', '−10 g', 'Trong mức'], ['Sữa đặc', '900 ml', '<input value="700">', '<b class="bad">−200 ml</b>', '<span class="boxes"><label class="box"><input type="checkbox"><span>Đổ vỡ</span></label><label class="box"><input type="checkbox"><span>Hết hạn</span></label></span>']) + btn('Xác nhận đối soát', msg='Còn mặt hàng vượt mức chưa có lý do.', kind='err'))

scr('KHO-SCR-004', 'Mức cho phép', 'Đặt cách kiểm soát và mức theo nhóm hoặc nguyên liệu', AD, 'KHO-UC-008',
 [('Nhóm hoặc nguyên liệu', 'Chọn', 'Có', 'Mức riêng ưu tiên hơn nhóm', 'KHO-BR-015'), ('Kiểu mức', 'Lượng / % tồn tính / % đã dùng / Nhân viên tự kiểm soát', 'Có', '', 'KHO-BR-015, KHO-BR-016'), ('Giá trị', 'Số', 'Trừ loại tự kiểm soát', 'Không âm, 1 chữ số thập phân', 'KHO-BR-015')],
 [('Lưu', AD, 'Ghi người, giờ', 'KHO-SCR-004')],
 [('Giá trị sai', 'Giá trị phải là số không âm.', 'lỗi', 'KHO-UC-008 EF-1'), ('Lưu xong', 'Đã lưu.', 'thành công', 'KHO-BR-015')],
 sel('Nhóm / nguyên liệu', 'Nhóm sữa', 'Nhóm cà phê', 'Đá viên') + sel('Kiểu mức', '% lượng đã dùng', '% tồn tính', 'Lượng cố định', 'Nhân viên tự kiểm soát') + inp('Giá trị', '5.0') + btn('Lưu', msg='Đã lưu.'))

scr('KHO-SCR-005', 'Báo cuối ngày', 'Báo nguyên liệu tự kiểm soát', NV, 'KHO-UC-009',
 [('Còn lại, đã dùng', 'Số, đơn vị mua, 1 chữ số thập phân', 'Có', 'Không âm', 'KHO-BR-017'), ('Đã hết', 'Đánh dấu', 'Không', 'Chỉ khi còn = 0', 'KHO-BR-017')],
 [('Gửi báo cáo', NV, 'Lưu, ghi chênh nếu có', 'KHO-SCR-005')],
 [('Số sai', 'Số không hợp lệ.', 'lỗi', 'KHO-UC-009 EF-1'), ('Không khớp', 'Chênh (số) so với đầu kỳ + nhập − còn.', 'cảnh báo', 'KHO-BR-018'), ('Lưu xong', 'Đã gửi báo cáo.', 'thành công', 'KHO-BR-017')],
 tbl(['Nguyên liệu', 'Đầu kỳ + nhập', 'Còn', 'Đã dùng', 'Hết?'], ['Đá viên (bao)', '3,0', '<input value="1.0">', '<input value="2.0">', '<input type="checkbox">']) + btn('Gửi báo cáo', msg='Đã gửi báo cáo.'))

scr('CA-SCR-002', 'Tài khoản', 'Thêm, khoá, đặt lại PIN', 'ACT-001', 'CA-UC-003',
 [('Tên', 'Chữ', 'Có', 'Không trùng tài khoản đang hoạt động', 'CA-BR-001'), ('Vai trò', 'Quản trị / Nhân viên', 'Có', 'Luôn còn ít nhất 1 Quản trị', 'CA-BR-003'), ('PIN, nhập lại PIN', 'Số, ẩn (nhân viên tự nhập)', 'Có', 'Độ dài TBD (câu 5); không trùng', 'CA-BR-007')],
 [('Lưu tài khoản', 'ACT-001', 'Tài khoản Hoạt động', 'CA-SCR-002'), ('Khoá', 'ACT-001', 'Đã khoá', 'CA-SCR-002'), ('Phân quyền', 'ACT-001', 'Mở quyền của người đó', 'CA-SCR-003')],
 [('PIN sai quy tắc', 'PIN không hợp lệ hoặc hai lần không khớp.', 'lỗi', 'CA-UC-003 EF-2'), ('Khoá quản trị cuối', 'Phải còn ít nhất một Quản trị.', 'lỗi', 'CA-UC-003 EF-3')],
 tbl(['Tên', 'Vai trò', 'Trạng thái', ''], ['Chủ quán', 'Quản trị', 'Hoạt động', ''], ['Nhân viên A', 'Nhân viên', 'Hoạt động', btn('Phân quyền', 'CA-SCR-003', p=False) + sub('Khoá', 'Đã khoá.')]) + row(inp('Tên'), sel('Vai trò', 'Nhân viên', 'Quản trị')) + row(inp('PIN', '', 'password'), inp('Nhập lại PIN', '', 'password')) + btn('Lưu tài khoản', msg='Đã lưu.'))

scr('CA-SCR-003', 'Quyền của nhân viên', 'Cấp, thu hồi từng quyền', 'ACT-001', 'CA-UC-006',
 [('Từng quyền', 'Bật / tắt', 'Không', 'Không có các việc cấm cấp', 'CA-BR-006, CA-BR-007')],
 [('Lưu quyền', 'ACT-001', 'Ghi người, giờ', 'CA-SCR-002')],
 [('Không phải quản trị', 'Chỉ Quản trị được cấp quyền.', 'lỗi', 'CA-BR-007'), ('Lưu xong', 'Đã lưu quyền.', 'thành công', 'CA-BR-006')],
 '<p><b>Nhân viên A</b></p>' + ''.join(chk(q) for q in ['Sửa món và giá', 'Sửa công thức', 'Báo hết món', 'Nhập hàng', 'Đối soát kho', 'Xem lịch sử', 'Cấu hình lý do']) + btn('Lưu quyền', 'CA-SCR-002'))

scr('CA-SCR-004', 'Lịch sử thao tác', 'Tra ai làm gì, lúc nào', AD, 'CA-UC-004',
 [('Mã đơn, mã dòng kho hoặc ca', 'Chữ / chọn', 'Một trong ba', '', 'CA-BR-001'), ('Người, khoảng ngày', 'Chọn', 'Không', '', 'CA-BR-001')],
 [('Tìm', AD, 'Hiện thao tác theo thời gian', 'CA-SCR-004')],
 [('Không thấy', 'Không có bản ghi.', 'cảnh báo', 'CA-UC-004 EF-1')],
 row(inp('Mã đơn / dòng kho', '041226-007'), sel('Người', '(tất cả)', 'Nhân viên A'), inp('Từ ngày', '2026-12-04', 'date')) + btn('Tìm', msg='Tìm thấy 2 thao tác.') + tbl(['Giờ', 'Đăng nhập', 'Chịu trách nhiệm', 'Việc', 'Trước → sau'], ['08:12', 'Nhân viên A', 'A', 'Thu tiền', 'Chưa thu → Đã thu'], ['08:18', 'Nhân viên A', 'A', 'Pha xong', 'Chờ pha → Hoàn tất']))

scr('CA-SCR-005', 'Danh sách lý do', 'Cấu hình lý do theo loại thao tác', AD, 'CA-UC-005',
 [('Loại thao tác', 'Chọn', 'Có', '', 'CA-BR-005'), ('Tên lý do', 'Chữ', 'Có', 'Không trống, không trùng', 'CA-BR-005'), ('Bắt buộc lý do', 'Bật / tắt', '—', 'Một số loại không tắt được', 'CA-BR-005')],
 [('Lưu', AD, 'Ghi giá trị trước và sau', 'CA-SCR-005')],
 [('Tắt loại luôn bắt buộc', 'Loại này luôn bắt buộc lý do.', 'lỗi', 'CA-BR-005'), ('Tên sai', 'Tên lý do trống hoặc đã có.', 'lỗi', 'CA-UC-005 EF-2')],
 sel('Loại thao tác', 'Dùng ngoài công thức', 'Huỷ đơn (luôn bắt buộc)', 'Tặng', 'Khoản chi') + chk('Bắt buộc chọn lý do', True) + tbl(['Lý do', 'Trạng thái'], ['Đổ vỡ', 'Đang dùng'], ['Hết hạn', 'Đang dùng']) + inp('Thêm lý do') + btn('Lưu', msg='Đã lưu.'))

NHOM = [('Bán hàng', ['DON-SCR-001', 'DON-SCR-003', 'MENU-SCR-003']), ('Ca và tiền', ['CA-SCR-001', 'TT-SCR-001', 'TT-SCR-002']), ('Kho', ['KHO-SCR-001', 'KHO-SCR-002', 'KHO-SCR-003', 'KHO-SCR-005']),
        ('Quản trị', ['MENU-SCR-001', 'KHO-SCR-004', 'CA-SCR-002', 'CA-SCR-004', 'CA-SCR-005'])]

exec(open('bang-chung/BA-05/v03.py', encoding='utf-8').read())

# ---------- bảng phủ: lấy bước của tác nhân từ DOC-05
def actor_steps(uc):
    b = uc_text[uc_text.index('### ' + uc):]
    end = b.find('\n### ', 5)
    b = b[:end] if end > 0 else b
    return list(dict.fromkeys(int(m[1]) for m in re.finditer(r'(?m)^\| *(\d+) *\| *ACT-\d+ *\|', b)))
OVR = {('DON-UC-001', 4): 'DON-SCR-002', ('DON-UC-001', 5): 'DON-SCR-002', ('DON-UC-001', 7): 'DON-SCR-002'}
cov = sorted({(s['tr'], st, OVR.get((s['tr'], st), s['i'])) for s in S if s['i'] not in ('DON-SCR-002', 'DON-SCR-004', 'CA-SCR-006') for st in actor_steps(s['tr'])})

# ---------- luồng điều hướng
edges = {}
for s in S:
    for a in s['a']:
        if a[3] != s['i']: edges[(s['i'], a[3])] = a[0]
for g, l in NHOM:
    for i in l:
        if i != 'CA-SCR-001': edges.setdefault(('CA-SCR-001', i), f'Menu {g}')
nid = lambda i: i.replace('-', '')
flow = '\n'.join(f'  {nid(a)}["{a} {by[a]["ten"]}"] -- "{t}" --> {nid(b)}["{b} {by[b]["ten"]}"]' for (a, b), t in edges.items())

def md(h, rows):
    return '\n'.join(['| ' + ' | '.join(h) + ' |', '|' + '---|' * len(h)] + ['| ' + ' | '.join(str(c).replace('|', '/') for c in r) + ' |' for r in rows])

D = []
w = D.append
w('# DOC-19 — Bản phác giao diện (Prototype): Phần mềm quản lý bán hàng quán HIÊN — mọi module\n')
w(md(['Phiên bản', 'Ngày', 'Trạng thái', 'Việc', 'Chế độ'], [['0.8', '2026-12-07', 'Draft', 'BA-05', 'mvp']]))
w('\n> Nguyên tắc: `quy-tac/BA/DOC-19-prototype.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.\n')
w('## Duyệt ý chính\n')
w(md(['#', 'Ý chính', 'Phạm vi (mục / ID)', 'Duyệt'], [
    [1, f'{len(S)} màn hình cho mọi use case mức Must', 'Mục 2', ''],
    [2, 'Mọi cỡ màn hình; bố cục dày thông tin; lựa chọn là ô tô nổi; thao tác phụ là hộp nổi trên cùng màn hình; xem cách pha chia hai khung', 'Mục 3', ''],
    [3, 'Đường đi chính: mở ca → bán hàng → thu tiền → hàng chờ pha', 'Mục 4', ''],
    [4, 'Trường, nút, câu thông báo của từng màn hình', 'Mục 5', '']]))
w('\n## 1. Phạm vi prototype\n\n- Dựa trên: DOC-05 phiên bản 0.7, DOC-04 phiên bản 0.7.\n- Use case được vẽ: mọi UC mức Must (đợt 1 và đợt 2). UC mức Should / Could chưa vẽ (câu 4).\n- Mức chi tiết: bản phác đơn giản, bấm thử được, dữ liệu giả.\n- Yêu cầu của chủ quán (chat 2026-12-04, DOC-03 C-008): giao diện co giãn theo mọi cỡ màn hình, thử từ rộng 320 px đến 1920 px. Rộng hơn 820 px: menu bên trái; từ 820 px trở xuống (gồm mốc): nút Menu; từ 600 px trở xuống (gồm mốc): bảng xếp thành thẻ.\n- Yêu cầu của chủ quán (chat 2026-12-04): hạn chế chuyển màn, dùng hộp nổi trên cùng màn hình (đóng bằng nút Đóng, phím Esc hoặc bấm ra ngoài); giao diện gọn, nhiều thông tin; lựa chọn là ô bấm có tô nổi; mỗi dòng món chọn riêng đường, đá, topping theo cấu hình của quản trị; xem cách pha hai khung trái phải (từ 600 px trở xuống thì xếp trên dưới); ảnh món tối đa 4, mỗi ảnh lưu dưới 1 MB (MENU-BR-008).\n- Đăng nhập (chat 2026-12-04, CA-BR-008): tài khoản và mật khẩu thay mã PIN; quản trị tạo tài khoản; tên tài khoản tự viết hoa, 4–20 ký tự; mật khẩu 6–50 ký tự, sai 5 lần khoá 15 phút, có nút con mắt, tự đổi được (CA-BR-009); ngưỡng tự chi quản trị cấu hình (TT-BR-005). Người duyệt khoản chi nhập tài khoản và mật khẩu (đề xuất).\n- Bản 0.8 (chat 2026-12-07, CR-013 … CR-023): mọi người báo hết, mở bán lại cần quyền (MENU-SCR-003); in hoá đơn và phiếu pha, mẫu phiếu quản trị sửa (DON-SCR-002, 003, 005); tài khoản nhận chuyển khoản tối đa 3 (TT-SCR-004); báo cáo ngày (TT-SCR-003); công thức tạm (DON-SCR-003); dấu topping (MENU-SCR-002); nhắc báo cuối ngày khi chốt ca, không chặn (TT-SCR-002, KHO-SCR-005); lý do làm lại luôn bắt buộc (CA-SCR-005).\n- Lý do (chat 2026-12-04, theo CA-BR-005): chọn bằng ô từ danh sách quản trị cấu hình, ô Khác thì nhập. Ô lý do và nút chỉ hiện hoặc mở khi cần (lệch tiền, trả sau, tặng, thiếu nguyên liệu).\n- Nơi lưu: [tai-lieu/prototype/index.html](prototype/index.html), mở bằng trình duyệt; một file, mỗi màn hình có địa chỉ `#ID`.\n')
w('## 2. Danh sách màn hình\n')
w(md(['ID', 'Tên màn hình', 'Mục đích', 'Tác nhân', 'Ưu tiên (MoSCoW)', 'File / Link bản vẽ', 'Trace', 'Duyệt'],
     [[s['i'], s['ten'], s['md'], s['ai'], s.get('mo', 'Must'), f'[bản vẽ](prototype/index.html#{s["i"]})', s['tr'], ''] for s in S]))
w('\n### Bảng phủ use case\n')
w(md(['UC', 'Bước của tác nhân (luồng chính)', 'Màn hình'], cov))
w('\n## 3. Wireframe\n\nTất cả nằm trong một file bấm thử được; mỗi dòng dưới là một khung màn hình.\n')
for s in S: w(f'### {s["i"]} — {s["ten"]}\n\n[Mở bản vẽ](prototype/index.html#{s["i"]})\n')
w('## 4. Luồng điều hướng\n\nMàn hình bắt đầu: CA-SCR-001. Sau khi mở ca, menu bên trái đi tới các màn hình theo quyền (CA-BR-003).\n\n```mermaid\nflowchart LR\n' + flow + '\n```\n')
w('## 5. Chi tiết màn hình\n')
for s in S:
    w(f'### {s["i"]} — {s["ten"]}\n\n**Trường dữ liệu**\n')
    w(md(['Trường (nhãn hiển thị)', 'Kiểu', 'Bắt buộc', 'Giới hạn / Định dạng', 'Quy tắc (BR)'], s['f']))
    w('\n**Hành động**\n')
    w(md(['Hành động', 'Ai được thấy', 'Kết quả', 'Đi tới'], s['a']))
    w('\n**Thông báo**\n')
    w(md(['Khi nào', 'Nội dung hiển thị', 'Loại', 'Quy tắc (BR) / Luồng (UC)'], s['m']))
    w('')
old = open('tai-lieu/DOC-19-prototype.md', encoding='utf-8').read()
w('## 6. Trạng thái màn hình ▸ full\n\n> Nợ tài liệu: chế độ mvp.\n')
w(old[old.index('## 7. Câu hỏi mở'):].rstrip())
doc = '\n'.join(D) + '\n'
_a = doc.index('## Duyệt ý chính'); _b = doc.index('## 1. Phạm vi')
_ok = set(re.findall(r'(?m)^\| ([1-4]) \|[^\n]*\| ok \|[ ]*$', old[old.index('## Duyệt ý chính'):old.index('## 1. Phạm vi')]))
_s = re.sub(r'(?m)^(\| ([1-4]) \|[^\n]*\|) +\|$', lambda m: m[1] + ' ok |' if m[2] in _ok else m[0], doc[_a:_b])
doc = doc[:_a] + _s + doc[_b:]
open('tai-lieu/DOC-19-prototype.md', 'w', encoding='utf-8').write(doc)

# ---------- tự kiểm
must = set(re.findall(r'(?m)^\| *([A-Z]+-UC-\d{3}) *\|[^|]*\|[^|]*\| *Must', uc_text))
print('man hinh', len(S), '| UC Must', len(must), '| UC thieu', sorted(must - {c[0] for c in cov}))
print('buoc thieu', [(u, st) for u in sorted(must) for st in actor_steps(u) if not any(c[:2] == (u, st) for c in cov)])
print('UC khong co buoc', [u for u in sorted(must) if not actor_steps(u)])
br = read('tai-lieu/DOC-04*')
print('BR la', sorted(r for r in set(re.findall(r'[A-Z]+-BR-\d{3}', doc)) if r not in br))
print('man mo coi', sorted(set(IDS) - {'CA-SCR-001'} - {b for _, b in edges}))
