import glob, re, shutil, os, sys
sys.stdout.reconfigure(encoding='utf-8')
bk = 'bang-chung/BA-05/truoc-ap-cr009-011'
os.makedirs(bk, exist_ok=True)
F = {n: glob.glob(f'tai-lieu/DOC-{n}*.md')[0] for n in ('03', '04', '05', '18')}
T, NL = {}, {}
for n, f in F.items():
    shutil.copy(f, bk)
    t = open(f, 'rb').read().decode('utf-8')
    NL[n] = '\r\n' if '\r\n' in t else '\n'
    T[n] = t.replace('\r\n', '\n')

def rep(n, a, b, count=1):
    assert T[n].count(a) >= 1, (n, a)
    T[n] = T[n].replace(a, b, count)

def row_index(L, i, sec):
    cur = ''
    for k, l in enumerate(L):
        if l.startswith('## '):
            cur = l
        if cur.startswith(sec) and re.match(r'\| *%s +\|' % i, l):
            return k
    raise KeyError((i, sec))

def after(n, i, sec, new):
    L = T[n].split('\n')
    L.insert(row_index(L, i, sec) + 1, new)
    T[n] = '\n'.join(L)

def cell(n, i, sec, idx, fn):
    L = T[n].split('\n')
    k = row_index(L, i, sec)
    c = L[k].rstrip().split('|')
    c[idx] = ' ' + fn(c[idx].strip()) + ' '
    L[k] = '|'.join(c)
    T[n] = '\n'.join(L)

U = 'Tên tài khoản tự viết hoa, 4 đến 20 ký tự (gồm mốc); mật khẩu từ 6 ký tự (gồm mốc); quản trị tạo tài khoản'
IMG = 'Ảnh món lưu dưới 1 MB (đề xuất: ảnh lớn hơn thì thu nhỏ trước khi lưu)'

# DOC-03
after('03', 'MENU-BRD-006', '## 6.', '| MENU-BRD-007 | Quán cần mỗi món có ảnh do người có quyền tải lên | Should | Món hiện đúng ảnh đã tải; file lưu nhỏ hơn 1 MB | Chủ quán (CR-010) | BO-004 | ok |')
after('03', 'MENU-BR-007', '## 7.', f'| MENU-BR-008 | {IMG} | Chủ quán (CR-010) | MENU-BRD-007 | ok |')
after('03', 'CA-BR-007', '## 7.', f'| CA-BR-008 | {U} | Chủ quán (CR-011) | CA-BRD-001 | ok |')
after('03', 'C-007', '## 8.', '| C-008 | Giao diện dùng được trên mọi cỡ màn hình (khoảng thử đề xuất: rộng 320 px đến 1920 px) | công nghệ | Chủ quán (CR-009) | ok |')
T['03'], k = re.subn(r'(?m)^\| 1\.3( +)\|', r'| 1.4\1|', T['03'], count=1)
assert k == 1

# DOC-04
after('04', 'MENU-BR-007', '## 2.', f'| MENU-BR-008 | {IMG} | Kiểm tra | Should | Chủ quán (CR-010) | Đợt 1 (ngày TBD) | MENU-BRD-007 | ok |')
after('04', 'CA-BR-007', '## 2.', f'| CA-BR-008 | {U} | Kiểm tra | Must | Chủ quán (CR-011) | Đợt 1 (ngày TBD) | CA-BRD-001 | ok |')
for i in ('CA-BR-002', 'CA-BR-007'):
    cell('04', i, '## 2.', -2, lambda v: 'ok')
