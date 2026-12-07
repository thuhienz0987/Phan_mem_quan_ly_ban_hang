import glob, re, shutil, os, sys
sys.stdout.reconfigure(encoding='utf-8')
bk = 'bang-chung/BA-05/truoc-cr011'
os.makedirs(bk, exist_ok=True)
F = {n: glob.glob(f'tai-lieu/DOC-{n}*.md')[0] for n in ('04', '05', '18')}
for f in F.values():
    shutil.copy(f, bk)

def edit(f, fn):
    t = open(f, 'rb').read().decode('utf-8')
    nl = '\r\n' if '\r\n' in t else '\n'
    L = t.split(nl)
    fn(L)
    open(f, 'wb').write(nl.join(L).encode('utf-8'))

def mark(ids):
    def fn(L):
        sec = ''
        for i, l in enumerate(L):
            if l.startswith('## '):
                sec = l
            m = re.match(r'\| *([A-Z]+-(?:BR|UC)-\d{3}) +\|', l)
            if m and m[1] in ids and sec.startswith('## 2.'):
                c = l.rstrip().split('|')
                if c[-2].strip() == 'ok':
                    c[-2] = ' hỏi lại (CR-011: đăng nhập bằng tài khoản, mật khẩu thay PIN) '
                    L[i] = '|'.join(c)
                    print('hoi lai', m[1])
    return fn

edit(F['04'], mark({'CA-BR-002', 'CA-BR-007'}))
edit(F['05'], mark({'CA-UC-001', 'CA-UC-002', 'CA-UC-003', 'TT-UC-001'}))

def cr(L):
    assert not any('CR-011' in l for l in L)
    i = next(k for k, l in enumerate(L) if re.match(r'\| *CR-010 +\|', l))
    L.insert(i + 1, '| CR-011 | 2026-12-04 | Đăng nhập bằng tài khoản và mật khẩu thay mã PIN | Sửa | Chủ quán | Proposed | | | CA-BR-002, CA-BR-007, CA-UC-001, CA-UC-002, CA-UC-003, TT-UC-001 | |')
    i = next(k for k, l in enumerate(L) if l.startswith('## 4. Lịch sử'))
    L[i:i] = ['### CR-011 — Đăng nhập bằng tài khoản và mật khẩu thay mã PIN', '', '| Trường | Nội dung |', '|---|---|',
        '| Đổi gì | Quản trị tạo tài khoản nhân viên. Đăng nhập bằng tên tài khoản và mật khẩu, bỏ mã PIN. Tên tài khoản mặc định viết hoa, từ 4 đến 20 ký tự (gồm mốc). Mật khẩu từ 6 ký tự (gồm mốc). Thêm quy tắc mới ở DOC-04 và DOC-03 mục 7 (ID cấp khi áp) |',
        '| Lý do | Chủ quán yêu cầu trong chat 2026-12-04 |',
        '| Ảnh hưởng | CA-BR-002, CA-BR-007, CA-UC-001, 002, 003, TT-UC-001 (đã đánh hỏi lại); DOC-19 CA-SCR-001, 002, TT-SCR-001 đã vẽ theo. Chuỗi gián tiếp: bang-chung/BA-05/anh-huong-cr011.txt |',
        '| Công, chi phí | Sửa tài liệu khoảng 0,5 ngày (ước lượng); lập trình chưa ước lượng; 0đ tiền ngoài |',
        '| Rủi ro | Gõ mật khẩu chậm hơn PIN khi đổi người ở quầy (C-003) |',
        '| Trạng thái | Proposed, chờ duyệt |', '', '']
edit(F['18'], cr)
