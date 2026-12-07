import shutil, os
os.makedirs('bang-chung/BA-05/truoc-0.8', exist_ok=True)
shutil.copy('tai-lieu/DOC-19-prototype.md', 'bang-chung/BA-05/truoc-0.8/')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/truoc-0.8/')
p = 'bang-chung/BA-05/sinh-doc19.py'
t = open(p, encoding='utf-8').read()
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub("[['0.7', '2026-12-04'", "[['0.8', '2026-12-07'")
sub('DOC-05 phiên bản 0.6, DOC-04 phiên bản 0.6', 'DOC-05 phiên bản 0.7, DOC-04 phiên bản 0.7')
sub('- Lý do (chat 2026-12-04, theo CA-BR-005)', '- Bản 0.8 (chat 2026-12-07, CR-013 … CR-023): mọi người báo hết, mở bán lại cần quyền (MENU-SCR-003); in hoá đơn và phiếu pha, mẫu phiếu quản trị sửa (DON-SCR-002, 003, 005); tài khoản nhận chuyển khoản tối đa 3 (TT-SCR-004); báo cáo ngày (TT-SCR-003); công thức tạm (DON-SCR-003); dấu topping (MENU-SCR-002); nhắc báo cuối ngày khi chốt ca, không chặn (TT-SCR-002, KHO-SCR-005); lý do làm lại luôn bắt buộc (CA-SCR-005).\\n- Lý do (chat 2026-12-04, theo CA-BR-005)')
sub("doc = '\\n'.join(D) + '\\n'", """doc = '\\n'.join(D) + '\\n'
_a = doc.index('## Duyệt ý chính'); _b = doc.index('## 1. Phạm vi')
_ok = set(re.findall(r'(?m)^\\| ([1-4]) \\|[^\\n]*\\| ok \\|[ ]*$', old[old.index('## Duyệt ý chính'):old.index('## 1. Phạm vi')]))
_s = re.sub(r'(?m)^(\\| ([1-4]) \\|[^\\n]*\\|) +\\|$', lambda m: m[1] + ' ok |' if m[2] in _ok else m[0], doc[_a:_b])
doc = doc[:_a] + _s + doc[_b:]""")
open(p, 'w', encoding='utf-8').write(t)
open('bang-chung/BA-05/v06.py', 'a', encoding='utf-8').write("\nexec(open('bang-chung/BA-05/v07.py', encoding='utf-8').read())\n")