rep('04', 'Người dùng đăng nhập bằng PIN;', 'Người dùng đăng nhập bằng tài khoản và mật khẩu (CA-BR-008);')
rep('04', 'tạo, khoá tài khoản, đặt lại PIN, đổi vai trò', 'tạo, khoá tài khoản, đặt lại mật khẩu, đổi vai trò')
rep('04', 'Nhân viên vẫn tự đặt PIN của mình khi quản trị tạo hoặc đặt lại tài khoản', 'Quản trị đặt mật khẩu khi tạo hoặc đặt lại tài khoản (CA-BR-008)')
block = f'''### CA-BR-008 — Tài khoản và mật khẩu đăng nhập

| Trường | Nội dung |
|---|---|
| Phát biểu | {U}. Đăng nhập bằng tên tài khoản và mật khẩu, không dùng mã PIN |
| Nếu (IF) | Tạo tài khoản, đặt lại mật khẩu hoặc đăng nhập |
| Thì (THEN) | Chỉ nhận tên tài khoản từ 4 đến 20 ký tự (gồm mốc), lưu bằng chữ hoa, không trùng; mật khẩu từ 6 ký tự (gồm mốc) |
| Trừ khi (UNLESS) | Không có |
| Ví dụ đúng | Gõ "lan01", lưu thành "LAN01" |
| Ví dụ ngoại lệ | Mật khẩu 5 ký tự: không nhận |
| Nguồn | Chủ quán (CR-011) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | CA-BRD-001 |

'''
rep('04', '### KH-BR-001', block + '### KH-BR-001')
L = T['04'].split('\n')
last = max(k for k, l in enumerate(L[:next(i for i, x in enumerate(L) if x.startswith('## 4.'))]) if re.match(r'\| *\d+ +\| *[A-Z]+-BR-', l))
num = int(L[last].split('|')[1]) + 1
cols = len(L[last].rstrip().split('|')) - 2
vals = [str(num), 'MENU-BR-008', 'Người có quyền tải ảnh món', IMG, 'File không đọc được thành ảnh: không lưu']
assert cols == len(vals), (cols, L[last])
L.insert(last + 1, '| ' + ' | '.join(vals) + ' |')
T['04'] = '\n'.join(L)
T['04'], k = re.subn(r'(?m)^\| 0\.4( +)\|', r'| 0.5\1|', T['04'], count=1)
assert k == 1
rep('04', 'DOC-03 phiên bản 1.3', 'DOC-03 phiên bản 1.4')

# DOC-05
for i in ('CA-UC-001', 'CA-UC-002', 'CA-UC-003', 'TT-UC-001'):
    cell('05', i, '## 2.', -2, lambda v: 'ok')
rep('05', 'Nhân viên nhập mã PIN', 'Nhân viên nhập tên tài khoản và mật khẩu (xem DOC-04 CA-BR-008)')
rep('05', 'không có quyền hoặc PIN sai', 'không có quyền hoặc sai mật khẩu')
T['05'], k = re.subn(r'PIN sai( +\| *Báo sai, không mở ca)', r'Sai tên tài khoản hoặc mật khẩu\1', T['05'])
assert k == 1
rep('05', 'khoá nhập PIN một thời gian', 'khoá đăng nhập một thời gian')
rep('05', 'nhân viên nhập PIN rồi thêm', 'nhân viên đăng nhập rồi thêm')
rep('05', 'người kia nhập PIN của mình', 'người kia đăng nhập bằng tài khoản của mình')
rep('05', 'ACT-002 (tự đặt PIN)', 'Không có')
rep('05', 'quên PIN', 'quên mật khẩu')
rep('05', 'Quản trị chọn thêm tài khoản, nhập tên và vai trò', 'Quản trị chọn thêm tài khoản, nhập tên tài khoản, tên hiển thị và vai trò')
rep('05', 'Hệ thống kiểm tên không trùng tài khoản đang Hoạt động', 'Hệ thống viết hoa và kiểm tên tài khoản 4 đến 20 ký tự, không trùng (xem DOC-04 CA-BR-008)')
T['05'], k = re.subn(r'\| *ACT-002 *\| *Nhân viên tự nhập mã PIN hai lần', '| ACT-001 | Quản trị nhập mật khẩu hai lần', T['05'])
assert k == 1
rep('05', 'Hệ thống kiểm PIN đúng độ dài, hai lần khớp, không trùng PIN tài khoản khác', 'Hệ thống kiểm mật khẩu từ 6 ký tự, hai lần khớp (xem DOC-04 CA-BR-008)')
rep('05', 'Nhân viên quên PIN', 'Nhân viên quên mật khẩu')
rep('05', 'Quản trị chọn đặt lại PIN cho tài khoản đó', 'Quản trị chọn đặt lại mật khẩu cho tài khoản đó')
rep('05', 'PIN không hợp lệ hoặc hai lần không khớp', 'Tên tài khoản hoặc mật khẩu không hợp lệ, hoặc hai lần không khớp')
rep('05', 'nhập mã PIN để duyệt', 'nhập tài khoản và mật khẩu để duyệt')
rep('05', 'nhập tên, nhóm món, giá uống tại quán, giá mang đi', 'nhập tên, nhóm món, giá uống tại quán, giá mang đi; có thể tải ảnh món (xem DOC-04 MENU-BR-008)')
a = T['05'].index('### MENU-UC-001')
head, tail = T['05'][:a], T['05'][a:]
tail, k = re.subn(r'(\| *Trace *\| *MENU-BRD-001)( *)', r'\1, MENU-BRD-007\2', tail, count=1)
assert k == 1
T['05'] = head + tail
cell('05', 'MENU-UC-001', '## 2.', 6, lambda v: v + ', MENU-BRD-007')
after('05', 'MENU-BRD-006', '## 2.', '| MENU-BRD-007 | Should  | MENU-UC-001 | |')
T['05'], k = re.subn(r'(?m)^\| 0\.4( +)\|', r'| 0.5\1|', T['05'], count=1)
assert k == 1
rep('05', 'DOC-03 phiên bản 1.3, DOC-04 phiên bản 0.4', 'DOC-03 phiên bản 1.4, DOC-04 phiên bản 0.5')

