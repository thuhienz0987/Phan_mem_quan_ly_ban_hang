import shutil
shutil.copy('tai-lieu/DOC-19-prototype.md', 'bang-chung/BA-05/DOC-19-0.4.md')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/prototype-0.4.html')

def patch(p, a, b):
    s = open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (a, s.count(a))
    open(p, 'w', encoding='utf-8').write(s.replace(a, b))

with open('bang-chung/BA-05/v04.py', 'a', encoding='utf-8') as f:
    f.write("\nexec(open('bang-chung/BA-05/v05.py', encoding='utf-8').read())\n")
g = 'bang-chung/BA-05/sinh-doc19.py'
patch(g, "'0.4', '2026-12-04', 'Draft', 'BA-05'", "'0.5', '2026-12-04', 'Draft', 'BA-05'")
patch(g, "'Độ dài PIN và ngưỡng nhân viên được tự chi (đang TBD ở DOC-05 câu 1)'", "'Ngưỡng nhân viên được tự chi (đang TBD ở DOC-05 câu 1)'")
patch(g, "'CA-SCR-001, CA-SCR-002, TT-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', ''],",
         "'TT-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', ''],")
patch(g, "'MENU-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', '']",
         "'MENU-SCR-001', 'Không', 'Chủ quán', 'BA-06', '', ''],\n    [7, 'Mật khẩu do quản trị đặt: nhân viên có phải đổi ở lần đăng nhập đầu, hay tự đổi được không? Đề xuất: tự đổi được', 'CA-SCR-001, CA-SCR-002', 'Có', 'Chủ quán', 'BA-06', '', ''],\n    [8, 'Tên tài khoản chỉ gồm chữ không dấu và số, không khoảng trắng? Mật khẩu có giới hạn tối đa không? Sai mấy lần thì khoá?', 'CA-SCR-001, CA-SCR-002', 'Không', 'Chủ quán', 'BA-06', '', '']")
patch(g, "theo CA-BR-005)", "theo CA-BR-005)") if False else None
s = open(g, encoding='utf-8').read()
s = s.replace("- Lý do (chat", "- Đăng nhập (chat 2026-12-04, CR-011): tài khoản và mật khẩu thay mã PIN; quản trị tạo tài khoản; tên tài khoản tự viết hoa, 4–20 ký tự; mật khẩu từ 6 ký tự. Người duyệt khoản chi nhập tài khoản và mật khẩu (đề xuất).\\n- Lý do (chat", 1)
assert 'CR-011' in s
open(g, 'w', encoding='utf-8').write(s)
