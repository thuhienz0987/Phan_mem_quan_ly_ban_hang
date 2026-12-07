import os, re, shutil
os.makedirs('bang-chung/BA-05/truoc-cr012', exist_ok=True)
files = {k: f'tai-lieu/{v}' for k, v in {'3': 'DOC-03-brd.md', '4': 'DOC-04-business-rules.md', '5': 'DOC-05-use-cases.md', '18': 'DOC-18-change-request.md', '19': 'DOC-19-prototype.md'}.items()}
for p in files.values():
    shutil.copy(p, 'bang-chung/BA-05/truoc-cr012/')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/prototype-0.6.html')

def load(k):
    t = open(files[k], encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in t else '\n'
    return t.replace('\r\n', '\n'), nl
def save(k, t, nl):
    open(files[k], 'w', encoding='utf-8', newline='').write(t.replace('\n', nl))

def row(t, i, fn):
    """sửa các ô của mọi dòng bảng có ID i"""
    def f(m):
        c = m[0].split('|')
        fn(c)
        return '|'.join(c)
    t, n = re.subn(rf'(?m)^\| *{i} +\|.*$', f, t)
    assert n, i
    return t
def cell(k, v):
    def fn(c): c[k] = f' {v} '
    return fn
def after(t, i, line):
    m = re.search(rf'(?m)^\| *{i} +\|.*$', t)
    assert m, i
    return t[:m.end()] + '\n' + line + t[m.end():]
def sub(t, a, b, count=1):
    assert t.count(a) >= 1, a
    return t.replace(a, b, count)
def uc(t, u, a, b):
    i = t.index('\n### ' + u)
    j = t.find('\n### ', i + 5)
    s = t[i:j]
    s, n = re.subn(a, lambda m: b(m) if callable(b) else b, s, count=1, flags=re.M)
    assert n == 1, (u, a)
    return t[:i] + s + t[j:]
def ver(t, a, b):
    t, n = re.subn(rf'(?m)^\| {re.escape(a)}( +)\|', lambda m: f'| {b}{m[1]}|', t, count=1)
    assert n == 1, a
    return t

CA8 = 'Tên tài khoản gồm chữ không dấu và số, không khoảng trắng, tự viết hoa, 4 đến 20 ký tự (gồm mốc); mật khẩu 6 đến 50 ký tự (gồm mốc); sai mật khẩu 5 lần liên tiếp thì khoá đăng nhập 15 phút, quản trị mở sớm được; quản trị tạo tài khoản'
CA9 = 'Người dùng tự đổi được mật khẩu của mình; không bắt đổi ở lần đăng nhập đầu'
TT5 = 'Quản trị cấu hình ngưỡng nhân viên được tự chi, mặc định 10.000.000đ, tính theo từng khoản; khoản lớn hơn ngưỡng phải được người có quyền duyệt'
MENU8 = 'Mỗi món tối đa 4 ảnh; mỗi ảnh lưu dưới 1 MB, ảnh lớn hơn được tự thu nhỏ trước khi lưu'

# DOC-03
t, nl = load('3')
for i, v in [('CA-BR-008', CA8), ('MENU-BR-008', MENU8)]:
    t = row(t, i, cell(2, v))
t = row(t, 'MENU-BRD-007', lambda c: (cell(2, 'Quán cần mỗi món có tối đa 4 ảnh do người có quyền tải lên')(c), cell(4, 'Món hiện đúng ảnh đã tải; mỗi ảnh lưu nhỏ hơn 1 MB')(c)))
t = after(t, 'CA-BR-008', f'| CA-BR-009 | {CA9} | Chủ quán (CR-012) | CA-BRD-001 | ok |')
t = after(t, 'TT-BR-004', f'| TT-BR-005 | {TT5} | Chủ quán (CR-012) | TT-BRD-004 | ok |')
save('3', ver(t, '1.4', '1.5'), nl)

# DOC-04
t, nl = load('4')
for i, v in [('CA-BR-008', CA8), ('MENU-BR-008', MENU8)]:
    def fn(c, v=v):
        if len(c) > 8: c[2] = f' {v} '
    t = row(t, i, fn)
EFF = 'Đợt 1 (ngày TBD)'
t = after(t, 'CA-BR-008', f'| CA-BR-009 | {CA9} | Phân quyền | Must | Chủ quán (CR-012) | {EFF} | CA-BRD-001 | ok |')
t = after(t, 'TT-BR-004', f'| TT-BR-005 | {TT5} | Kiểm tra | Must | Chủ quán (CR-012) | {EFF} | TT-BRD-004 | ok |')
i = t.index('### CA-BR-008'); j = t.index('Trace', i); j = t.index('\n', j)
d = t[i:j]
def line(d, k, v):
    d, n = re.subn(rf'(?m)^\| {re.escape(k)} +\|.*$|^\| {re.escape(k)} \|.*$', f'| {k} | {v} |', d, count=1)
    assert n == 1, k
    return d
d = line(d, 'Phát biểu', CA8 + '. Đăng nhập bằng tên tài khoản và mật khẩu, không dùng mã PIN; ô mật khẩu có nút con mắt để xem hoặc ẩn')
d = line(d, 'Thì (THEN)', 'Chỉ nhận tên và mật khẩu đúng quy tắc, tên không trùng; đủ 5 lần sai liên tiếp thì khoá đăng nhập 15 phút')
d = line(d, 'Ví dụ ngoại lệ', 'Mật khẩu 5 ký tự: không nhận. Sai lần thứ 5: khoá 15 phút')
d = line(d, 'Nguồn', 'Chủ quán (CR-011, CR-012)')
def detail(i, name, st, cond, then, trace):
    rows = [('Phát biểu', st), ('Nếu (IF)', cond), ('Thì (THEN)', then), ('Trừ khi (UNLESS)', 'Không có'), ('Nguồn', 'Chủ quán (CR-012)'),
            ('Hiệu lực', 'Từ ngày chạy đợt 1 (TBD) đến không thời hạn'), ('Ưu tiên khi xung đột', 'Không có'), ('Trace', trace)]
    return f'### {i} — {name}\n\n| Trường | Nội dung |\n|---|---|\n' + '\n'.join(f'| {a} | {b} |' for a, b in rows)
more = [detail('CA-BR-009', 'Tự đổi mật khẩu', CA9, 'Người dùng đã đăng nhập chọn đổi mật khẩu', 'Nhập đúng mật khẩu cũ (đề xuất), mật khẩu mới hai lần theo CA-BR-008 thì lưu', 'CA-BRD-001'),
        detail('TT-BR-005', 'Ngưỡng nhân viên được tự chi', TT5, 'Nhân viên ghi khoản chi', 'Khoản lớn hơn ngưỡng thì đòi người có quyền duyệt; bằng ngưỡng thì tự chi được', 'TT-BRD-004')]
t = t[:i] + d + '\n\n' + '\n\n'.join(more) + t[j:]
save('4', ver(t, '0.5', '0.6'), nl)

# DOC-05
t, nl = load('5')
t = uc(t, 'CA-UC-001', r'TBD \(câu 1\)', 'xem DOC-04 CA-BR-008')
t = uc(t, 'CA-UC-001', r'^\| AF-2 .*$', lambda m: m[0] + '\n| AF-3 | 6 | Người dùng muốn đổi mật khẩu của mình | Nhập mật khẩu cũ (đề xuất), mật khẩu mới hai lần; hệ thống kiểm và lưu (xem DOC-04 CA-BR-009, CA-BR-008) | Kết thúc |')
t = uc(t, 'CA-UC-001', r'sai liên tiếp quá số lần cho phép thì khoá đăng nhập một thời gian \(TBD, câu 1\)', 'sai 5 lần liên tiếp thì khoá đăng nhập 15 phút, quản trị mở sớm được (xem DOC-04 CA-BR-008)')
t = uc(t, 'CA-UC-003', r'4 đến 20 ký tự, không trùng', '4 đến 20 ký tự, chỉ chữ không dấu và số, không trùng')
t = uc(t, 'CA-UC-003', r'từ 6 ký tự, hai lần khớp', '6 đến 50 ký tự, hai lần khớp')
t = uc(t, 'CA-UC-003', r'TBD \(câu 1\)', '')
t = uc(t, 'CA-UC-003', r'^\| AF-2 .*$', lambda m: m[0] + '\n| AF-3 | 1 | Tài khoản đang bị khoá do sai 5 lần | Quản trị mở khoá sớm (xem DOC-04 CA-BR-008) | Kết thúc |')
t = uc(t, 'TT-UC-001', r'TBD \(câu 1\)', 'xem DOC-04 TT-BR-005')
t = uc(t, 'TT-UC-001', r'^\| AF-2 .*$', lambda m: m[0] + '\n| AF-3 | 1 | Quản trị muốn đổi ngưỡng tự chi | Quản trị nhập số tiền; hệ thống lưu, ghi người và giờ (xem DOC-04 TT-BR-005) | Kết thúc |')
t = uc(t, 'MENU-UC-001', r'có thể tải ảnh món \(', 'có thể tải tối đa 4 ảnh món (')
save('5', ver(t, '0.5', '0.6'), nl)

# DOC-18
t, nl = load('18')
t = row(t, 'CR-012', lambda c: (cell(6, 'Approved')(c), cell(7, 'Chủ quán')(c), cell(8, '2026-12-04')(c), cell(10, 'ok')(c)))
t, n = re.subn(r'(?m)^\| Còn thiếu \| Khoá do sai 5 lần.*$', '| Đã chốt thêm | Khoá tự mở sau 15 phút, quản trị mở sớm được. Ngưỡng 10.000.000đ tính theo từng khoản |', t)
assert n == 1
i = t.index('### CR-012')
t = t[:i] + sub(t[i:], '| Trạng thái | Proposed |', '| Trạng thái | Approved (Chủ quán, 2026-12-04, trong chat); đã áp: DOC-03 1.5, DOC-04, DOC-05 0.6, DOC-19 0.7; chưa Implemented |')
save('18', t, nl)
print('ok')