# DOC-18
for cr, note in (('CR-009', 'DOC-03 1.4 (C-008)'), ('CR-010', 'DOC-03 1.4 (MENU-BRD-007, MENU-BR-008); DOC-04, DOC-05 0.5'), ('CR-011', 'DOC-03 1.4 (CA-BR-008); DOC-04, DOC-05 0.5')):
    L = T['18'].split('\n')
    k = next(i for i, l in enumerate(L) if re.match(r'\| *%s +\|' % cr, l))
    c = L[k].rstrip().split('|')
    c[6], c[7], c[8], c[-2] = ' Approved ', ' Chủ quán ', ' 2026-12-04 ', ' ok '
    L[k] = '|'.join(c)
    T['18'] = '\n'.join(L)
    a = T['18'].index('### ' + cr)
    head, tail = T['18'][:a], T['18'][a:]
    tail = tail.replace('| Trạng thái | Proposed, chờ duyệt |', f'| Trạng thái | Approved (Chủ quán, 2026-12-04, trong chat); đã áp: {note}; chưa Implemented |', 1)
    T['18'] = head + tail

for n, f in F.items():
    open(f, 'wb').write(T[n].replace('\n', NL[n]).encode('utf-8'))
print('PIN con lai:', [(n, l[:90]) for n in ('03', '04', '05') for l in T[n].split('\n') if re.search(r'\bPIN\b', l)])

# DOC-19 trỏ tới quy tắc thật thay cho số CR
for p, a, b in (('v03.py', "'CR-010'", "'MENU-BR-008'"), ('v05.py', "'CR-011'", "'CA-BR-008'")):
    p = 'bang-chung/BA-05/' + p
    s = open(p, encoding='utf-8').read()
    assert a in s
    open(p, 'w', encoding='utf-8').write(s.replace(a, b))
g = 'bang-chung/BA-05/sinh-doc19.py'
s = open(g, encoding='utf-8').read()
for a, b in (('CR-009)', 'DOC-03 C-008)'), ('(CR-010)', '(MENU-BR-008)'), ('CR-011)', 'CA-BR-008)'), ("'0.5', '2026-12-04'", "'0.6', '2026-12-04'"),
             ('DOC-05 phiên bản 0.4, DOC-04 phiên bản 0.4', 'DOC-05 phiên bản 0.5, DOC-04 phiên bản 0.5')):
    assert a in s, a
    s = s.replace(a, b)
open(g, 'w', encoding='utf-8').write(s)
